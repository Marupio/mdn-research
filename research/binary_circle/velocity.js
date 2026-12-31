// Binary forward velocities. All arrays store triangular layers, X end first.
// The input to makeWalk is a list of grid multipliers, one for each row turn.
// A sample holds both full coordinate windows and the additive half-angle.
const velocity = (() => {
  const depth = 8
  const offset = r => r*(r+1)/2
  const blank = () => Array(offset(depth)).fill(0)
  const mod = (x,m) => ((x%m)+m)%m
  const names = ['110','011','0110','00110','000110','0000110','00000110']
  const word = (a,n) => a.slice(0,offset(n)).join('')
  const layers = (a,n) => Array.from({length:n},(_,j)=>a.slice(offset(j),offset(j+1)).join(''))
  const first = a => layers(a,depth).findIndex(s=>s.includes('1'))
  const periods = n => names.slice(0,n-1).map((s,i)=>2**(n-2-Math.max(i-1,0)))

  // A signed raw grid is equal to its window plus the complete remaining grid.
  function sweep(raw) {
    const rest=raw.slice(),digits=blank()
    for(let j=0;j<depth;j++) for(let y=0;y<=j;y++) {
      const k=offset(j)+y,v=rest[k]||0,c=Math.floor(v/2)
      digits[k]=v-2*c
      rest[k]=0
      const q=offset(j+1)+y
      rest[q]=(rest[q]||0)+c
      rest[q+1]=(rest[q+1]||0)+c
    }
    return {digits,rest}
  }
  function product(a,b) {
    const raw=Array(offset(2*depth-1)).fill(0)
    for(let j=0;j<depth;j++) for(let y=0;y<=j;y++) if(a[offset(j)+y])
      for(let k=0;k<depth;k++) for(let z=0;z<=k;z++) if(b[offset(k)+z])
        raw[offset(j+k)+y+z]+=a[offset(j)+y]*b[offset(k)+z]
    return sweep(raw)
  }
  const times=(a,b)=>product(a,b).digits
  function add(a,b,count=1) {return sweep(a.map((v,i)=>v+count*b[i])).digits}
  const scale=(a,count)=>sweep(a.map(v=>v*count)).digits
  // An odd denominator has a unique inverse modulo 2^depth.
  function ratio(a,b) {
    for(let i=1;i<256;i+=2) if((b*i)%256===1)return mod(a*i,256)
    throw Error('Expected an odd denominator')
  }
  // Parse a small signed polynomial, for example -1+2X-Y^2. X and Y are positions.
  function parse(text) {
    const s=String(text).toUpperCase().replaceAll('−','-').replace(/\s+/g,'')
    if(!s.length || s.length>256)throw Error('Enter an integer or grid such as 1+Y.')
    const terms=s.match(/[+-]?[^+-]+/g)
    if(!terms||terms.join('')!==s)throw Error('Check signs in '+text)
    const raw=blank()
    for(const term of terms){
      const m=/^([+-]?)(\d{0,3})(X(?:\^([0-7]))?)?(Y(?:\^([0-7]))?)?$/.exec(term)
      if(!m)throw Error('Use terms such as 2, −X, XY or 3Y^2.')
      const x=m[3]?Number(m[4]??1):0,y=m[5]?Number(m[6]??1):0
      if(x+y>=depth)throw Error('Use powers of total degree at most 7.')
      raw[offset(x+y)+y]+=(m[1]==='-'?-1:1)*Number(m[2]||1)
    }
    return sweep(raw).digits
  }
  // H(T) = arcsin(2T)/2. The next term, (20/7)T^7, starts at layer 9 or later.
  function angle(t) {
    const t2=times(t,t),t3=times(t2,t)
    return add(add(t,t3,ratio(2,3)),times(t3,t2),ratio(6,5))
  }
  const basis=['X','Y','XY','XY^2','XY^3','XY^4','XY^5'].map(t=>angle(parse(t)))
  const unit=parse('1')
  // Recover A=cos(2H) and B=sin(2H). Only settled layers below 8 are used.
  function point(h) {
    const h2=times(h,h), h3=times(h2,h),h4=times(h2,h2)
    const a=add(add(unit,h2,-2),h4,ratio(2,3))
    const b=add(add(scale(h,2),h3,ratio(-4,3)),times(h4,h),ratio(4,15))
    if(word(add(times(a,a),times(b,b)),depth)!==word(unit,depth))throw Error('Radius disagrees')
    return {a,b,h}
  }
  // Read the angle edge or row in a finite one-direction binary channel.
  function read(a,index,n) {
    const y=Math.max(0,index-1)
    let k=0
    for(let i=0;i<n-1-y;i++) k+=a[offset(i+y)+(index===1?i:y)]*2**i
    return k
  }
  // Decompose a general rate into actual button counts at this coordinate depth.
  function decode(h,n) {
    let residual=h
    const counts=periods(n).map((period,i)=>{
      const desired=read(residual,i,n),step=read(basis[i],i,n)
      let c=0
      while(c<period && (step*c)%(2*period)!==desired)c++
      if(c===period)throw Error('Could not recover the row count')
      residual=add(residual,basis[i],-c)
      return c
    })
    if(word(residual,n-1).includes('1'))throw Error('Unresolved angle bits')
    return counts
  }
  // Constant multipliers are applied to H, not to either screen position.
  function makeWalk(inputs,n) {
    if(!Number.isInteger(n)||n<3||n>depth||inputs.length>basis.length)throw Error('Invalid camera or turn count')
    const omega=inputs.reduce((sum,v,i)=>add(sum,times(parse(v),basis[i])),blank())
    const lead=first(omega)
    const period=lead<0?1:2**Math.max(0,n-1-lead)
    const speeds=decode(omega,n), sizes=periods(n)
    const samples=Array.from({length:64},(_,k)=>point(scale(omega,k)))
    const slots=attr=>[...new Set(samples.map(s=>word(s[attr],n)))].sort()
    const xs=slots('a'),ys=slots('b')
    const rank=(arr,s)=>arr.length===1?0:2*arr.indexOf(s)/(arr.length-1)-1
    const countAt=(i,k)=>mod(speeds[i]*k,sizes[i])
    // Head-to-tail vertices of the active hands, with the first hand at the origin.
    function hands(k) {
      let total=0
      for(let i=0;i<sizes.length;i++)if(speeds[i])total+=.72**i
      const vertices=[[0,0]]
      for(let i=0;i<sizes.length;i++)if(speeds[i]){
        const phase=2*Math.PI*countAt(i,k)/sizes[i],weight=.72**i/total
        const [x,y]=vertices.at(-1)
        vertices.push([x+weight*Math.cos(phase),y+weight*Math.sin(phase)])
      }
      return vertices
    }
    function coordinates(k,chart) {
      if(chart==='grids'){
        const s=samples[mod(k,64)]
        return [rank(xs,word(s.a,n)),rank(ys,word(s.b,n))]
      }
      return hands(k).at(-1)
    }
    return {omega,period,speeds,sizes,samples,xs,ys,coordinates,hands,countAt,n}
  }
  // Read one MDN time (a polynomial in X and Y) at a fixed additive half-angle rate.
  function atTime(omega,polynomial,n) {
    if(!Number.isInteger(n)||n<3||n>depth)throw Error('Invalid point depth')
    const time=parse(polynomial),h=times(omega,time)
    return {...point(h),time,counts:decode(h,n),sizes:periods(n)}
  }
  return {names,makeWalk,atTime,layers,word,mod,first}
})()
if(typeof module!=='undefined' && module.exports)module.exports=velocity
