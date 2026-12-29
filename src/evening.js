const starsKey='shaloputy.picks'
let favourites=new Set((localStorage.getItem(starsKey)||'').split(',').filter(id=>Object.hasOwn(types,id)))
shelvesUI['⭐ Избранное']=[...favourites]
const cheers=['😂','👏','🔥','🤯','❤️','🫠']
let latestCheer=0,muted=localStorage.getItem('softRoom')==='yes'
function toggles(r){
 return `<div class="row partyTools"><button class="ghost" id="spin" onclick="spinGames()">🎲 Рулетка игр</button>
 <button class="ghost" id="starGame" onclick="starGame()">${favourites.has(r.mode)?'★ В избранном':'☆ В избранное'}</button>
 <label><input id="untimed" type="checkbox" ${r.untimed?'checked':''} onchange="adjust('untimed',this.checked)"> Без таймера</label>
 <label><input type="checkbox" ${r.reactions?'checked':''} onchange="adjust('reactions',this.checked)"> Реакции</label></div>
 ${r.untimed?'<small>Ждём ответов без ограничения времени. Сигналы, показ карточек и аркады идут в обычном темпе.</small>':''}`
}
function starGame(){
 const id=state.room.mode
 if(favourites.has(id))favourites.delete(id);else favourites.add(id)
 localStorage.setItem(starsKey,[...favourites].join(','))
 shelvesUI['⭐ Избранное']=[...favourites]
 $('starGame').textContent=favourites.has(id)?'★ В избранном':'☆ В избранное'
 filterShelf(lane)
}
function spinGames(){
 const count=state.players.length
 const options=[...document.querySelectorAll('.mode:not([hidden])')].map(b=>b.dataset.game).filter(id=>id!=='party'&&types[id][2]<=count&&(count<=4||!duets.includes(id)))
 if(!options.length)return note(count?'Нет подходящих игр. Смените фильтр.':'Сначала пригласите игроков')
 if(options.length>1&&options.includes(state.room.mode))options.splice(options.indexOf(state.room.mode),1)
 const pick=()=>options[Math.floor(Math.random()*options.length)]
 const result=pick(),box=$('wheel')
 box.showModal()
 let step=0
 function roll(){
  if(!box.open||state.phase!=='lobby'){box.close();return}
  const finish=step>=15
  const [icon,label,,color]=types[finish?result:pick()]
  box.style.background=color
  box.innerHTML=`<small>${finish?'Выпало!':'Выбираем из '+options.length}</small><div style="font-size:64px">${icon}</div><h2>${esc(label)}</h2>`
  if(finish){
   adjust('mode',result)
   setTimeout(()=>{box.close();document.querySelector('.mode.on')?.scrollIntoView({block:'nearest'})},950)
  }else setTimeout(roll,45+step++*8)
 }
 if(matchMedia('(prefers-reduced-motion: reduce)').matches)step=15
 roll()
}
function badTakeOptions(r,pick){
 return `<div class="options"><label>Подборка<select id="region" onchange="adjust('region',this.value)">${[['all','Все 130'],['world','Зарубежные · 100'],['home','Наше кино · 30']].map(([value,label])=>`<option value="${value}" ${r.region===value?'selected':''}>${label}</option>`).join('')}</select></label>
 ${pick('count','Фильмов',[1,3,5,10,15,20,30])}${pick('write','Ответ',[15,20,30,45,60])}
 <label><input type="checkbox" ${r.movieText?'checked':''} onchange="adjust('movieText',this.checked)"> Вписывать ответ</label></div>`
}
function extrasBar(s){
 if(!s.me&&!s.host)return
 $('status').insertAdjacentHTML('beforeend',`<button class="ghost" id="seeRoll" onclick="openRoll()">📸 Альбом</button>
 ${s.room.reactions?`<details id="emojiMenu"><summary aria-label="Реакции">😊</summary><div>${s.me?cheers.map((v,i)=>`<button onclick="express(${i})">${v}</button>`).join(''):''}<label><input type="checkbox" ${muted?'checked':''} onchange="muted=this.checked;localStorage.softRoom=muted?'yes':'no';$('confettiRail').replaceChildren()"> Скрыть у меня</label></div></details>`:''}`)
 if(!online&&s.host&&s.phase==='lobby')root.insertAdjacentHTML('beforeend','<section id="releaseDesk" class="sheet center"></section>')
}
function express(i){
 $('emojiMenu').open=false
 send('react',{code:i})
}
let reelCursor=0
async function openRoll(offset=0){
 const box=$('albumDialog')
 if(!box.open)box.showModal()
 $('rollWall').textContent='Загружаем…'
 const serial=++reelCursor
 try{
  const response=await fetch(roomPath+'/play',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({host,key,offset,action:'gallery'})})
  const {cards,total}=await response.json()
  if(serial!==reelCursor||!box.open)return
  $('rollWall').innerHTML=cards.map((v,i)=>`<article class="sheet"><small>${esc(types[v.mode]?.[1])}</small><h3>${esc(v.who)}</h3>${v.pic?`<img class="art" src="${v.pic}"><a download="Shaloputy-${total-offset-i}.png" href="${v.pic}">↓ Скачать PNG</a>`:''}<p>${esc(v.line)}</p></article>`).join('')||'<p>После первой партии здесь появятся рисунки и результаты.</p>'
  $('rollNav').innerHTML=`<button ${offset?'':'disabled'} onclick="openRoll(${offset-6})">←</button><b>${total?offset+1:0}–${Math.min(offset+6,total)} из ${total}</b><button ${offset+6<total?'':'disabled'} onclick="openRoll(${offset+6})">→</button>`
  box.scrollTop=0
 }catch{$('rollWall').textContent='Не удалось открыть альбом. Попробуйте ещё раз.'}
}
function partyPulse(s){
 if($('seeRoll'))$('seeRoll').textContent='📸 Альбом · '+(s.gallery||0)+(s.albumFull?' · заполнен':'')
 if($('waitingList')){
  const waiting=s.players.filter(p=>p.waiting).map(p=>p.name+(p.offline?' 💤':''))
  $('waitingList').textContent=waiting.length?'Ждём · '+waiting.join(', '):''
 }
 if(!s.room.reactions)$('confettiRail').replaceChildren()
 for(const [serial,code] of s.cheers||[]){
  if(serial<=latestCheer)continue
  latestCheer=serial
  if(muted||!s.room.reactions||$('confettiRail').childElementCount>=3)continue
  const bubble=document.createElement('span')
  bubble.textContent=cheers[code]
  $('confettiRail').append(bubble)
  setTimeout(()=>bubble.remove(),1700)
 }
 const desk=$('releaseDesk'),update=s.update
 if(desk&&update&&desk.dataset.snapshot!==JSON.stringify(update)){
  desk.dataset.snapshot=JSON.stringify(update)
  desk.innerHTML=`<b>Шалопуты ${esc(update.version)}</b> · ${esc(update.message)} <button class="ghost" ${update.busy?'disabled':''} onclick="send('checkVersion')">Проверить</button>
  ${update.available?(update.portable?`<button class="primary" ${update.busy?'disabled':''} onclick="send('update')">Обновить и перезапустить</button><p>Сначала скачайте рисунки. Сервер перезапустится, гости войдут заново. Прогресс и музыка сохранятся.</p>`:'<a href="https://github.com/mivlvi/shaloputy/releases/latest">Скачать</a>'):''}`
 }
}
document.body.insertAdjacentHTML('beforeend',`<dialog id="wheel"></dialog><div id="confettiRail" aria-hidden="true"></div>
<dialog id="albumDialog"><div class="spread"><h2>📸 Альбом вечеринки</h2><button onclick="$('albumDialog').close()">Закрыть</button></div>
<p>Рисунки и итоги доступны всем участникам до закрытия сервера. Сохраните понравившиеся работы.</p>
<div id="rollNav" class="spread"></div><div class="grid" id="rollWall"></div></dialog>`)
const festivalStyle=document.createElement('style')
festivalStyle.textContent=`
#albumDialog,#wheel{color:#241d43;background:#f2ecff;border:3px solid;border-radius:22px;max-height:88dvh;width:min(94vw,940px);overflow:auto;overflow-wrap:anywhere}
#albumDialog::backdrop,#wheel::backdrop{background:#1e1747a8}
#rollWall{margin-top:16px;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr))}
#rollWall img{display:block;width:100%;margin-bottom:10px}
#wheel{width:min(380px,90vw);text-align:center;box-shadow:6px 6px}
#waitingList{font-weight:bold;overflow-wrap:anywhere;font-size:15px}
#waitingList:empty{display:none}
#emojiMenu{position:relative}
#emojiMenu summary{font-size:23px;list-style:none;padding:6px;cursor:pointer}
#emojiMenu>div{position:absolute;right:0;top:100%;background:#fffaf0;border:2px solid;border-radius:20px;z-index:25;padding:10px;width:210px}
#emojiMenu button{font-size:24px;padding:7px;margin:3px}
#confettiRail{position:fixed;right:6px;bottom:15%;pointer-events:none;z-index:50;display:grid;gap:6px;font-size:26px}
#confettiRail span{animation:bubbleUp 1.7s ease-out both}
@keyframes bubbleUp{0%{opacity:0;transform:scale(.5)}20%{opacity:.9}100%{opacity:0;transform:translateY(-65px) rotate(15deg)}}
.stripFrame{position:relative;line-height:0}
.stripFrame:before,.stripFrame:after{content:'';position:absolute;left:40%;width:20%;height:10px;z-index:2;border-inline:4px solid #e14675;pointer-events:none}
.stripFrame:before{top:0}.stripFrame:after{bottom:0}
.strip0:before,.strip2:after{display:none}
.partyTools{margin:12px 0}
.pill.crowned{background:#ffe27b;border-color:#80570d}
@media(prefers-reduced-motion:reduce){#confettiRail span{animation:none}}
`
document.head.append(festivalStyle)
