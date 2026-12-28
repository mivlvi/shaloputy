const shipSizes=[4,3,3,2,2,2,1,1,1,1],letters='АБВГДЕЖЗИК'
let slipway=[],vertical=false,seaTarget=null
function flotilla(chart){
 const visible=new Set(chart.flatMap((kind,n)=>['ship','hit','wreck'].includes(kind)?[n]:[]))
 const navy=[]
 for(const origin of visible){
  const down=visible.has(origin+10),step=down?10:1,hull=[]
  for(let n=origin;visible.has(n)&&(down||Math.floor(origin/10)===Math.floor(n/10));n+=step){
   hull.push(n);visible.delete(n)
  }
  if(hull.every(n=>chart[n]==='hit'))continue
  const size=hull.length,span=size*40,sunk=hull.every(n=>chart[n]==='wreck')
  const [edge,plate]=[['#e95528','#ffb749'],['#117478','#44d0be'],['#3c5a96','#98bdf5'],['#523a77','#b991e6']][size-1]
  const gun=at=>`<g transform="translate(${at} 20)"><circle r="8" fill="#263859"/><circle r="5.6" fill="#a2bac5"/><path d="M1 -2H12M1 2H12" stroke="#1b3045" stroke-width="2.5"/></g>`
  const mount=size===1?`<path d="M14 12L25 16V24L14 28Z" fill="#21446b"/><path d="M19 14V26" stroke="#cef5ff" stroke-width="3"/>`:
   `<rect x="${span*.4-11}" y="8" width="23" height="24" rx="4" fill="${edge}" stroke="#1e3558" stroke-width="2"/>
   <rect x="${span*.4-4}" y="10" width="11" height="20" rx="3" fill="#f3f5e1"/>
   <path d="M${span*.4+3} 12v16" stroke="#254364" stroke-width="4" stroke-dasharray="4 2"/>
   <circle cx="${span*.4-7}" cy="20" r="4" fill="#152744"/>${gun(span-25)}
   ${size>2?gun(17):''}${size===4?gun(109):''}`
  const marks=hull.map((n,i)=>chart[n]==='ship'?'':`<g transform="translate(${20+40*i} 20)"><circle r="12" fill="#722627" stroke="#ffb675" stroke-width="2"/><path d="M-6 -6L6 6M6 -6L-6 6" stroke="#fff1d2" stroke-width="4" stroke-linecap="round"/></g>`).join('')
  const x=40*(1+origin%10),y=40*(1+Math.floor(origin/10))
  navy.push(`<g class="craft ${sunk?'sunken':''}" transform="translate(${x+(down?40:0)} ${y}) rotate(${down?90:0})">
   <path d="M1 3L${span-20} 6L${span} 20L${span-20} 34L1 37L10 20Z" fill="#e1fbff" opacity=".8"/>
   <path d="M6 6H${span-24}Q${span-12} 6 ${span-2} 20Q${span-12} 34 ${span-24} 34H6Q1 20 6 6Z" stroke="#172745" stroke-width="3" fill="${edge}"/>
   <path d="M9 10H${span-23}Q${span-14} 10 ${span-7} 20Q${span-14} 30 ${span-23} 30H9Z" fill="${plate}"/>
   <path d="M8 8H${span-22}" stroke="white" opacity=".72" stroke-width="2"/>
   <path d="M9 13V27" stroke="#fff" stroke-width="3" stroke-dasharray="3 2"/>
   ${mount}${marks}</g>`)
 }
 return `<svg class="fleetArt" viewBox="0 0 440 440" aria-hidden="true">${navy.join('')}</svg>`
}
function ocean(chart,move,last){
 const signs={water:'',foam:'·',miss:'●',ship:'',hit:'✹',wreck:'×'}
 const rows=chart.map((kind,cell)=>{
  const label=letters[cell%10]+(1+Math.floor(cell/10))
  const live=move==='layKeel'||move&&kind==='water'
  return (cell%10?'':'<b>'+label.slice(1)+'</b>')+`<button aria-label="${label}" class="${kind} ${last===cell?'splash':''}" ${live?`onclick="${move}(${cell})"`:move?'aria-disabled="true" tabindex="-1"':'disabled'}>${signs[kind]}</button>`
 }).join('')
 return `<div class="ocean"><b></b>${[...letters].map(c=>'<b>'+c+'</b>').join('')}${rows}${flotilla(chart)}</div>`
}
function opponentField(x,live){
 if(!live||!x.targets?.length||x.names.length===2)return ''
 return `<label class="chooseFoe">Цель <select id="chosenFoe" onchange="if(state.room.mode==='fleet')chooseSea();">${x.targets.map(n=>`<option value="${n}">${esc(x.names[n])}</option>`).join('')}</select></label>`
}
function chosenTarget(){return $('chosenFoe')?+$('chosenFoe').value:undefined}
function pairPick(vote){send('submit',{vote,target:chosenTarget()})}
function chooseSea(){
 seaTarget=chosenTarget()
 document.querySelectorAll('[data-water]').forEach(board=>board.hidden=+board.dataset.water!==chosenTarget())
}
let berth=-1,dockHistory=[],dockStamp
function fitHull(cell,down,slot=berth){
 const length=shipSizes[slot<0?slipway.length:slot]
 if(!length||cell<0||cell+(length-1)*(down?10:1)>99||!down&&cell%10+length>10)return
 const hull=Array.from({length},(_,i)=>cell+i*(down?10:1))
 const others=slipway.filter((_,i)=>i!==slot).flat()
 if(hull.every(n=>others.every(p=>Math.abs(p%10-n%10)>1||Math.abs(Math.floor(p/10)-Math.floor(n/10))>1)))return hull
}
function refit(plan){
 dockHistory.push(slipway)
 if(dockHistory.length>50)dockHistory.shift()
 slipway=plan
 berth=-1
 drawDock()
}
function layKeel(cell){
 const found=slipway.findIndex(h=>h.includes(cell))
 if(found>=0){
  berth=found===berth?-1:found
  if(berth>=0)vertical=slipway[berth][1]-slipway[berth][0]===10
  return drawDock()
 }
 if(berth<0&&slipway.length===10)return note('Сначала выберите корабль')
 const hull=fitHull(cell,vertical)
 if(!hull)return note('Нужны свободные клетки и зазор вокруг корабля')
 refit(berth<0?[...slipway,hull]:slipway.map((h,i)=>i===berth?hull:h))
}
function turnHull(){
 vertical=!vertical
 const held=slipway[berth]
 if(held){
  const anchors=held.flatMap(p=>held.map((_,i)=>p-i*(vertical?10:1)).filter(n=>vertical||Math.floor(n/10)===Math.floor(p/10)))
  const hull=anchors.map(n=>fitHull(n,vertical)).find(Boolean)
  if(hull){
   dockHistory.push(slipway)
   slipway=slipway.map((h,i)=>i===berth?hull:h)
  }else note('Здесь тесно. Выберите подсвеченную клетку для поворота.')
 }
 drawDock()
}
function drawDock(){
 const fleet=slipway.flat(),next=shipSizes[slipway.length],held=slipway[berth]
 $('dock').innerHTML=`<div class="spread"><b>${held?'Выбран · '+held.length+' пал.':next?'Следующий · '+next+' пал.':'Все на борту!'}</b><button onclick="turnHull()" ${held?.length===1?'disabled':''}>${vertical?'↓':'→'} Повернуть</button></div>
 <small>${held?'Зелёная клетка — новое начало. Повторное нажатие на корабль отменит выбор.':'Нажмите на корабль, чтобы передвинуть или повернуть его.'}</small>
 ${ocean(Array.from({length:100},(_,i)=>fleet.includes(i)?'ship':'water'),'layKeel')}
 <div class="row"><button onclick="refit([])">Вручную</button><button ${dockHistory.length?'':'disabled'} onclick="slipway=dockHistory.pop();berth=-1;drawDock()">↶ Назад</button><button onclick="shuffleFleet()">🎲 Расставить</button></div>
 <button class="primary wide" ${next?'disabled':''} onclick="send('submit',{boats:slipway.slice()})">Готово · ${slipway.length}/10</button>`
 if(held)$('dock').querySelectorAll('.ocean button').forEach((tile,n)=>{
  if(held.includes(n))tile.classList.add('moored')
  else if(!fleet.includes(n)&&fitHull(n,vertical))tile.classList.add('berth')
 })
}
function shuffleFleet(){
 const shuffled=[]
 for(const length of shipSizes){
  vertical=Math.random()<.5
  const allowed=Array.from({length:100},(_,n)=>n).filter(n=>vertical?n+(length-1)*10<100:n%10+length<=10)
  const docks=allowed.map(n=>Array.from({length},(_,i)=>n+i*(vertical?10:1))).filter(h=>h.every(n=>shuffled.flat().every(p=>Math.abs(p%10-n%10)>1||Math.abs(Math.floor(p/10)-Math.floor(n/10))>1)))
  if(!docks.length)return refit(state.panel.plan.slice())
  shuffled.push(docks[Math.floor(Math.random()*docks.length)])
 }
 refit(shuffled)
}
function seaBattle(x,active,seat){
 if(!x.maps)return active?'<section class="stack dock" id="dock"></section>':'<div class="lighthouse">⚓</div>'
 const all=x.names.map((_,i)=>i)
 const focus=x.targets?.includes(seaTarget)?seaTarget:x.targets?.[0]
 const boards=(seat<0?all:[...all.filter(i=>i!==seat),seat]).map(i=>{
  const chart=i===seat&&x.own?x.own:x.maps[i]
  return `<section ${seat>=0&&i!==seat&&x.names.length>2&&x.action==='fire'?`data-water="${i}" ${i===(active?focus:seaTarget!==seat&&all.includes(seaTarget)?seaTarget:all.find(n=>n!==seat))?'':'hidden'}`:''}><div class="spread"><b>${i===seat?'Ваш флот':esc(x.names[i])}</b><small>Палуб · ${20-chart.filter(v=>v==='hit'||v==='wreck').length}</small></div>${ocean(chart,active&&i!==seat?'pairPick':'',x.last?.[0]===i?x.last[1]:null)}</section>`
 })
 return (x.action==='fire'&&seat>=0&&x.names.length>2?`<div class="seaTarget">${opponentField(x,active)||'<b>Ход соперника</b>'}</div>`:'')+'<div class="seaPair">'+boards.join('')+'</div><small>● Мимо　✹ Попадание　× Потоплен</small>'
}
function pairTable(s,pane){
 const x=s.panel,active=x.participate&&!s.done,seat=x.names.indexOf(s.me),mode=s.room.mode
 let stage=''
 if(mode==='fleet')stage=seaBattle(x,active,seat)
 if(x.grid){
  const legend=x.names.map((n,i)=>['🔴 ','🟡 ','🟢 ','🟣 '][i]+esc(n)).join('　')
  stage=`<b>${legend}</b><div class="gravity">${Array.from({length:7},(_,col)=>`<button class="chute" aria-label="Столбец ${col+1}" ${active&&!x.grid[col]?`onclick="pairPick(${col})"`:'disabled'}>${Array.from({length:6},(_,r)=>{
   const i=r*7+col
   return `<i style="--fall:-${(r+1)*115}%" class="disc disc${x.grid[i]} ${x.last===i?'fall':''} ${x.streak?.includes(i)?'shine':''}"></i>`
  }).join('')}</button>`).join('')}</div>`
 }
 if(mode==='cipher'){
  if(active)stage=`<form class="row" onsubmit="event.preventDefault();send('submit',{line:this.elements.pin.value})"><input name="pin" maxlength="4" inputmode="numeric" pattern="[0-9]{4}" placeholder="0 0 0 0" autocomplete="off" required><button class="primary">${x.action==='lock'?'Загадать':'Проверить'}</button></form>`
  if(x.mine)stage+=' <b>Ваша цель · '+esc(x.seeking)+'　Ваш код · '+esc(x.mine)+'</b>'
  if(x.personalLog)stage+=`<div class="logs soloLog"><section><strong>Ваши попытки</strong>${x.personalLog.map(([n,b,c])=>`<div><b>${n}</b> 🐂 ${b} 🐄 ${c}</div>`).join('')}</section></div>`
  if(x.logs)stage+='<div class="logs">'+x.logs.map((log,i)=>`<section><strong>${esc(x.names[i])}${x.codes?' · '+esc(x.codes[i]):''}</strong>${log.map(([n,b,c])=>`<div><b>${n}</b> 🐂 ${b} 🐄 ${c}</div>`).join('')}</section>`).join('')+'</div>'
 }
 if(x.faces)stage='<div class="twins">'+x.faces.map((f,i)=>`<button class="${f?'turned':''} ${x.flash?.includes(i)?'shine':''}" ${!active?'disabled':f?'aria-disabled="true" tabindex="-1"':`onclick="pairPick(${i})"`}>${f||'✦'}</button>`).join('')+'</div>'
 if(x.coins)stage='<div class="treasure">'+x.coins.map((v,i)=>`<div><button ${active?`onclick="pairPick(${i})"`:'disabled'}><span>${['👑','💎','🪙'][i]}</span>${v}</button>${x.crews?`<b>+${x.cuts[i]}</b><small>${x.crews[i].map(esc).join(', ')||'Пусто'}</small>`:''}</div>`).join('')+'</div>'
 if(x.number)stage=`<small>${x.trail.join(' → ')}</small><div class="balloon">${x.number}</div>${active?'<div class="row"><button onclick="pairPick(0)">↓ Ниже</button><button class="yellow" onclick="pairPick(1)">↑ Выше</button></div>':''}${x.predictions?.map(([n,b,v])=>`<b>${esc(n)} ${b?'↑':'↓'} +${v}</b>`).join(' ')||''}`
 const gains=x.gains?.map(g=>`<b class="chip">${esc(g.name)} +${g.amount}</b>`).join(' ')||''
 pane.innerHTML=`<div class="sheet stack tabletop ${mode==='fleet'&&x.action==='fire'?'navalRound':''}" style="--wash:${types[mode][3]}"><div class="spread"><h2>${esc(x.title)}</h2>${x.action==='reveal'&&!x.pause?onward('Дальше'):''}</div><div class="seaReport">${esc(x.note)}</div>${mode==='fleet'&&x.action==='fire'?`<b>${active?'Ваш ход':'Наблюдайте за полем'}</b>`:s.done?'<b>✓ Принято · ждём остальных</b>':active?'<b>Ваш ход</b>':''}${stage}<div>${gains}</div></div>`
 if(active&&['drop','flip','chest','higher','fire','harbour'].includes(x.action)){
  const hint=x.action==='higher'?'W / ↑ — выше, S / ↓ — ниже':(x.action==='drop'||x.action==='chest'?'A / D или ← →':'WASD или стрелки')+' · Enter — выбрать'
  pane.querySelector('.tabletop').insertAdjacentHTML('beforeend',`<small class="keyboardTip">На ПК · ${hint}</small>`)
 }
 if(mode==='fleet'&&x.action==='fire'&&$('chosenFoe')){
  if(x.targets.includes(seaTarget))$('chosenFoe').value=seaTarget
  chooseSea()
 }
 if($('dock')){
  if(dockStamp!==s.stamp){
   dockStamp=s.stamp
   seaTarget=null
   berth=-1
   dockHistory=[]
   slipway=x.plan.slice()
  }
  drawDock()
 }
 if(x.gains)celebrateTable()
}
function celebrateTable(){
 if(matchMedia('(prefers-reduced-motion: reduce)').matches)return
 const shower=document.createElement('div')
 shower.className='shower'
 for(let i=0;i<58;i++){
  const fleck=document.createElement('i')
  fleck.style.cssText=`left:${Math.random()*100}%;background:hsl(${Math.random()*360} 92% 61%);animation-delay:${Math.random()*.55}s`
  shower.append(fleck)
 }
 document.body.append(shower)
 setTimeout(()=>shower.remove(),2700)
}
const tablePaint=document.createElement('style')
tablePaint.textContent=`
#pickHint[hidden],#modeSetup[hidden],.mode[hidden]{display:none!important}
@media(prefers-reduced-motion:no-preference){
 .mode:not([hidden]){animation:shelfIn .28s ease-out backwards}
 .mode:nth-child(3n){animation-delay:.06s}.mode:nth-child(3n+2){animation-delay:.03s}
 .mode .icon{display:inline-block}.brand img{animation:mascotWave 5s ease-in-out infinite}
 .rank{animation:shelfIn .5s ease-out backwards}.rank:nth-child(even){animation-delay:.12s}
 .mode.on{box-shadow:0 4px #251945,0 0 0 4px #8e67eb}
}
@keyframes shelfIn{from{transform:translateY(7px);opacity:0}}
@keyframes mascotWave{0%,75%,100%{transform:rotate(-8deg)}80%,90%{transform:rotate(8deg)}85%,95%{transform:rotate(-12deg)}}
.headFilter{margin:10px 0;padding:8px 12px;border-radius:16px;background:linear-gradient(115deg,#c8f6ff,#e2dbff,#ffdfed)}.headFilter select{padding:7px;max-width:100%;width:auto}
.mode:hover .icon{transform:rotate(-12deg) scale(1.2)}.mode .icon{transition:transform .2s}.mode.on .icon{animation:popIn .35s ease-out}
.steadySea #root,.steadySea #root *:not(.pal,.pal *),.steadySea #status *:not(.pal,.pal *){animation:none!important;transition:none!important}
.steadySea .seaReport{min-height:3em;line-height:1.4}.navalRound h2{width:100%;margin:0;line-height:1.2;min-height:1.2em}
.steadySea .seaTarget{height:52px;display:grid;align-items:center}.steadySea .seaPair section>.spread{min-height:2.6em}
.steadySea .ocean button:active{transform:none;box-shadow:none}.steadySea .splash:after{animation:none!important;transform:none;opacity:.72}
@media(max-width:600px){.navalRound h2{min-height:2.4em}.steadySea .seaReport{min-height:4.2em}}
.tabletop{width:min(100%,960px);margin:auto;text-align:center;overflow-wrap:anywhere;background:linear-gradient(165deg,var(--wash),white 65%);padding:clamp(8px,2vw,20px)}
.tabletop .row{justify-content:center}.tabletop h2{margin:auto}.tabletop button:disabled{opacity:1;cursor:default}.tabletop input{max-width:200px;text-align:center;letter-spacing:5px;font-weight:bold}
.dock,.ocean{width:min(100%,460px);margin:auto}.dock button{font-size:14px;padding:8px}
.dock .ocean .moored{background:#ffdf56;box-shadow:inset 0 0 0 2px #fff}
.dock .ocean .berth{background:#75efaf;color:#104938}
.berth:after{content:'+'}
.dock button:disabled{opacity:.55}
.fleetArt{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;filter:drop-shadow(0 2px 1px #082a5060)}
.fleetArt .sunken{filter:grayscale(.8);opacity:.85}
.ocean button.ship,.ocean button.wreck{background:#75d6f1;box-shadow:none;color:transparent}
.ocean{position:relative;display:grid;aspect-ratio:1;grid-template-rows:repeat(11,minmax(0,1fr));grid-template-columns:repeat(11,1fr);align-items:center;background:#122e5d;color:white;border:3px solid #122e5d;border-radius:14px;overflow:hidden;font-size:12px}
.ocean button{display:grid;place-items:center;position:relative;padding:0;aspect-ratio:1;border:1px solid #133b6a;border-radius:3px;box-shadow:none;background:#80e0fa;color:#114979;font-size:clamp(13px,3vw,22px);line-height:1}
.ocean .water:enabled:hover{background:#ffde60}.ocean .foam{background:#c9ecf8}.ocean .ship{background:#475884;box-shadow:inset 0 0 0 3px #778aba}.ocean .hit{color:#fff577;background:#f04d23}.ocean .wreck{background:#a22354;color:white}.ocean .splash{outline:2px solid #fff;outline-offset:-3px}
.splash:after{content:'';position:absolute;inset:15%;border-radius:100%;border:4px solid white;animation:ripple .8s ease-out forwards;pointer-events:none;z-index:2}.splash.hit:after,.splash.wreck:after{background:#ffbf13;border-color:#ff5025}
.seaPair,.logs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.seaPair section{min-width:0}.seaPair .spread{margin-bottom:6px}.logs.soloLog{grid-template-columns:1fr}.logs{gap:6px}.logs section{background:white;border-radius:15px;padding:6px;font-size:clamp(12px,3vw,18px)}.logs section div{padding:6px 0;border-top:1px solid #dcd7ec}.logs section div:first-of-type{background:#faf0c3;animation:popIn .3s}
.gravity,.twins,.treasure{display:grid;gap:6px;padding:10px;border-radius:22px;max-width:540px;width:100%;margin:auto}
.disc.disc3{background:radial-gradient(circle at 38% 30%,#bbffab,#1acc76 64%)}.disc.disc4{background:radial-gradient(circle at 38% 30%,#f0abff,#d541ed 64%)}
.chooseFoe{display:flex;align-items:center;justify-content:center;gap:12px;font-weight:bold}.chooseFoe select{min-width:145px;max-width:70%;color:#251c38;background:#fff2ad}
.gravity{background:linear-gradient(145deg,#425ffd,#3419a7);grid-template-columns:repeat(7,1fr);overflow:hidden;box-shadow:0 6px #21174f}
.chute{background:none;display:grid;gap:6px;border:0;padding:0;box-shadow:none}.chute:enabled:hover{background:#959cff}.disc{aspect-ratio:1;border-radius:50%;background:#19124d;box-shadow:inset 0 4px 0 #0004,0 2px 0 #ffffff60}
.disc1{background:radial-gradient(circle at 38% 30%,#ffa397,#ff204f 60%)}.disc2{background:radial-gradient(circle at 38% 30%,#fffca4,#ffb600 64%)}.fall{animation:fallIn .48s ease-in}.shine{outline:3px solid white;outline-offset:-4px;filter:drop-shadow(0 0 5px gold)}
.twins{grid-template-columns:repeat(4,1fr);max-width:445px}.twins button{border-radius:15px;aspect-ratio:1;padding:0;background:linear-gradient(130deg,#6944fb,#b240dc);color:#ffdc68;font-size:clamp(22px,6vw,46px)}.twins .turned{background:white;animation:flipIn .4s}
.treasure{grid-template-columns:repeat(3,minmax(0,1fr))}.treasure button{padding:12px 0;width:100%;background:#fa8d70;font-size:clamp(20px,4vw,36px)}.treasure div:nth-child(2) button{background:#9cdfff}.treasure div:last-child button{background:#b3f198}.treasure span,.treasure small,.treasure b{display:block}.treasure span{font-size:clamp(34px,7vw,68px);animation:bob 1.8s ease-in-out infinite alternate}.treasure b{margin-top:14px;font-size:24px;animation:popIn .5s}
.balloon,.lighthouse{font-size:65px;font-weight:900;margin:15px auto;animation:bob 1.2s ease-in-out infinite alternate}.balloon{color:white;background:radial-gradient(circle at 30% 20%,#ff9983,#e22470 65%);width:140px;border-radius:54% 54% 48% 48%;line-height:155px;box-shadow:0 7px 0 #a31552;animation:popIn .5s}
.shower{position:fixed;inset:0;overflow:hidden;pointer-events:none;z-index:500}.shower i{position:absolute;width:10px;height:17px;top:-20px;animation:rain 2s linear forwards}
@media(max-width:700px){.seaPair{grid-template-columns:1fr}.seaPair section:last-child{width:85%;margin:auto}.seaPair section[data-water]{width:100%}.dock .row{gap:5px}.tabletop .ocean{font-size:11px}}
@keyframes rain{to{transform:translate(30px,110vh) rotate(710deg)}}
@keyframes fallIn{from{transform:translateY(var(--fall))}75%{transform:none}88%{transform:translateY(-28%)}}
@keyframes flipIn{from{transform:rotateY(90deg)}}
@keyframes popIn{from{transform:scale(.6);opacity:0}70%{transform:scale(1.06)}}
@keyframes ripple{to{transform:scale(3.8);opacity:0}}
@keyframes bob{to{transform:translateY(-7px) rotate(5deg)}}
@media(prefers-reduced-motion:reduce){.tabletop *,.tabletop *:after,.mode.on .icon,.shower i{animation:none!important}}
`
document.head.append(tablePaint)
