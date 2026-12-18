// Render a 16-tick window of a walk. The time offset is separate from the floor projection.
function drawVelocityPath(svg,walk,tick,mode) {
  const width=svg.clientWidth,height=svg.clientHeight
  if(!width||!height)return
  const low=Math.max(0,Math.min(Math.max(16,walk.period)-16,tick-8)),high=low+16
  const left=34,cx=(width+left)/2,rx=Math.max(1,(width-left)/2-19)
  const ry=Math.min(.244*rx,36),floor=height-ry-21,dy=(height-2*ry-48)/16
  const level=k=>floor-(k-low)*dy
  const grid=mode==='grids'
  const azimuth=Number(svg.dataset.bearing??-32)*Math.PI/180
  const cos=Math.cos(azimuth),sin=Math.sin(azimuth)
  const floorPoint=(k,[x,y])=>grid?[cx+rx*(.69*x+.31*y),level(k)+ry*(.33*x-.67*y)]:
    [cx+rx*(x*cos-y*sin),level(k)-ry*(x*sin+y*cos)]
  const node=k=>floorPoint(k,walk.coordinates(k,mode))
  const ink='var(--foreground)',soft='var(--muted-foreground)',trace='var(--viz-series-1)',now='var(--viz-series-2)'
  const paper='var(--background)'
  const out=[]
  function line([a,b],[x,y],color,weight=1,opacity=1,dash='none'){
    out.push('<line x1="'+a+'" y1="'+b+'" x2="'+x+'" y2="'+y+'" stroke="'+color+'" stroke-width="'+weight+'" opacity="'+opacity+'" stroke-dasharray="'+dash+'" stroke-linecap="round"/>')
  }
  function label([x,y],s,color=soft,align='middle'){
    out.push('<text x="'+x+'" y="'+y+'" fill="'+color+'" text-anchor="'+align+'" font-size="12">'+s+'</text>')
  }
  function dot([x,y],r,color,border='none',sw=0,alpha=1){
    out.push('<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+color+'" stroke="'+border+'" stroke-width="'+sw+'" opacity="'+alpha+'"/>')
  }
  function plate(k,selected){
    const color=selected?now:soft,opacity=selected?.50:.23
    if(grid){
      for(const i of [-1,0,1]){
        line(floorPoint(k,[i,-1]),floorPoint(k,[i,1]),color,1,opacity)
        line(floorPoint(k,[-1,i]),floorPoint(k,[1,i]),color,1,opacity)
      }
    }else{
      out.push('<ellipse cx="'+cx+'" cy="'+level(k)+'" rx="'+rx+'" ry="'+ry+'" fill="none" stroke="'+color+'" opacity="'+opacity+'"/>')
      line([cx-rx,level(k)],[cx+rx,level(k)],color,1,opacity*.66)
    }
  }
  line([left,level(low)+2],[left,level(high)-9],soft,1,.6)
  for(const d of [-1,1])line([left,level(high)-9],[left+4*d,level(high)-3],soft,1,.7)
  label([3,15],'Tick',ink,'start')
  line([cx,level(low)],[cx,level(high)],soft,1,.32,'3 4')
  for(let k=low;k<=high;k++){
    const y=level(k)
    const large=k%4===0||k===low||k===high
    if(large && k!==tick)plate(k,false)
    if(k===tick||large)label([left-8,y+4],k,k===tick?ink:soft,'end')
    line([left-(large?4:2),y],[left+3,y],soft,1,.6)
    if(k===tick)line([left,y],[cx,y],now,1,.8,'3 4')
  }
  plate(tick,true)
  if(grid){
    const [ax,ay]=floorPoint(low,[1,-1]),[bx,by]=floorPoint(low,[1,1])
    label([ax+4,ay+15],'A',ink)
    label([bx+10,by+4],'B',ink)
  }
  for(let k=low+1;k<=high;k++){
    const future=k>tick
    line(node(k-1),node(k),trace,future?1.6:2.4,future?.48:.85,future?'4 4':'none')
  }
  for(let k=low;k<=high;k++){
    const future=k>tick
    if(k!==tick)dot(node(k),future?3.6:4.4,future?paper:trace,future?trace:paper,1.3,future?.74:1)
  }
  if(!grid){
    const arms=walk.hands(tick).map(p=>floorPoint(tick,p))
    for(let i=1;i<arms.length;i++){
      line(arms[i-1],arms[i],now,2)
      dot(arms[i-1],2.7,now)
    }
  }else{
    const [a,b]=walk.coordinates(tick,mode)
    for(const p of [[a,0],[0,b]])line(node(tick),floorPoint(tick,p),now,1.5,1,'3 3')
  }
  dot(node(tick),11,now,'none',0,.2)
  dot(node(tick),6.2,now,paper,1.8)
  svg.setAttribute('viewBox','0 0 '+width+' '+height)
  svg.setAttribute('aria-label',(grid?'A and B slots':'Sum of row clock hands')+', ticks '+low+' to '+high+' upward. Current tick '+tick+'. Visible period '+walk.period+'.')
  svg.innerHTML=out.join('')
}

// Bind the rate editors, clock readings and timeline to one walk, initially from (1,0).
function mountVelocity(root,extra) {
  const get=name=>root.querySelector('[data-'+name+']')
  const presets={
    mixed:['1','-2','3','-1'],two:['1+3Y-Y^2+6X^2Y-2X^2Y^2','-2'],
    single:['1'],shift:['Y'],interior:['0','0','1'],
    cancel:['Y','0','-1'],carry:['X+Y']
  }
  const pad=r=>velocity.names.map((_,i)=>r[i]??'0')
  const svg=get('path'),timer=get('time'),button=get('play'),choice=get('preset'),depth=get('depth')
  const switches=[...root.querySelectorAll('[data-mode]')]
  let tick=9,rates=pad(presets.mixed),n=5,mode='clocks',job=null,walk
  const fields=velocity.names.map((name,i)=>{
    const tr=document.createElement('tr')
    tr.innerHTML='<td><label class="form-label" for="mdn-v-'+i+'"><span class="rate-key">'+name+'</span></label></td>'+
      '<td><input class="form-control" type="text" autocomplete="off" spellcheck="false" maxlength="256" id="mdn-v-'+i+'" aria-label="Rate of '+name+'"></td>'+
      '<td class="text-center"><span data-count></span></td><td><div class="reading"><svg width="29" height="29" viewBox="0 0 30 30" aria-hidden="true"></svg><span data-phase></span></div></td>'
    get('rates').append(tr)
    const input=tr.querySelector('input')
    input.addEventListener('input',()=>{
      pause()
      rates[i]=input.value
      rebuild()
      if(walk)save()
    })
    input.addEventListener('keydown',e=>{if(e.key==='Enter'&&walk)input.blur()})
    return {tr,input,clock:tr.querySelector('svg'),phase:tr.querySelector('[data-phase]'),count:tr.querySelector('[data-count]')}
  })
  function pause(){
    clearInterval(job)
    job=null
    button.textContent='Play'
  }
  function save(){
    if(walk&&window.openai?.setWidgetState)window.openai.setWidgetState({
      modelContent:{rates:rates.slice(),layers:n,tick,projection:mode},privateContent:null
    }).catch(()=>{})
  }
  function render(){
    if(!walk)return
    const p=walk.samples[tick%64]
    timer.value=tick
    get('tick').textContent=tick
    get('period').textContent=walk.period===1?'Stationary in view':'Period '+walk.period+' ticks'
    get('state').textContent=tick%walk.period===0?'Home in view':'Step '+(tick%walk.period)+' of '+walk.period
    get('a').textContent=velocity.layers(p.a,n).join(' ')
    get('b').textContent=velocity.layers(p.b,n).join(' ')
    for(const s of switches)s.setAttribute('aria-pressed',s.dataset.mode===mode)
    for(let i=0;i<n-1;i++){
      const r=fields[i],m=walk.sizes[i],j=walk.countAt(i,tick)
      const angle=2*Math.PI*j/m,x=15+10*Math.cos(angle),y=15-10*Math.sin(angle)
      const color=walk.speeds[i]?'var(--viz-series-1)':'var(--muted-foreground)'
      r.count.textContent=walk.speeds[i]
      r.phase.textContent=j+'/'+m
      r.clock.innerHTML='<circle cx="15" cy="15" r="12.8" fill="none" stroke="'+color+'" opacity=".5"/>'+
        '<line x1="15" x2="'+x+'" y1="15" y2="'+y+'" stroke="'+color+'" stroke-width="2.2"/>'+
        '<circle cx="'+x+'" cy="'+y+'" r="2.5" fill="'+color+'"/>'
    }
    drawVelocityPath(svg,walk,tick,mode)
    if(extra)extra(walk,tick,mode)
  }
  function rebuild(){
    depth.value=n
    choice.value=Object.keys(presets).find(key=>pad(presets[key]).every((v,i)=>v===rates[i]))||'custom'
    const long=rates.slice(0,n-1).map((v,i)=>v.length>5?velocity.names[i]+'  ×  ('+v+')':'').filter(Boolean)
    get('long').hidden=!long.length
    get('long').textContent=long.join('   ·   ')
    fields.forEach(({input,tr},i)=>{
      tr.hidden=i>=n-1
      if(input.value!==rates[i])input.value=rates[i]
    })
    try{
      walk=velocity.makeWalk(rates,n)
      get('error').hidden=true
    }catch(e){
      walk=null
      get('error').textContent='Last valid path shown. '+e.message
      get('error').hidden=false
    }
    depth.disabled=timer.disabled=button.disabled=!walk
    if(walk){
      timer.max=Math.max(16,walk.period)
      tick=Math.min(tick,+timer.max)
      render()
    }
  }
  function restore(snapshot){
    const state=snapshot?.modelContent
    if(!state)return
    pause()
    if(Array.isArray(state.rates)&&state.rates.length===7&&state.rates.every(v=>typeof v==='string'&&v.length<=256)){
      try{velocity.makeWalk(state.rates,8);rates=state.rates.slice()}catch{}
    }
    if(Number.isInteger(state.layers)&&state.layers>=4&&state.layers<=8)n=state.layers
    if(Number.isInteger(state.tick)&&state.tick>=0&&state.tick<=64)tick=state.tick
    if(['clocks','grids'].includes(state.projection))mode=state.projection
  }
  button.addEventListener('click',()=>{
    if(job){pause();save();return}
    button.textContent='Pause'
    if(tick===+timer.max)tick=0
    else tick++
    render()
    job=setInterval(()=>{
      if(tick===+timer.max){pause();save();return}
      tick++
      render()
    },630)
  })
  timer.addEventListener('input',()=>{pause();tick=+timer.value;render()})
  timer.addEventListener('change',save)
  choice.addEventListener('change',()=>{
    pause()
    rates=pad(presets[choice.value])
    if(choice.value==='cancel')n=6
    if(!['mixed','two'].includes(choice.value))tick=choice.value==='single'?9:1
    rebuild()
    save()
  })
  depth.addEventListener('change',()=>{pause();n=+depth.value;rebuild();save()})
  switches.forEach(s=>s.addEventListener('click',()=>{mode=s.dataset.mode;render();save()}))
  window.addEventListener('openai:set_globals',e=>{
    const state=e.detail?.globals?.widgetState
    if(state){restore(state);rebuild()}
  })
  window.addEventListener('pagehide',pause)
  restore(window.openai?.widgetState)
  rebuild()
  new ResizeObserver(()=>{if(walk)drawVelocityPath(svg,walk,tick,mode)}).observe(svg)
}
