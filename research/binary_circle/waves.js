// Three real-parameter comparisons. The zeta panel evaluates only terms 2 through 13.
function waveSample(kind,u) {
  const polar=(r,theta)=>[r*Math.cos(theta),r*Math.sin(theta)]
  if(kind==='phasor')return {tip:polar(1,6*Math.PI*u),label:(3*u).toFixed(2)+' turns'}
  if(kind==='negative'){
    const x=-4+3.99*u
    return {tip:polar((-x)**x,Math.PI*x),label:'x = '+x.toFixed(2)}
  }
  const t=24*u
  let x=0,y=0
  for(let n=2;n<=13;n++){
    const [a,b]=polar(n**(-1.5),-t*Math.log(n))
    x+=a
    y+=b
  }
  return {tip:[x,y],label:'t = '+t.toFixed(2)}
}
function drawWave(kind,u) {
  const svg=document.getElementById(kind),w=svg.clientWidth,h=svg.clientHeight
  const samples=Array.from({length:501},(_,i)=>waveSample(kind,i/500).tip)
  const scale=Math.max(...samples.map(p=>Math.hypot(...p)))
  const cx=w/2,rx=cx-16,ry=19,level=s=>h-ry-10-s*(h-2*ry-20)
  const coord=([x,y],s)=>[cx+rx*x/scale,level(s)-ry*y/scale]
  const pts=samples.map((p,i)=>coord(p,i/500))
  const current=waveSample(kind,u),[x,y]=coord(current.tip,u)
  const out=['<line x1="'+cx+'" y1="'+level(0)+'" x2="'+cx+'" y2="'+level(1)+'" stroke="#bccac8" stroke-dasharray="3 4"/>']
  for(let a of [0,.5,1,u]){
    out.push('<ellipse cx="'+cx+'" cy="'+level(a)+'" rx="'+rx+'" ry="'+ry+'" fill="none" stroke="'+(a===u?'#d29170':'#d9e2df')+'"/>')
  }
  const i=Math.round(u*500)
  for(const [start,end,color] of [[0,i,'#00685a'],[i,500,'#a7c6bd']]){
    out.push('<polyline points="'+pts.slice(start,end+1).join(' ')+'" fill="none" stroke="'+color+'" stroke-width="2.2"/>')
  }
  out.push('<line x1="'+cx+'" y1="'+level(u)+'" x2="'+x+'" y2="'+y+'" stroke="#bc501f" stroke-width="1.8"/>')
  out.push('<circle cx="'+x+'" cy="'+y+'" r="5" fill="#bc501f"/>')
  svg.setAttribute('viewBox','0 0 '+w+' '+h)
  svg.innerHTML=out.join('')
  document.getElementById(kind==='phasor'?'phase-out':kind+'-out').textContent=current.label
}
function drawComparisons(){
  const u=+document.getElementById('comparison-step').value/100
  document.getElementById('fraction').textContent=Math.round(u*100)+'%'
  for(const kind of ['phasor','negative','zeta'])drawWave(kind,u)
}
if(typeof document!=='undefined'){
  document.getElementById('comparison-step').addEventListener('input',drawComparisons)
  new ResizeObserver(drawComparisons).observe(document.getElementById('phasor'))
  drawComparisons()
}
if(typeof module!=='undefined'&&module.exports)module.exports=waveSample
