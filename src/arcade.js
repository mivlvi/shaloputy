const crewHue=['#ff5679','#29dcf4','#ffe353','#c980ff']
const arcadeTheme={highnoon:['#492046','#c75243','🌵'],citadel:['#202553','#3a689a','🏰'],portraits:['#2f1e5d','#8255b9','🔎']}
function choicePad(x,i,tag,style=''){
 return `<button class="arcPick" style="${style}" ${x.blocked?.includes(i)?'disabled':''} onclick="pairPick(${i})">${tag}</button>`
}
function mugshot(n,name){
 const tint=n&8?'#ff9ccd':'#90dcff'
 return `<div class="mug" style="--card:${tint}"><svg viewBox="0 0 90 82" aria-hidden="true">
 <path d="M12 85 Q15 60 45 60 Q75 60 78 85" fill="#6c4ac9" stroke="#262040" stroke-width="3"/>
 <rect x="17" y="12" width="56" height="59" rx="26" fill="#ffcd84" stroke="#262040" stroke-width="3"/>
 <path d="M17 33q-3-26 26-26t30 24L45 22 17 35" fill="#7b392e"/>
 <g fill="#292143"><circle cx="33" cy="40" r="3"/><circle cx="57" cy="40" r="3"/></g>
 <path d="M39 59q6 5 12 0" fill="none" stroke="#342040" stroke-width="2.5"/>
 ${n&1?'<path d="M9 22h12L25 4h39l5 18h12v5H9Z" fill="#212041"/><path d="M22 18h46" stroke="#e8b839" stroke-width="5"/>':''}
 ${n&2?'<g fill="none" stroke="#202040" stroke-width="3"><circle cx="32" cy="40" r="10"/><circle cx="58" cy="40" r="10"/><path d="M42 40h6"/></g>':''}
 ${n&4?'<path d="M45 51Q36 46 27 57Q39 60 45 55Q51 60 63 57Q54 46 45 51" fill="#412630"/>':''}</svg><b>${esc(name)}</b></div>`
}
function portraitsPanel(x,active){
 const face=x.cast.map((name,i)=>{
  const gone=x.remaining&&!x.remaining.includes(i)
  return `<button class="suspect" ${!active||gone?'disabled':''} onclick="if(confirm('Ваш выбор — ${name}? При ошибке вы проиграете.'))pairPick(${4+i})" style="opacity:${gone?.18:1}">${mugshot(i,name)}</button>`
 }).join('')
 const paths=x.trace?.map(([i,yes])=>esc(x.options[i])+' '+(yes?'Да':'Нет')).join(' · ')
 return `${x.identity!=null?'<b>Ваш секрет · '+x.cast[x.identity]+' · Ищете персонажа игрока '+esc(x.seeking)+'</b>':''}${x.answers?x.answers.map((v,i)=>esc(x.names[i])+' · '+x.cast[v]).join(' / '):''}
 ${active?'<div class="arcActions">'+x.options.slice(0,4).map((tag,i)=>choicePad(x,i,tag)).join('')+'</div>':''}
 <small>${paths||''}</small><div class="identityList">${face}</div>`
}
function rushUpdate(s){
 const x=s.panel
 if(x.action==='trigger'){
  const trigger=$('hammer')
  if(!trigger)return
  if(s.rush.green&&!trigger.classList.contains('shoot')){trigger.classList.add('shoot');trigger.textContent='ОГОНЬ!';keysound(850)}
  return
 }
}
function arcadeView(s,pane){
 const x=s.panel,active=x.participate&&!s.done,seat=x.names.indexOf(s.me),mode=s.room.mode
 const [dark,light,badge]=arcadeTheme[mode]
 let body='',pad=''
 const palette={'Красный':'#ff777e','Синий':'#7ec4ff','Жёлтый':'#ffdf67','Зелёный':'#75e4a7','Белый':'#fff','Лиловый':'#ceb2ff'}
 const bars=x.bars?`<div class="arcStats">${x.names.map((n,i)=>`<div><div class="spread"><b><span style="color:${crewHue[i]}">${i+1}.</span> ${esc(n)}</b><strong>${x.bars[i]}</strong></div><div class="life"><i style="width:${x.bars[i]*100/x.cap}%"></i></div>${x.fuel?'⚡ '+x.fuel[i]+'/5':''}${x.treasury?`🪙 ${x.treasury[i]} (+${x.income[i]}) · 🛡 ${x.walls[i]} · ⚔ ${x.troops[i]}`:''}</div>`).join('')}</div>`:''
 if(x.action==='trigger')body=`<button class="hammer" id="hammer" ${active?'onpointerdown="pairPick(0)" onclick="if(!event.detail)pairPick(0)"':'disabled'}>ЖДИТЕ…</button>`
 else if(x.cast)body=portraitsPanel(x,active)
 else{
  if(mode==='citadel'&&x.bars)body=fortress(x)
  else if(mode==='highnoon'&&x.bars){
   body=`<div class="clash ${mode}">${x.names.map((name,i)=>`<div style="opacity:${x.bars[i]||mode==='highnoon'?1:.35}"><small>${esc(name)}</small><div class="${x.losses?.[i]?'ouch':x.strike===i||x.blows?.[i]!=null?'charge':''}"><span>${'🤠'}</span>${x.losses?.[i]?'<b>−'+x.losses[i]+'</b>':''}</div></div>`).join('')}${x.names.length===2?'<em>VS</em>':''}</div>`
  }else body=`<div class="arcBadge">${badge}</div>`
  if(active&&x.options)pad=`<div class="arcActions">${x.options.map((tag,i)=>choicePad(x,i,esc(tag),palette[tag]?'background:'+palette[tag]:'' )).join('')}</div>`
 }
 const recap=x.gains?.map(g=>`<b class="chip">${esc(g.name)} +${g.amount}</b>`).join(' ')||''
 pane.innerHTML=`<div class="arcHold" style="--deep:${dark};--shine:${light}"><h2>${esc(x.title)}</h2><div>${esc(x.note)}</div>${bars}${opponentField(x,active)}${body}
 ${x.clue?`<div class="arcClue">${esc(x.clue)}</div>`:''}
 ${s.done?(mode==='highnoon'&&x.action==='trigger'?'<b>Фальстарт · ждите следующей перестрелки</b>':'<b>✓ Принято · ждём остальных</b>'):active?'':!s.host&&x.action!=='reveal'&&!x.clue?'<b>Ход соперника</b>':''}
 ${active&&x.action==='trigger'?'<small class="keyboardTip">На ПК · пробел — выстрел</small>':''}${pad}${recap}${x.gains?onward('Дальше'):''}</div>`
 if(x.gains&&x.gains.some(g=>g.amount))celebrateTable()
 if(x.losses?.some(Boolean))keysound(110,0,.1,.25)
}
const arcadePaint=document.createElement('style')
arcadePaint.textContent=`
.arcHold{display:flex;flex-direction:column;align-items:stretch;gap:12px;width:min(100%,850px);padding:clamp(10px,2vw,24px);margin:auto;background:radial-gradient(ellipse at 30% 5%,var(--shine),var(--deep) 85%);border:3px solid #211637;box-shadow:0 6px #211637;color:white;border-radius:26px;text-align:center;overflow-wrap:anywhere;isolation:isolate}
.arcHold h2{color:white;font-size:clamp(21px,3vw,32px);line-height:1.02;margin:0;text-shadow:0 2px #25163466}
.arcHold button,.arcHold .chip,.arcHold select,.arcHold input{color:#211930}.arcHold .primary{color:white}.arcHold small{color:#fffc;font-size:14px}
.arcHold button{touch-action:manipulation}.arcHold .row{justify-content:center}.arcHold input{max-width:100%}
.arcBadge{font-size:clamp(68px,11vw,120px);animation:bob 1.4s ease-in-out infinite alternate}
.arcActions,.arcStats{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.arcActions .arcPick:only-child{grid-column:span 2}.arcHold .arcPick{padding:14px 6px;min-height:53px;font-size:clamp(15px,2vw,20px);background:#ffde60}
.arcActions .arcPick:nth-child(even){background:#91f0e2}.arcHold .arcPick:disabled{opacity:.42}
.arcStats>div{background:#160f38a8;border-radius:14px;padding:10px}.life{border-radius:8px;overflow:hidden;background:#ffffff30;margin:6px 0}.life i{height:10px;display:block;background:linear-gradient(90deg,#ff485f,#ffb58e)}.arcStats div+div .life i{background:linear-gradient(90deg,#33bad9,#8affe5)}
.arcClue{background:#fff5da;border:3px solid #231b3e;color:#29203a;white-space:pre-line;font-size:clamp(18px,2.1vw,25px);padding:14px;border-radius:16px;line-height:1.5;font-weight:bold}
.identityList{display:grid;width:min(100%,590px);margin:auto;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}
.arcHold .suspect{padding:0;border-radius:11px;overflow:hidden}.arcHold .suspect:disabled,.arcHold .hammer:disabled{opacity:1}
.mug{background:var(--card);display:grid;padding-bottom:5px;font-size:clamp(12px,2vw,18px)}.mug svg{width:100%;margin:auto;max-height:90px}
.arcHold .hammer{width:min(100%,390px);aspect-ratio:1.7;margin:16px auto;font-size:clamp(32px,6vw,65px);font-weight:900;background:#ffc16d;border-radius:42px;border:5px solid #291534;box-shadow:0 10px #291534}
.arcHold .shoot{background:#7fff92;box-shadow:0 0 60px #4aff48;animation:popIn .16s}
.clash{display:flex;position:relative;align-items:center;justify-content:space-around;min-height:130px;border-radius:20px;overflow:hidden;background:repeating-linear-gradient(-40deg,#fff1 0 12px,#08052d20 12px 24px)}
.clash>div{flex:1;min-width:0}.clash>div small{display:block;font-size:13px}.clash:has(>div:nth-child(3))>div>div{font-size:clamp(34px,10vw,83px)}
.clash>div:nth-child(3) span{filter:hue-rotate(70deg)}.clash>div:nth-child(4) span{filter:hue-rotate(300deg)}
.clash>div>div{font-size:clamp(64px,12vw,128px);position:relative;--jump:45%}.clash div+div{--jump:-45%}.clash span{display:block;filter:drop-shadow(0 6px 1px #170e3f77)}.clash>div+div span{transform:scaleX(-1);filter:hue-rotate(210deg)}
.clash em{position:absolute;background:#fff46c;color:#24153e;padding:10px;border-radius:50%;font-weight:1000;font-size:24px;transform:rotate(-15deg)}
.clash b{position:absolute;top:15%;right:0;font-size:28px;color:#ffef53;text-shadow:0 3px 1px #391c30;animation:floatAway 1.2s ease-out both}
.ouch{animation:arcHit .55s .26s}.charge{animation:arcDash .58s}
@keyframes arcHit{30%,70%{transform:rotate(-12deg);filter:brightness(2)}50%{transform:rotate(12deg)}}
@keyframes arcDash{40%{transform:translateX(var(--jump)) scale(1.15)}}
@keyframes floatAway{from{transform:translateY(50px)}to{transform:translateY(-20px)}}
@media(prefers-reduced-motion:reduce){.arcHold *{animation:none!important}}
`
document.head.append(arcadePaint)
function fortress(x){
 const bases=x.names.map((_,i)=>{
  const tall=36+x.bars[i]*.32
  const shade=crewHue[i]
  return `<g transform="translate(${x.names.length>2?(i+.5)*480/x.names.length-57:i?480:0} ${x.names.length>2?26:0}) scale(${x.names.length>2?.8:i?-1:1} ${x.names.length>2?.8:1})">
  <g transform="translate(0 ${130-tall})"><path d="M66 4V-38" stroke="#291a40" stroke-width="3"/><path fill="${shade}" d="M66-37h37l-7 8 7 8H66Z"/>
  <rect x="28" width="79" height="82" fill="#c8b7b2"/><path d="M53 72V38a14 14 0 0 1 28 0v34" fill="#472e47"/>
  ${[16,86].map(col=>`<g transform="translate(${col} -6)"><path d="M0 94V0H8V8H14V0H22V8H28V0H36V94" fill="#ffe1af" stroke="#584665" stroke-width="2"/><path d="M3 16H33" stroke="${shade}" stroke-width="5"/><path d="M18 25v15" stroke="#51325b" stroke-width="6"/></g>`).join('')}</g>
  ${x.walls?.[i]?`<rect x="125" y="${126-x.walls[i]}" width="13" height="50" fill="#8597b9" stroke="#443f62"/>`:''}
  ${x.names.length>2&&x.losses?.[i]?'<circle cx="65" cy="50" fill="#ffb332"><animate attributeName="r" values="0;42;0" dur=".9s"/></circle>':x.names.length===2&&x.losses?.[1-i]?'<circle fill="#ffb332" stroke="#ff583c" stroke-width="3" r="6"><animateMotion path="M104 60 Q235 -52 404 89" dur=".85s" fill="freeze"/></circle><circle cx="404" cy="89" fill="#ffe679" opacity="0"><animate attributeName="r" begin=".85s" dur=".6s" from="5" to="45"/><animate attributeName="opacity" begin=".85s" dur=".6s" from="1" to="0"/></circle>':''}</g>`
 }).join('')
 return `<svg viewBox="0 0 480 155" style="border-radius:16px;background:#8698da"><circle cx="230" cy="40" r="24" fill="#ffe78a"/><path d="M0 122L85 28L145 88L193 55L260 100L357 41L480 106V155H0" fill="#50579a"/><path d="M0 134L156 87L204 114L317 60L480 141V155H0" fill="#353b7a"/>${bases}<path d="M0 128H480V155H0" fill="#387466"/><path d="M0 128H480" stroke="#c8ed76" stroke-width="7"/></svg>`
}