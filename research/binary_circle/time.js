// A time step adds one cell. Number cells by diagonal from the X end.
// Up to six diagonals of T can affect these eight-layer observations.
const mdnTime=(()=>{
  const op=typeof velocity==='undefined'?require('./velocity.js'):velocity
  const indices=[],offset=r=>r*(r+1)/2
  for(let d=0;d<6;d++)for(let y=0;y<=d;y++)indices.push([d-y,y])
  function power(base,i){return i===0?'':base+(i===1?'':'^'+i)}
  function label(index) {
    const [x,y]=indices[index]
    return power('X',x)+power('Y',y)||'1'
  }
  function swap(i){
    const [x,y]=indices[i]
    return offset(x+y)+x
  }
  function counts(steps) {
    const a=indices.map(()=>0)
    for(const i of steps)a[i]++
    return a
  }
  function polynomial(a) {
    const terms=[]
    for(let i=0;i<a.length;i++)if(a[i])terms.push(i===0?String(a[i]):(a[i]===1?'':a[i])+label(i))
    return terms.join('+')||'0'
  }
  // Full unsigned boundary readings for these finite nonnegative sums. Each
  // carry on an edge doubles its binary place value. Interior cells cannot return.
  function timeEdges(a) {
    let horizontal=0,vertical=0
    for(let i=0;i<a.length;i++){
      const [x,y]=indices[i]
      if(y===0)horizontal+=a[i]*2**x
      if(x===0)vertical+=a[i]*2**y
    }
    return [horizontal,vertical]
  }
  // Settle ALL of a finite nonnegative time input. Continue past the point cutoff
  // until the outgoing layer is empty. Count the settled ones independently.
  function settleTime(a) {
    const layers=[]
    let carry=[0],ones=0
    for(let d=0;d<6||carry.some(Boolean);d++){
      const next=Array(d+2).fill(0)
      let word=''
      for(let j=0;j<=d;j++){
        const c=carry[j]+(a[offset(d)+j]||0),pair=Math.floor(c/2)
        next[j]+=pair
        next[j+1]+=pair
        word+=c%2
        ones+=c%2
      }
      layers.push(word)
      carry=next
    }
    while(layers.length>1&&!layers.at(-1).includes('1'))layers.pop()
    return {layers,ones}
  }
  // Fix the same clock projection for every moment. Keep the hands which respond
  // to at least one of +1, +X, +Y, including hands stationary on a particular route.
  function model(n,mixed=false) {
    const omega=op.makeWalk(mixed?['1','-2','3','-1']:['1'],n).omega
    const read=expression=>op.atTime(omega,expression,n)
    const basic=['1','X','Y'].map(read)
    const visible=basic[0].sizes.map((m,i)=>basic.some(q=>q.counts[i])?i:-1).filter(i=>i>=0)
    const scale=visible.reduce((s,i)=>s+.72**i,0)
    function state(a,k) {
      const expression=polynomial(a),p=read(expression)
      const hands=[[0,0]]
      for(const i of visible){
        const angle=2*Math.PI*p.counts[i]/p.sizes[i],length=.72**i/scale
        const [x,y]=hands.at(-1)
        hands.push([x+length*Math.cos(angle),y+length*Math.sin(angle)])
      }
      const full=settleTime(a),unit=counts([])
      unit[0]=k
      const exact=full.layers.join('')===settleTime(unit).layers.join('')
      return {p,hands,tip:hands.at(-1),expression,edges:timeEdges(a),exact,full,
        key:op.word(p.a,n)+'/'+op.word(p.b,n)}
    }
    function paths(route) {
      const primary=counts([]),mirror=counts([]),ordinary=counts([])
      const result=[]
      for(let k=0;k<=route.length;k++){
        if(k){
          primary[route[k-1]]++
          mirror[swap(route[k-1])]++
          ordinary[0]++
        }
        result.push([state(primary,k),state(mirror,k),state(ordinary,k)])
      }
      return result
    }
    return {n,visible,paths,state,omega}
  }
  return {indices,offset,label,swap,counts,polynomial,settleTime,model}
})()
if(typeof module!=='undefined' && module.exports)module.exports=mdnTime
