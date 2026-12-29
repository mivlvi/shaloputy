const clubGames=['nominate','familiar','jukebox','likeness','squiggle']
function flavourUI(r){
 const names=state.categories?.[r.mode],chosen=r.flavours[r.mode]||names?.[0]
 const tone=r.adult?'18+':r.friends?'Для друзей':''
 const access=tone&&(names?.includes(tone)||r.mode==='masks'||r.mode==='party')?`<small>«${tone}» · задания добавляются автоматически.</small>`:''
 const picker=names?`<label class="clubSelect">Категория<select id="clubTheme" onchange="adjust('flavours',{...state.room.flavours,[state.room.mode]:this.value})">${names.map(n=>`<option ${n===chosen?'selected':''}>${esc(n)}</option>`).join('')}</select></label>`:''
 const warning=r.mode==='party'?r.playlist.some(id=>r.flavours[id]==='18+'||id==='masks'&&r.maskTopic==='18+'):chosen==='18+'||r.mode==='masks'&&r.maskTopic==='18+'
 return `<div class="clubConfig">${access}${picker}${chosen==='Все категории'&&r.mode==='jukebox'?'<small>В случайном режиме звучат только встроенные мелодии.</small>':''}${warning?'<b>В этой партии есть задания 18+</b>':''}${names&&['phone','gesture','stage'].includes(r.mode)&&chosen!==names[0]?'<small>Выбранная категория заменяет обычный и сложный словари.</small>':''}</div>`
}
function clubSettings(r,pick){
 const draw=['likeness','squiggle'].includes(r.mode)
 const hint=r.mode==='jukebox'?r.flavours.jukebox==='Своя музыка'?r.songInput?'Положите песню в папку «Музыка». Для двух ответов назовите файл «Исполнитель — Название.mp3».':'Положите минимум четыре разных файла MP3, WAV, OGG или M4A в папку «Музыка» рядом с игрой. Варианты ответа берутся из имён файлов.':'24 инструментальные мелодии без интернета. Ведущий включает фрагмент на ПК.':r.mode==='familiar'?'Без таймера. За круг каждый станет героем одного вопроса.':''
 const toggle=r.mode==='jukebox'?`<label class="ageSwitch"><input type="checkbox" id="songInput" ${r.songInput?'checked':''} onchange="adjust('songInput',this.checked)"> Сложный режим · ручной ввод</label><p>${r.songInput?'Можно отвечать по частям, в том числе русскими буквами. До 50 бонусных очков за скорость.':'Четыре варианта · 100 очков за правильный ответ.'} Фрагмент до 14 секунд.</p>`:''
 return `${toggle}<div class="options">${pick('rounds',r.mode==='familiar'?'Кругов':'Раундов',r.mode==='jukebox'?[1,2,3,4,5,6,8,10,15,20,25,30]:[1,2,3,4,5,6,8,10])}${draw?pick('art','Рисунок',[30,45,60,75,90,120,180]):''}${r.mode==='familiar'?'':pick('write',draw?'Голосование':'Ответ',[10,15,20,30,45,60])}</div><small>${hint}</small>`
}
function clubFaces(s,playing){
 const x=s.panel
 if(!playing&&!s.host)return ''
 return '<div class="faceBallot">'+x.picks.map((name,i)=>{
  const guest=s.players.find(p=>p.name===name)
  return `<button class="eventpick" ${s.host?'disabled':''} onclick="send('submit',{vote:${i}})"><i>${faces[guest.face]}</i>${esc(name)}</button>`
 }).join('')+'</div>'
}
function clubShow(s){
 const x=s.panel
 if(x.bars){
  const best=Math.max(1,...x.bars.map(b=>b.total))
  return '<div class="tallyList">'+x.bars.map(({name,total},i)=>{
   const avatar=s.room.mode==='nominate'?faces[s.players.find(p=>p.name===name).face]:''
   return `<div style="--percent:${total*100/best}%;--delay:${Math.min(10,i)*75}ms"><i>${avatar}</i><b>${esc(name)}</b><strong>${total===best?'★ ':''}${total}</strong></div>`
  }).join('')+'</div>'
 }
 if(x.seed!=null&&(s.host||x.action==='reveal'||s.done))return `<img class="firstMark" alt="Исходные линии" src="${firstLines(x.seed).toDataURL()}">`
 if(!x.clip)return ''
 return `<div class="musicStage"><div class="vinyl ${x.action!=='wait'?'spins':''}">♫</div>${s.host?`<button class="yellow" id="spin" onclick="spinRecord()">${x.action==='wait'?'▶ Включить мелодию':'↻ Слушать ещё раз'}</button>`:'<b>Звук на общем экране</b>'}</div>`
}
let trackPlayer
function hushClip(s){
 if(trackPlayer&&trackPlayer.code!==s.panel?.clip){
  trackPlayer.pause()
  trackPlayer.removeAttribute('src')
  trackPlayer.load()
  trackPlayer=null
 }
}
async function spinRecord(){
 const {clip,action,localSong}=state.panel
 trackPlayer?.pause()
 const speaker=trackPlayer=new Audio(roomPath+'/listen/'+clip)
 speaker.code=clip
 if(localSong)speaker.onloadedmetadata=()=>{
  if(Number.isFinite(speaker.duration)&&speaker.duration>40)speaker.currentTime=Math.min(45,speaker.duration*.23)
 }
 try{
  await speaker.play()
  if(trackPlayer!==speaker||state.panel?.clip!==clip)return speaker.pause()
  if(action==='wait')send('listen')
  const cutoff=speaker.currentTime+14
  speaker.ontimeupdate=()=>{if(speaker.currentTime>=cutoff)speaker.pause()}
  if(state.paused){speaker.held=true;speaker.pause()}
 }catch(err){
  if(trackPlayer===speaker)note('Звук недоступен. Повторите или пропустите запись на ПК.')
 }
}
const flourishes=[
 'M230 320 C160 130 490 100 435 268 C385 415 315 230 530 245',
 'M150 300 Q230 100 300 290 T460 290 T620 290',
 'M300 340 C120 180 460 100 390 260 S630 360 550 190',
 'M255 208 C420 80 600 305 390 340 Q210 350 315 235 Q370 180 410 242',
 'M175 260 Q300 460 410 260 T635 260',
 'M235 225 C400 410 480 105 552 270 S345 440 373 182',
 'M195 290 C305 140 350 405 455 270 S620 280 580 330',
 'M375 390 Q480 140 330 155 T350 315 Q560 390 545 195',
 'M225 335 L370 165 L430 325 L560 240',
 'M285 235 L385 155 L505 225 L400 310 Z M400 310 V400',
 'M320 180 V330 H465 V250 H590',
 'M230 325 L305 220 L390 325 L480 165 L550 305',
 'M330 188 L447 188 L510 291 L425 376',
 'M280 180 L375 275 L285 365 M520 185 L425 275 L515 365',
 'M320 185 L392 270 L480 180 M392 270 L392 375',
 'M260 345 L280 205 L390 310 L510 195 L550 330',
 'M325 323 A57 57 0 1 1 324 323 M500 323 A57 57 0 1 1 499 323 M376 230 Q412 193 448 230',
 'M270 218 Q330 145 380 221 M435 220 Q480 160 540 225 M400 255 L379 305 L412 305',
 'M330 315 Q205 220 355 171 Q479 110 485 242 Q490 300 425 310 M357 358 H413',
 'M260 286 A64 64 0 1 0 387 286 H260 M436 190 L535 254 L456 295 Z',
 'M320 300 L320 226 L408 142 L494 226 V300 M408 142 V100',
 'M320 340 L380 262 L334 242 L466 163 L412 232 L463 252 Z',
 'M296 215 Q392 334 494 215 M395 266 L395 373 M348 373 H442',
 'M290 225 Q225 135 360 210 M445 210 Q575 128 510 228 M350 345 Q400 390 450 345'
]
function firstLines(index){
 const layer=document.createElement('canvas')
 layer.width=800;layer.height=560
 const pen=layer.getContext('2d')
 pen.lineWidth=12;pen.strokeStyle='#5632ab';pen.lineCap=pen.lineJoin='round'
 pen.stroke(new Path2D(flourishes[index]))
 return layer
}
function clubPNG(kit){
 if(!kit.seed)return kit.archive.toDataURL()
 if(!kit.paths.length&&!kit.back)return ''
 const copy=kit.archive.cloneNode(),pen=copy.getContext('2d')
 pen.drawImage(kit.archive,0,0)
 pen.drawImage(kit.seed,0,0)
 return copy.toDataURL()
}
document.head.insertAdjacentHTML('beforeend',`<style>
.clubConfig,.clubSelect{display:grid;gap:6px;min-width:0;margin:6px 0}.clubSelect select{max-width:100%;width:100%}.ageSwitch{font-size:14px}.clubConfig>b{color:#a63657}
.faceBallot{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(144px,43%),1fr));gap:10px}
.faceBallot button{display:flex;align-items:center;gap:6px;justify-content:center;overflow-wrap:anywhere;min-width:0}
.faceBallot i,.tallyList i{width:37px;display:inline-flex;flex-shrink:0}.faceBallot i>*,.tallyList i>*{width:100%}
.tallyList{display:grid;gap:8px;margin:12px auto;width:min(760px,100%)}.tallyList>div{background:white;border:2px solid #342b4c;display:flex;align-items:center;position:relative;padding:6px 12px;gap:10px;overflow:hidden;border-radius:14px;min-height:48px;isolation:isolate;overflow-wrap:anywhere}
.tallyList strong{margin-left:auto;white-space:nowrap}.tallyList>div:before{content:'';position:absolute;inset:0 auto 0 0;background:linear-gradient(110deg,#ffbfce,#ffd689);width:var(--percent);z-index:-1;animation:stretchVotes .7s ease-out var(--delay) both;transform-origin:left}
.firstMark{width:min(230px,75%);display:block;margin:auto;background:white;border-radius:15px}
.musicStage{background:radial-gradient(ellipse at 30% 5%,#653d9d,#171836);border-radius:20px;display:flex;align-items:center;justify-content:center;gap:20px;flex-wrap:wrap;padding:16px;color:white}
.vinyl{background:radial-gradient(circle,#ff8271 0 23%,transparent 24%),repeating-radial-gradient(circle,#16142e 0 4px,#333054 5px 6px);display:grid;place-items:center;box-shadow:0 6px 25px #07022980,inset 0 0 0 4px #a598fc;width:120px;height:120px;border-radius:50%;font-size:28px}.spins{animation:rotateDisc 3s linear infinite}
@keyframes rotateDisc{to{transform:rotate(360deg)}}@keyframes stretchVotes{from{transform:scaleX(0)}}
@media(prefers-reduced-motion:reduce){.spins,.tallyList>div:before{animation:none}}
</style>`)
function musicForm(s){
 const slot=(part,label)=>`<label class="stack">${label}<input name="${part}" maxlength="150" autocomplete="off" placeholder="${label}" spellcheck="false"><b data-hit="${part}"></b></label>`
 return `<form id="guessTune" class="sheet stack" onsubmit="event.preventDefault();tryMusic(this)">${s.panel.duet?slot('singer','Исполнитель'):''}${slot('song','Название')}<b id="songGain"></b>${s.done?'':`<small>Можно по частям и русскими буквами. Верные ответы сохранятся.</small><button class="primary">Проверить</button><button type="button" class="ghost" onclick="if(confirm('Завершить ответ? Набранные очки сохранятся.'))tryMusic(this.form,true)">Завершить ответ</button>`}</form>`
}
function tryMusic(form,passSong=false){
 return send('submit',{singer:form.elements.singer?.value,song:form.elements.song.value,passSong})
}
function markMusic(s){
 const form=$('guessTune'),scores=s.musicStatus||{}
 for(const slot of form.querySelectorAll('[data-hit]')){
  const name=slot.dataset.hit,award=scores[name]
  const box=form.elements[name]
  box.hidden=!!award||s.done
  box.disabled=box.hidden
  slot.textContent=award?'✓ Верно · +'+award:s.done?'Пропущено':''
 }
 $('songGain').textContent=s.done?'Итого +'+Object.values(scores).reduce((a,b)=>a+b,0)+(scores.speed?' · из них за скорость +'+scores.speed:''):''
}

