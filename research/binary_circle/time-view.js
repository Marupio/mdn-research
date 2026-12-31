// A tilted slice per decision. The horizontal coordinates are the tip of a sum
// of clock hands. A separate top view shows the individual hands.
function drawTime(svg,rows,k,overhead){
  const width=svg.clientWidth,height=svg.clientHeight
  if(!width||!height)return
  const out=[],ink='var(--foreground)',soft='var(--muted-foreground)',paper='var(--background)'
  const colors=['var(--viz-series-1)','var(--viz-series-2)',soft]
  const lo=Math.max(0,Math.min(rows.length-9,k-4)),hi=lo+8
  const cx=overhead?width/2:width/2+16
  const rx=overhead?Math.min(width,height)/2-12:width/2-39
  const ry=overhead?rx:Math.min(rx*.20,26)
  const level=i=>overhead?height/2:height-ry-12-(height-ry*2-31)*(i-lo)/8
  const angle=overhead?0:-.47,c=Math.cos(angle),s=Math.sin(angle)
  const place=([u,v],i)=>[cx+rx*(c*u-s*v),level(i)-ry*(s*u+c*v)]
  const stop=(i,j)=>place(rows[i][j].tip,i)
  function line([x,y],[a,b],color=soft,weight=1,opacity=.3,dash='none'){
    out.push('<line x1="'+x+'" y1="'+y+'" x2="'+a+'" y2="'+b+'" stroke="'+color+'" stroke-width="'+weight+'" stroke-linecap="round" opacity="'+opacity+'" stroke-dasharray="'+dash+'"/>')
  }
  function ring(i,color,opacity) {
    out.push('<ellipse cx="'+cx+'" cy="'+level(i)+'" rx="'+rx+'" ry="'+ry+'" fill="none" stroke="'+color+'" opacity="'+opacity+'"/>')
  }
  function text(x,y,str,color=ink,align='middle'){
    out.push('<text x="'+x+'" y="'+y+'" text-anchor="'+align+'" font-size="12" fill="'+color+'">'+str+'</text>')
  }
  function circle([x,y],r,fill,stroke=paper,sw=1.2){
    out.push('<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+sw+'"/>')
  }
  function marker(i,j,bright=false) {
    const [x,y]=stop(i,j),d=bright?6:4.2,color=colors[j]
    const name=['Chosen','X and Y exchanged','Unit ticks'][j]
    out.push('<g data-tooltip="'+name+' · Step '+i+' · T = '+rows[i][j].expression+'">')
    if(j===0)circle([x,y],d,color)
    if(j===1)out.push('<path d="M'+x+' '+(y-d-1)+' l'+(d+1)+' '+(d+1)+' l-'+(d+1)+' '+(d+1)+' l-'+(d+1)+' -'+(d+1)+' Z" fill="'+color+'" stroke="'+paper+'" stroke-width="1.3"/>')
    if(j===2)out.push('<rect x="'+(x-d)+'" y="'+(y-d)+'" width="'+2*d+'" height="'+2*d+'" fill="'+paper+'" stroke="'+color+'" stroke-width="1.8"/>')
    out.push('</g>')
  }
  if(overhead){
    const y=height/2
    ring(k,soft,.42)
    line([cx-rx,y],[cx+rx,y])
    line([cx, y-ry],[cx,y+ry])
    const arms=rows[k][0].hands.map(h=>place(h,k))
    for(let i=1;i<arms.length;i++){
      const a=arms[i-1],b=arms[i],dx=b[0]-a[0],dy=b[1]-a[1]
      const h=Math.min(.38,6/Math.hypot(dx,dy))
      line(a,b,colors[0],2.2,.92)
      const distance=Math.hypot(dx,dy),r=i===arms.length-1?Math.min(.5,13/distance):.12
      const head=[b[0]-r*dx,b[1]-r*dy]
      for(const sign of [-1,1])line(head,[head[0]-h*(dx+sign*.56*dy),head[1]-h*(dy-sign*.56*dx)],colors[0],1.8,.95)
      circle(a,2.7,ink,paper,.7)
    }
    line(arms[0],arms.at(-1),ink,1.2,.75,'3 4')
  }else{
    text(1,12,'Step',soft,'start')
    line([29,level(lo)],[29,level(hi)-5],soft,1,.6)
    for(const a of [-1,1])line([29,level(hi)-6],[29+a*4,level(hi)],soft,1,.6)
    line([cx,level(lo)],[cx,level(hi)],soft,1,.25,'3 4')
    for(let i=lo;i<=hi;i++){
      const y=level(i)
      line([26,y],[33,y],soft,1,.68)
      text(20,y+4,i,i===k?ink:soft,'end')
      if(i===k||i%2===0)ring(i,i===k?colors[0]:soft,i===k?.52:.23)
      if(i===k)line([30,y],[cx,y],colors[0],1,.56,'3 4')
    }
    for(const j of [2,1,0]){
      for(let i=lo+1;i<=Math.min(hi,rows.length-1);i++){
        line(stop(i-1,j),stop(i,j),colors[j],[2.7,2.2,1.6][j],i<=k?.96:.54,['none','6 4','2 4'][j])
      }
    }
    for(let i=lo;i<=Math.min(hi,rows.length-1);i++)if(i!==k){
      if(rows[i].every(z=>z.exact))circle(stop(i,0),4.5,ink)
      else for(const j of [2,1,0])marker(i,j)
    }
  }
  const here=stop(k,0)
  circle(here,10.5,paper,colors[0],1.6)
  if(!rows[k].every(z=>z.exact))for(const j of [2,1])marker(k,j,true)
  marker(k,0,true)
  svg.setAttribute('viewBox','0 0 '+width+' '+height)
  svg.setAttribute('aria-label',(overhead?'Row clocks tip to tail':'Clock sum over steps')+'. Step '+k+', time '+rows[k][0].expression+'.')
  svg.innerHTML=out.join('')
}

// Shared controls for a route, its X/Y reflection and the ordinary unit clock.
// A manual step keeps the selected prefix and replaces the subsequent plan.
function mountTime(root,extra){
  const get=k=>root.querySelector('[data-'+k+']')
  const path=get('path'),wheel=get('wheel'),play=get('play'),scrub=get('step')
  const patterns={xy:[1,2],yx:[2,1],x:[1],y:[2],one:[0]}
  const routeFor=pattern=>Array.from({length:16},(_,i)=>patterns[pattern][i%patterns[pattern].length])
  let n=5,mixed=false,k=1,pattern='xy',route=routeFor(pattern),model,rows,job=null
  function save(){
    if(window.openai?.setWidgetState)window.openai.setWidgetState({
      modelContent:{layers:n,mixed,steps:route.map(mdnTime.label),step:k,pattern},
      privateContent:{route:route.slice()}
    }).catch(()=>{})
  }
  function pause(){
    clearInterval(job)
    job=null
    play.textContent='Play'
  }
  function draw(){
    drawTime(path,rows,k,false)
    drawTime(wheel,rows,k,true)
  }
  function render(){
    scrub.max=route.length
    scrub.value=k
    get('k').textContent=k
    get('pattern').value=pattern
    get('rate').value=mixed?'mixed':'single'
    get('depth').value=n
    const [chosen,mirror,unit]=rows[k],p=chosen.p
    const match=chosen.exact?'Same time as '+k+' unit steps':
      chosen.key===unit.key?'Same visible point, different time':'Different from '+k+' unit step'+(k===1?'':'s')
    get('match').textContent=match
    get('actual').textContent=chosen.expression
    get('reflected').textContent=mirror.expression
    get('normal').textContent=k
    get('east').textContent=chosen.edges[0]
    get('north').textContent=chosen.edges[1]
    get('t').textContent=velocity.layers(p.time,n-2).join(' ')
    const seen=p.time.slice(0,mdnTime.offset(n-2)).reduce((s,v)=>s+v,0)
    get('ones').textContent=chosen.full.ones+' lit in T  ·  '+seen+' visible  ·  '+(chosen.full.ones-seen)+' beyond'
    for(const key of ['a','b'])get(key).textContent=velocity.layers(p[key],n).join(' ')
    get('phases').textContent=model.visible.map(i=>velocity.names[i]+'  '+p.counts[i]+'/'+p.sizes[i]).join('   ·   ')
    for(const b of root.querySelectorAll('[data-add]'))b.disabled=k>=64
    if(extra)extra({chosen,mirror,unit,route,k,n,step:append})
    draw()
  }
  function rebuild(){
    model=mdnTime.model(n,mixed)
    rows=model.paths(route)
    render()
  }
  function append(cell){
    if(k>=64)return
    pause()
    route=route.slice(0,k).concat(cell)
    pattern='manual'
    k++
    rows=model.paths(route)
    render()
    save()
  }
  function restore(snapshot){
    const s=snapshot?.modelContent
    if(!s)return
    const ids=snapshot?.privateContent?.route
    if(Number.isInteger(s.layers)&&s.layers>=4&&s.layers<=8)n=s.layers
    if(typeof s.mixed==='boolean')mixed=s.mixed
    if(s.pattern==='manual'&&Array.isArray(ids)&&ids.length>0&&ids.length<=64&&ids.every(i=>Number.isInteger(i)&&i>=0&&i<21)){
      pattern='manual'
      route=ids.slice()
    }else if(Object.hasOwn(patterns,s.pattern)){
      pattern=s.pattern
      route=routeFor(pattern)
    }
    if(Number.isInteger(s.step)&&s.step>=0&&s.step<=route.length)k=s.step
  }
  for(const b of root.querySelectorAll('[data-add]'))b.addEventListener('click',()=>append(Number(b.dataset.add)))
  get('pattern').addEventListener('change',e=>{
    pause()
    pattern=e.target.value
    route=routeFor(pattern)
    k=1
    rebuild()
    save()
  })
  get('depth').addEventListener('change',e=>{pause();n=+e.target.value;rebuild();save()})
  get('rate').addEventListener('change',e=>{pause();mixed=e.target.value==='mixed';rebuild();save()})
  scrub.addEventListener('input',()=>{pause();k=+scrub.value;render()})
  scrub.addEventListener('change',save)
  play.addEventListener('click',()=>{
    if(job){pause();save();return}
    if(k===route.length)k=0
    else k++
    play.textContent='Pause'
    render()
    job=setInterval(()=>{
      if(k>=route.length){pause();save();return}
      k++
      render()
    },790)
  })
  window.addEventListener('pagehide',pause)
  window.addEventListener('openai:set_globals',e=>{
    if(e.detail?.globals?.widgetState){pause();restore(e.detail.globals.widgetState);rebuild()}
  })
  restore(window.openai?.widgetState)
  rebuild()
  const resize=new ResizeObserver(draw)
  resize.observe(path)
  resize.observe(wheel)
}
