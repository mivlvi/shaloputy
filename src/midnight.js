const aurora=['#7bffb4','#ff668a','#ffc942','#65caff','#d593ff','#ff923c','#00edec','#fc82d7','#cdf342','#a5abff','#fd6b44','#f6f5dc','#f9af7d','#63efa1','#edcaef','#accfff']
const houses=['Пламя','Прилив','Чаща','Гроза'],sigils=['✹','≈','❧','ϟ'],tints=['#f36a39','#29dce8','#8bdc61','#c897ff']
const keepers=['Искринка','Огнелиса','Жарокрыл','Вулкан','Водоворот','Жемчужина','Рифозуб','Левиафан','Грибничек','Листолап','Мшистый','Роголесье','Искорка','Полночь','Громолап','Буревестник']
function emblem(v){
 const h=v>>2
 return `<article class="keeper" style="--jewel:${tints[h]}"><div class="etched"><div class="beastArt" style="background-position:${v%4*100/3}% ${h*100/3}%"><i>${v%4+1}</i><span>${sigils[h]}</span></div><b>${keepers[v]}</b><small>✦ ${houses[h]} ✦</small></div></article>`
}
function element(v){return `<strong style="color:${tints[v]}">${sigils[v]} ${houses[v]}</strong>`}
function midnightView(s,pane){
 const x=s.panel,act=x.action,seat=x.names.indexOf(s.me),playing=x.participate&&!s.done
 let show='',tools='',gains=(x.gains||[]).map(p=>`<b class="chip">${esc(p.name)} +${p.amount}</b>`).join(' ')
 if(s.room.mode==='coil'){
  if(act==='joinring'){
   show=`<div class="rainbow">● ● ● ◉</div><b>Не кусайте себя! Укус за хвост крадёт длину. При встрече голов побеждает длиннейшая змейка.</b>`
   if(playing)tools=`<button class="mint" onclick="pairPick(0)" style="background:${aurora[seat]}">Я готов · № ${seat+1}</button>`
  }else{
   show=`<canvas id="ring" width="1140" height="780"></canvas><div id="coilRanks"></div>`
   if(playing)tools=`<b id="coilName" style="color:${aurora[seat]}">Вы · № ${seat+1} · ${esc(s.me)}</b><div id="helm">${['↑','→','↓','←'].map((arrow,i)=>`<button aria-label="${['Вверх','Вправо','Вниз','Влево'][i]}" style="--h:${aurora[seat]}" onpointerdown="event.preventDefault();pairPick(${i})" onclick="if(!event.detail)pairPick(${i})">${arrow}</button>`).join('')}</div><small>Свайп или кнопки · На ПК — WASD или стрелки</small>`
  }
 }else if(s.room.mode==='gesture'){
  if(x.words&&playing)tools='<div class="grid">'+x.words.map((w,i)=>`<button class="mint" onclick="pairPick(${i})">${esc(w)}</button>`).join('')+'</div>'
  if(x.secretWord){
   show=`<small>Только для вас · покажите без слов</small><h1>${esc(x.secretWord)}</h1>Кто угадал вслух?`
   tools='<div class="grid">'+x.names.map((n,i)=>i===seat?'':`<button class="mint" onclick="pairPick(${i})">${esc(n)}</button>`).join('')+'</div>'
  }else if(act==='mimeword'&&playing)tools=`<form class="stack" onsubmit="event.preventDefault();send('submit',{line:this.elements.word.value});this.elements.word.select()"><input name="word" placeholder="Что показывают?" maxlength="110" autocomplete="off" required><button class="mint">Угадать</button></form>`
  else if(!x.words)show='<div class="panto">🐊</div>'
 }else if(x.lot!=null){
  show=`<div class="singleKeeper">${emblem(x.lot)}</div><strong>${(x.lot%4+1)*10} очков · +20 за каждую карту той же стихии у вас</strong>`
  if(x.bids)show+='<div class="row">'+x.bids.map((bid,i)=>`<span class="chip">${esc(x.names[i])} · ${bid} 🪙</span>`).join('')+'</div>'
  if(playing)tools=`<div class="goldBid">Доступно · ${x.purse} 🪙 <b id="offer">Ставка · 1</b><input type="range" min="0" max="${x.purse}" value="1" id="bidVal" oninput="$('offer').textContent=+this.value?'Ставка · '+this.value:'Пас'"><button class="mint" onclick="pairPick(+$('bidVal').value)">Подтвердить</button><button onclick="pairPick(0)">Пас</button></div><small>Моя коллекция · ${x.collection.map(v=>keepers[v]).join(', ')||'Пока пусто'}</small>`
  if(x.upcoming?.length)tools+=`<small>Следом · ${x.upcoming.map(v=>element(v>>2)+' '+(v%4+1)).join('　')}</small>`
 }else if(x.portfolios)show=x.portfolios.map((cards,i)=>`<b>${esc(x.names[i])}</b><div class="handful tiny">${cards.map(emblem).join('')||'—'}</div>`).join('')
 else if(x.aura!=null){
  show=`<b>Стихия поля · ${element(x.aura)} +3</b><small>Единственная карта своей стихии +2 · лидерам +20</small>`
  if(playing)tools=`<div class="handful">${x.grip.map((v,i)=>`<button onclick="pairPick(${i})">${emblem(v)}</button>`).join('')}</div>`
  if(x.field)show+='<div class="handful">'+x.field.map((v,i)=>`<div class="shownCard"><b>${esc(x.names[i])}</b>${emblem(v)}<strong>Сила · ${x.strength[i]}</strong></div>`).join('')+'</div>'
  if(x.forecast?.length)tools+='<small>Дальше · '+x.forecast.map(element).join('　')+'</small>'
 }
 pane.innerHTML=`<section class="night ${s.room.mode} ${s.host?'tv':''}"><div class="spread"><h2>${esc(x.title)}</h2>${x.gains?onward('Дальше'):''}</div>${x.note?'<div>'+esc(x.note)+'</div>':''}${show}${s.done?'<b>✓ Принято · ждём остальных</b>':tools}${gains?'<div class="row">'+gains+'</div>':''}</section>`
 if(x.gains)celebrateTable()
 if($('ring')){
  const board=$('ring')
  let anchor
  board.onpointerdown=e=>{board.setPointerCapture(e.pointerId);anchor=[e.clientX,e.clientY]}
  board.onpointermove=e=>{
   if(!anchor||!playing)return
   const dx=e.clientX-anchor[0],dy=e.clientY-anchor[1]
   if(Math.max(Math.abs(dx),Math.abs(dy))<17)return
   pairPick(Math.abs(dx)>Math.abs(dy)?dx>0?1:3:dy>0?2:0)
   anchor=[e.clientX,e.clientY]
  }
  board.onpointerup=board.onpointercancel=()=>anchor=null
  board.stamp=s.stamp
  coilSync(s)
  requestAnimationFrame(now=>glowField(board,now))
 }
}
function steerCells(action,heading){
 const layout={
  drop:['.gravity .chute',7],flip:['.twins button',4],chest:['.treasure button',3],
  fire:['.seaPair section:not([hidden]) .ocean button',10],harbour:['#dock .ocean button',10]
 }[action]
 if(!layout)return
 const [selector,width]=layout
 const board=action==='fire'?document.querySelector('#task '+selector+'[onclick]')?.closest('.ocean'):null
 const cells=[...(board?board.querySelectorAll('button'):document.querySelectorAll('#task '+selector))]
 const stride=[-width,1,width,-1][heading]
 if(!cells.length||cells.length===width&&Math.abs(stride)===width)return
 const cursor=cells.indexOf(document.activeElement)
 if(cursor<0){
  const first=(stride<0?cells.slice().reverse():cells).find(tile=>tile.hasAttribute('onclick'))
  if(first)first.focus()
  return Boolean(first)
 }
 if((cursor%width===width-1&&stride===1)||(cursor%width===0&&stride===-1))return true
 let next=cursor+stride
 while(cells[next]?.disabled)next+=stride
 cells[next]?.focus()
 return true
}
addEventListener('keydown',e=>{
 const panel=state.panel
 if(state.host||!state.me||state.done||!panel?.participate||state.phase!=='event')return
 if(e.defaultPrevented||e.isComposing||e.altKey||e.ctrlKey||e.metaKey||document.querySelector('dialog[open]'))return
 if(e.target.isContentEditable||e.target.closest?.('input,textarea,select,[role="textbox"]'))return
 const heading=({KeyW:0,KeyD:1,KeyS:2,KeyA:3,ArrowUp:0,ArrowRight:1,ArrowDown:2,ArrowLeft:3})[e.code]??
  ({w:0,d:1,s:2,a:3,ц:0,в:1,ы:2,ф:3,arrowup:0,arrowright:1,arrowdown:2,arrowleft:3})[e.key.toLowerCase()]
 const act=panel.action
 let choice
 if(act==='slither'&&state.serpent)choice=heading
 else if(act==='higher'&&(heading===0||heading===2))choice=heading===0?1:0
 else if(act==='trigger'&&e.code==='Space'&&!e.target.closest?.('button,a'))choice=0
 else if(heading!==undefined&&steerCells(act,heading)){e.preventDefault();return}
 if(choice===undefined)return
 e.preventDefault()
 if(!e.repeat)pairPick(choice)
})
function coilSync(s){
 const canvas=$('ring'),frame=s.serpent||s.panel?.finishRing
 if(!frame||!canvas)return
 const old=canvas.cur
 canvas.cur=frame
 if(!old||frame.t!==old.t){
  canvas.prev=old||frame
  canvas.at=performance.now()
  const seat=s.panel.names.indexOf(s.me)
  if($('helm')&&!frame.snakes[seat]?.length){$('helm').hidden=true;$('coilName').textContent='Вы выбыли · наблюдайте за боем'}
  if(!old||JSON.stringify(old.score)!==JSON.stringify(frame.score)||old.snakes.some((v,i)=>!!v.length!==!!frame.snakes[i].length)){
   $('coilRanks').innerHTML=s.panel.names.map((n,i)=>`<span style="color:${aurora[i]};opacity:${frame.snakes[i].length?1:.5}">${i+1} · ${esc(n)} ${frame.snakes[i].length?'':'✖'} ${frame.score[i]}</span>`).join('')
  }
  canvas.flashes=(canvas.flashes||[]).filter(f=>performance.now()-f.time<650)
  for(const [id,p,i,v] of frame.fx){
   if(id<=(canvas.seen||0))break
   canvas.flashes.push({time:performance.now(),p,i,v})
   if(s.host)keysound(v<0?88:v>1?680:445,0,.03,.1)
  }
  canvas.seen=frame.fx[0]?.[0]||0
 }
}
function glowField(board,now){
 if(!board.isConnected||!board.cur)return
 const ink=board.getContext('2d'),f=board.cur
 const interpolate=Math.min(1,(now-board.at)/f.period)
 const xy=p=>[(p%38+.5)*30,(Math.floor(p/38)+.5)*30]
 const orb=(x,y,r,tone)=>{ink.fillStyle=tone;ink.beginPath();ink.arc(x,y,r,0,Math.PI*2);ink.fill()}
 const floor=ink.createRadialGradient(570,380,0,570,380,670)
 floor.addColorStop(0,'#1c2550');floor.addColorStop(1,'#080e28')
 ink.fillStyle=floor;ink.fillRect(0,0,1140,780)
 const rim=f.rim*30
 for(let x=rim+15;x<1140-rim;x+=30)for(let y=rim+15;y<780-rim;y+=30)ink.fillStyle='#41476a',ink.fillRect(x-1,y-1,2.4,2.4)
 ink.lineWidth=4;ink.strokeStyle='#52fdd6';ink.strokeRect(2+rim,2+rim,1136-2*rim,776-2*rim)
 if(f.rim<8&&f.t%60>47){ink.strokeStyle='rgba(255,86,120,'+(.55+.4*Math.sin(now/110))+')';ink.strokeRect(30+rim,30+rim,1080-2*rim,720-2*rim)}
 for(const p of f.food){
  const [x,y]=xy(p)
  const pulse=6+Math.sin(now/212+p)*2
  ink.shadowBlur=15;ink.shadowColor='#ffc53e';orb(x,y,pulse,'#ffb535');orb(x-1,y-2,pulse*.62,'#fff6bb');ink.shadowBlur=0
 }
 f.snakes.forEach((snake,i)=>{
  if(!snake.length)return
  const hue=aurora[i],before=board.prev.snakes[i]
  let last
  for(let n=snake.length-1;n>=0;n--){
   const [u,v]=xy(snake[n]),[a,b]=xy(before[n]??snake[n])
   const [x,y]=Math.abs(u-a)+Math.abs(v-b)>40?[u,v]:[a+(u-a)*interpolate,b+(v-b)*interpolate]
   const r=n===0?15:Math.min(12,6+(snake.length-n)*1.8)
   ink.shadowBlur=9;ink.shadowColor=hue
   if(last&&Math.hypot(last[0]-x,last[1]-y)<43){ink.strokeStyle=hue;ink.lineWidth=r*1.48;ink.beginPath();ink.moveTo(...last);ink.lineTo(x,y);ink.stroke()}
   orb(x,y,r,hue);ink.shadowBlur=0
   if(n){orb(x,y,r*.54,'#15133750');orb(x-3,y-4,r*.26,'#ffffff85')}
   else{
    ink.save();ink.translate(x,y);ink.rotate(f.dirs[i]*Math.PI/2)
    if(Math.sin(now/160+i)>.36){ink.fillStyle='#ff5a81';ink.fillRect(-2,-24,4,12)}
    for(const side of [-1,1]){orb(7*side,-6,5.7,'white');orb(7*side,-8,3.3,'#101735')}
    ink.restore()
    ink.textAlign='center';ink.font='900 22px Segoe UI';ink.lineWidth=5;ink.strokeStyle='#13102c';ink.strokeText(i+1,x,y+12);ink.fillStyle='white';ink.fillText(i+1,x,y+12)
   }
   last=[x,y]
  }
 })
 for(const boom of board.flashes){
  const age=(now-boom.time)/650
  if(age>1)continue
  const [x,y]=xy(boom.p)
  ink.globalAlpha=1-age
  for(let v=0;v<9;v++){
   const dist=age*(boom.v<0?118:51)
   orb(x+Math.cos(v*.7)*dist,y+Math.sin(v*.7)*dist,5*(1-age),aurora[boom.i])
  }
  ink.fillStyle='white';ink.textAlign='center';ink.font='bold 25px Segoe UI';ink.fillText(boom.v<0?'×':'+'+boom.v,x,y-age*55)
  ink.globalAlpha=1
 }
 if(f.start>0){ink.fillStyle='#121331aa';ink.fillRect(0,0,1140,780);ink.font='900 148px Segoe UI';ink.textAlign='center';ink.fillStyle='#ffde71';ink.fillText(Math.ceil(f.start),570,444)}
 if(state.serpent&&state.stamp===board.stamp)requestAnimationFrame(t=>glowField(board,t))
}
const nocturne=document.createElement('style')
nocturne.textContent=`
.night{display:flex;flex-direction:column;align-items:stretch;gap:12px;background:radial-gradient(ellipse at 50% 30%,#443975,#181733 80%);padding:clamp(10px,2vw,24px);width:min(100%,1080px);margin:auto;border-radius:22px;border:3px solid #211634;box-shadow:0 6px #151533;color:#fff4db;text-align:center;overflow-wrap:anywhere}
.night h2,.night h1{margin:auto;line-height:1.04}.night .row{justify-content:center}.night .chip,.night input,.night button:not(.primary){color:#19132d}.night small{color:#fbf0d7}.night.gesture{background:linear-gradient(145deg,#13756e,#0c303e)}.panto,.rainbow{font-size:clamp(35px,8vw,95px);color:#89fac4;text-shadow:0 0 32px #42f291;animation:bob 1s ease-in-out infinite alternate}
.mint{background:#aafdd2}.night.coil{background:#101331;padding:10px;gap:7px}.night.coil.tv{width:min(100%,1160px)}
#ring{width:100%;height:auto;max-height:62vh;object-fit:contain;touch-action:none;border-radius:12px}
#coilRanks{display:flex;justify-content:center;flex-wrap:wrap;gap:2px 12px;font-size:clamp(12px,2vw,17px);font-weight:750}
#helm{display:grid;grid-template-columns:repeat(3,1fr);gap:7px;width:min(100%,330px);margin:0 auto 6px;touch-action:none;user-select:none}#helm[hidden]{display:none}
#helm button{background:#232956;color:var(--h);border:2px solid var(--h);font-size:32px;padding:2px;box-shadow:0 4px var(--h);min-height:54px;touch-action:none}
#helm button:first-child{grid-column:2}#helm button:nth-child(2){grid-column:3;grid-row:2}#helm button:nth-child(3){grid-column:2;grid-row:2}#helm button:nth-child(4){grid-column:1;grid-row:2}
#helm button:active{background:var(--h);color:#171340}
.handful{display:flex;justify-content:center;align-items:center;gap:12px;flex-wrap:wrap}
.handful>button,.shownCard{padding:0;min-width:0;width:min(175px,45%);border:none;box-shadow:none;background:none;border-radius:17px}
.handful>button:hover{transform:translateY(-5px) rotate(2deg)}.shownCard strong{color:#ffdc91}
.singleKeeper{width:min(53vw,226px);margin:auto}.tiny .keeper{width:106px}
.keeper{padding:4px;position:relative;overflow:hidden;border-radius:16px;background:linear-gradient(133deg,#fff1ad,#9f6334 23%,#ffd986 55%,#a16334 68%,#ffe8a6);box-shadow:0 5px 0 #120b28,0 6px 22px #0006;isolation:isolate;animation:drawn .46s ease-out both}
.keeper:after{content:'';position:absolute;inset:0;pointer-events:none;background:linear-gradient(115deg,transparent 30%,#fff5 41%,transparent 55%);animation:glint 6s ease infinite}
.etched{background:linear-gradient(180deg,var(--jewel),#19142e 84%);padding:4px;border-radius:13px;border:2px solid #341c2c}
.beastArt{aspect-ratio:1;position:relative;border-radius:9px 9px 36% 36%;background-image:url(/menagerie.webp);background-size:400% 400%;box-shadow:0 2px 0 #f8d793,inset 0 0 12px #100f2b88}
.beastArt i,.beastArt span{position:absolute;top:-4px;left:-4px;background:#1f1737;color:#fff5da;border:2px solid #ffdb94;display:grid;place-items:center;width:25%;aspect-ratio:1;border-radius:50%;font:bold clamp(14px,4.5vw,25px) Georgia}
.beastArt span{left:auto;right:-4px;color:var(--jewel)}
.keeper b{display:block;color:#ffedc5;font:bold clamp(12px,3.8vw,19px) Georgia;margin:9px auto 3px}.keeper small{color:var(--jewel);font-weight:bold;font-size:12px}.goldBid{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:8px}.goldBid input{width:100%;accent-color:#ffc952;padding:0}
@keyframes drawn{from{transform:perspective(400px) rotateY(-70deg) translateY(-10px);opacity:0}}
@keyframes glint{0%,62%{transform:translateX(-110%)}90%,100%{transform:translateX(110%)}}
@media(min-width:900px){.tv .handful .shownCard{width:min(16%,142px)}}
@media(prefers-reduced-motion:reduce){.night *,.night *:after{animation:none!important}}
`
document.head.append(nocturne)
