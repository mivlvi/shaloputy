const maskTopics=["Всё подряд", "Мемы", "Знаменитости", "Кино", "Аниме", "Животные", "Профессии", "Предметы", "Абсурд", "Свои карточки"]
function maskOptions(r,pick){
 return `<div class="options"><label>Категория<select id="costumes" onchange="adjust('maskTopic',this.value)">${(r.adult?[...maskTopics,"18+"]:r.friends?[...maskTopics,"Для друзей"]:maskTopics).map(t=>`<option ${t===r.maskTopic?'selected':''}>${esc(t)}</option>`).join('')}</select></label>
 ${pick('rounds','Партий',[1,2,3,4,5])}<label>Ходов каждому<select id="turnCap" onchange="adjust('maskCap',+this.value)">${[5,10,15].map(n=>`<option ${r.maskCap===n?'selected':''}>${n}</option>`).join('')}</select></label>
 <label><input id="onBrow" type="checkbox" ${r.forehead?'checked':''} onchange="adjust('forehead',this.checked)"> На лбу</label></div><small>${r.forehead?'После готовности у всех будет 5 секунд, чтобы повернуть экраны к друзьям. Карточка появится на 7 секунд.':'Своя карточка скрыта вплоть до разгадки или последнего хода.'}</small>`
}
function maskBoard(s,pane){
 const x=s.panel,act=x.action,open=x.participate&&!s.done
 let face='',controls='',caption=x.note
 if(act==='flash'&&x.flash){
  pane.innerHTML=`<div class="maskFlash">${esc(x.flash)}</div>`
  const screen=pane.querySelector('.maskFlash')
  setTimeout(()=>screen.remove(),Math.max(0,s.left*1000-250))
  return
 }
 const submit=(vote,txt,color='')=>`<button class="${color}" onclick="send('submit',{vote:${vote}})">${txt}</button>`
 if(act==='inscribe'&&open){
  face=`<strong>Для игрока · ${esc(x.forName)}</strong>`
  controls=`<form class="stack" onsubmit="event.preventDefault();send('submit',{line:this.elements.sticker.value})"><input name="sticker" maxlength="42" autocomplete="off" placeholder="Например, говорящий кот" required><button class="maskSun">Отдать карточку</button></form>`
 }
 if(act==='lift'&&open)controls=submit(0,'Готово · поднимаю телефон','maskSun')
 if(act==='brace'||act==='flash'||act==='lift')face='<div class="maskLift">🎭</div>'
 if(x.people){
  face=`<div class="maskLap">${esc(x.actor)} · ход ${x.attempt} из ${x.cap}</div>`
  if(x.hint)face+=`<div class="maskSlip"><small>${esc(x.actor)} · не произносите вслух</small><strong>${esc(x.hint)}</strong></div>`
  if(act==='interview'){
   caption=open?'Поле можно оставить пустым и сказать вслух.':'Ждём вопрос или версию игрока.'
   if(open)controls=`<form class="stack" onsubmit="event.preventDefault();send('submit',{vote:0,line:this.elements.say.value})">
   <input name="say" placeholder="Я живой? Или ваша версия…" autocomplete="off" maxlength="110">
   <button class="maskSky">Задать вопрос</button>
   <button type="button" class="maskSun" onclick="send('submit',{vote:1,line:this.form.elements.say.value})">Я знаю!</button>
   <button type="button" onclick="send('submit',{vote:2,passTurn:true})">Пропустить ход</button></form>`
  }else{
   face+=`<h2 class="maskPrompt taskFocus">${esc(x.note)}</h2>`
   caption=x.claim?'Игрок угадал свою карточку?':'Как ответить на вопрос?'
   if(open)controls=`<div class="maskVotes">${submit(0,'Да','maskSky')}${submit(1,'Нет','maskPink')}${submit(2,'Не знаю','maskSun')}</div>`
  }
  if(x.history.length)controls+=`<div class="maskHistory">${x.history.map(([q,a])=>`<div>${esc(q)} · <b>${esc(a)}</b></div>`).join('')}</div>`
  if(x.neighbours)controls+=`<b>Карточки друзей</b><div class="maskFriends">${x.neighbours.map(p=>`<div class="maskSlip"><small>${esc(p.name)}</small><b>${esc(p.word)}</b></div>`).join('')}</div>`
  else controls+=`<div class="row">${x.people.map(p=>`<b class="chip">${p.won?'✓ ':''}${esc(p.name)} · ${p.turns}</b>`).join('')}</div>`
 }
 if(act==='ruling'){
  face=`<b>${esc(x.actor)} ${x.bonus?'· +'+x.bonus:''}</b>`
  if(x.answer)face+=`<div class="maskSlip"><small>Карточка</small><strong>${esc(x.answer)}</strong></div>`
  if(x.tally.length)controls=`<div>Да · ${x.tally[0]}　Нет · ${x.tally[1]}　Не знаю · ${x.tally[2]}</div>`
 }
 if(x.rows)face=x.rows.map(p=>`<div class="maskSlip"><small>${esc(p.name)} · ${p.won?'ходов '+p.turns:'не угадано'} · +${x.gains.find(g=>g.name===p.name).amount}</small><strong>${esc(p.word)}</strong></div>`).join('')
 pane.innerHTML=`<article class="sheet stack masquerade"><small>🎭 Кто я?　✦　${esc(s.room.maskTopic)}</small><h2 class="${act==='jury'?'taskLabel':''}">${esc(x.title)}</h2>${face}<div>${esc(caption)}</div>${s.done?'<b>✓ Принято · ждём остальных</b>':''}${controls}${x.timed?'':onward(x.rows?'Дальше':act==='interview'?'Пропустить ход':act==='jury'?'Завершить голосование':act==='inscribe'?'Дополнить случайными':act==='lift'?'Начать отсчёт':'Дальше')}</article>`
}
document.head.insertAdjacentHTML('beforeend',`<style>
.masquerade{background:radial-gradient(circle at 5% 0%,#613995,transparent 58%),linear-gradient(140deg,#362054,#171836);color:#fff7eb;text-align:center;max-width:820px;margin:auto;overflow-wrap:anywhere;gap:14px}
.masquerade>small{color:#f1dbff}.masquerade h2{margin:0;color:#ffdf88}.masquerade input{min-width:0;width:100%;color:#302043;background:white}.masquerade button,.masquerade .chip{color:#2c1c47}.masquerade button.primary{color:white}
.maskSun{background:#ffcf66}.maskSky{background:#87f3ce}.maskPink{background:#ff9eba}
.maskVotes,.maskFriends{display:grid;gap:9px;grid-template-columns:repeat(2,minmax(0,1fr))}.maskVotes button:last-child{grid-column:span 2}
.maskSlip{position:relative;display:grid;gap:5px;color:#312448;background:repeating-linear-gradient(#fff4bf 0 25px,#ebdfb0 25px 26px);padding:16px 9px;border-radius:4px 4px 23px 4px;box-shadow:0 5px #160e3799;animation:pinSlip .32s ease-out}
.maskSlip:before{content:'';position:absolute;top:-5px;left:40%;width:20%;height:12px;background:#ffb194cc;transform:rotate(-4deg)}
.maskSlip strong{font-size:clamp(23px,6vw,42px)}.maskFriends{row-gap:16px}.maskFriends .maskSlip:nth-child(even){background:#b3f4dc}
.maskHistory{background:#0b0c2e88;padding:9px;border-radius:12px;font-size:16px}.maskLift{font-size:70px;animation:pinSlip .7s ease infinite alternate}
.maskFlash{position:fixed;inset:0;display:grid;place-items:center;z-index:5000;background:#ffe57e;color:#32174d;font:bold clamp(28px,10vmin,110px)/1.08 system-ui;padding:5vmin;text-align:center;overflow-wrap:anywhere}
@keyframes pinSlip{from{transform:translateY(-7px) rotate(-3deg);opacity:.5}}
@media(prefers-reduced-motion:reduce){.maskSlip,.maskLift{animation:none}}
</style>`)
