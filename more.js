const games={"nominate": ["👉", "Голосуй за своих", 2, "#ffb6cf", "Кто проспит собственную свадьбу? Тайно выберите, кому подходит ситуация. Можно выбрать себя. Каждый голос приносит выбранному игроку 10 очков."], "familiar": ["💞", "Знаешь меня?", 2, "#c7beff", "Каждый по очереди отвечает на один вопрос. Остальные одновременно предсказывают ответ. За совпадение +100, герою +10 за каждого угадавшего."], "jukebox": ["🎧", "Узнай трек на слух", 1, "#90e4fe", "Послушайте отрывок на ПК и выберите ответ на телефоне. В сложном режиме впишите ответ без подсказок."], "likeness": ["🖼️", "Портрет соседа", 3, "#ffdb85", "Каждый рисует тайно назначенного участника без подписей. Все, кроме художника, угадывают, кто на портрете. Угадавшему +50, художнику +25 за каждое попадание."], "squiggle": ["🖌️", "Дорисуй", 2, "#96edc5", "У всех одинаковое начало. Превратите его во что угодно, затем выберите лучшую работу. За голос +50. Вдвоём можно голосовать за себя."],"masks":["🎭", "Кто я?", 2, "#ffd77e", "На телефоне видны чужие карточки. Задайте вопрос вслух или напишите его. Для разгадки выберите «Я знаю!». Друзья голосуют, затем ход переходит по кругу. За разгадку с первого хода 100 очков, за каждый лишний ход на 5 меньше."],"coil": ["🐍", "Змейка Royale", 2, "#90efbb", "Каждый сам за себя. Ешьте искры и откусывайте хвосты. Врезались в себя — выбыли. При встрече голов побеждает длиннейшая змейка, при равенстве выбывают обе. Края арены соединены."], "gesture": ["🐊", "Пантомима на спор", 2, "#cef479", "Покажите загаданное слово жестами, без звуков и букв. Остальные отвечают вслух или с телефона. Показывающий отмечает, кто угадал."], "relics": ["💰", "Аукцион чудес", 2, "#ffe091", "У каждого 20 монет на 8 лотов. Ставки тайные. Платит победитель. При равной высшей ставке лот уходит следующей уникальной ставке. Собирайте одну стихию ради бонуса."], "omens": ["🃏", "Стихийный замес", 2, "#d7baff", "Сыграйте карту хранителя и передайте остальные соседу. За совпадение со стихией поля получите +3, за уникальную стихию +2. Сильнейшие получают ещё 20 очков. Всего пять боёв."], "highnoon": ["🤠", "Дикий Запад", 2, "#ffc177", "Первым нажмите на спуск после зелёного сигнала. При фальстарте вы пропускаете эту перестрелку. До трёх побед."], "portraits": ["🕵️", "Вычисли по портрету", 2, "#d7c3ff", "Задавайте вопросы о внешности, чтобы угадать тайного персонажа соседа. Ошибётесь с портретом и проиграете."], "citadel": ["🏰", "Осада замков", 2, "#ffdb85", "Укрепляйте стены, улучшайте шахту и отправляйте войска. Одновременные приказы, ограниченная казна и 12 дней до конца осады."], "twins": ["🦋", "Парочки", 2, "#ffb6e7", "Запомните рисунки и найдите пары. За совпадение получаете 25 очков и ещё один ход. При промахе очередь переходит дальше."], "loot": ["💎", "Раздел добычи", 2, "#ffda69", "Пять вылазок за сокровищами. Тайно выберите сундук. Добыча делится поровну между всеми, кто выбрал этот же сундук, с округлением вниз."], "rise": ["🎈", "Выше или ниже", 2, "#a4edd9", "Следующее число больше или меньше? Семь прогнозов на числа от 1 до 99 без повторов. За верный прогноз +20, за каждый следующий подряд ещё на 10 больше."], "fleet": ["⚓", "Морской бой", 2, "#90dcff", "Спрячьте десять кораблей на поле 10×10. После попадания стреляйте ещё раз. Побеждает последний уцелевший флот."], "gravity": ["🔴", "Четыре в ряд", 2, "#ffb4a2", "По очереди бросайте фишки в столбцы. Соберите четыре своего цвета по горизонтали, вертикали или диагонали."], "cipher": ["🔐", "Быки и коровы", 2, "#c4f39c", "Загадайте код из четырёх разных цифр. Угадайте код следующего игрока по кругу. Бык означает точное попадание, корова — цифру на другом месте."], "quip": ["🎙️", "Острый язык", 3, "#ffbcca", "На одно задание отвечают соперники. Остальные тайно выбирают самую смешную реплику."], "fakeart": ["🖼️", "Подпись с подвохом", 3, "#ffdc84", "Нарисуйте странное задание. Подсовывайте ложные подписи к чужим работам и ищите оригинал."], "tee": ["👕", "Принт на спор", 3, "#abebdc", "Нарисуйте принт и придумайте слоган. После обмена работами соберите из них футболку и поборитесь за голоса друзей."], "last": ["💀", "Последний шанс", 2, "#d7c6ff", "Ошибка в викторине отправляет на испытание. Спасайтесь в мини-играх, пока у вас есть жизни."], "mime": ["🫣", "Делай вид", 3, "#ffcec0", "Один игрок не знает задания. На сигнал покажите ответ жестом и вычислите притворщика."], "crew": ["🛸", "Сбой на борту", 4, "#b4d7ff", "Среди экипажа затесались пришельцы. Пройдите проверку словом и рисунком. Вычислите чужаков."], "percent": ["📈", "Сколько нас?", 2, "#abefd3", "Ответьте анонимно, а затем предскажите, сколько процентов компании скажут «Да»."], "quote": ["📰", "Вырвано из чата", 3, "#f9d991", "Ответьте на невинный вопрос. Другой игрок превратит ваш ответ в абсурдную новость."], "pitch": ["💡", "Бюро нелепостей", 3, "#ffd484", "Придумайте проблему, получите чужую, нарисуйте изобретение и привлеките инвесторов."], "tribe": ["⚖️", "Большинство", 4, "#aee2fa", "Две команды предсказывают самый популярный вариант по результатам тайного опроса компании."], "dream": ["🌙", "Сны наяву", 3, "#c7baff", "Каждый по очереди загадывает карту одной фразой. Остальные подмешивают свои карты и ищут оригинал. +80 за разгадку, +30 за каждый голос за вашу приманку. Рассказчику +100, если его поняли некоторые, но не все."], "beast": ["🦖", "Арена чудиков", 3, "#d2ed86", "Создайте героя для нелепого состязания. На каждый бой 15 секунд. Голос можно менять до гонга. +10 за голос, +50 за победу и ещё +100 чемпиону."], "spy": ["🕵️", "Чужой билет", 3, "#c7c1fc", "Все знают место, кроме шпиона. Задавайте друг другу вопросы. Шпион может спастись, угадав место."], "near": ["🤫", "Подмена", 3, "#a5e6e5", "У одного участника похожее, но другое слово. По ассоциациям попробуйте найти его."], "meme": ["🤣", "Мемная", 3, "#ffadbf", "Придумайте подпись к общей картинке. Голосуйте за лучший мем без имён авторов."], "relay": ["🛰️", "На одной волне", 2, "#9bdefb", "Разные инструкции на разных телефонах. Говорите вслух и соберите общий код до конца отсчёта."]};
const extras=['twins','loot','rise']
const arcadeList=["highnoon", "portraits", "citadel"]
const classicPair=["fleet","gravity","cipher"]
const duets=[...classicPair,...arcadeList]
Object.assign(games,{"witness": ["🕵️", "Фоторобот", 3, "#9bdefb", "Свидетель описывает подозреваемого. Остальные рисуют его по описанию. Свидетель выбирает самый похожий портрет."], "scramble": ["🧩", "Испорченный художник", 3, "#ffc794", "Три художника рисуют голову, туловище и ноги, не видя друг друга. Соберите чудиков и выберите любимого."], "hearing": ["⚖️", "Суд художников", 3, "#cfc1ff", "Нарисуйте улику по нелепому делу, защитите работу одной фразой и голосуйте за лучшую защиту."], "badtake": ["🌍", "Плохой перевод", 1, "#a8efce", "Узнайте фильм по абсурдному обратному переводу. Правильный ответ приносит 100 очков."]})
Object.assign(types,games,{party:['🏆','Вечеринка',1,'#ffde5d','Наберите от 2 до 12 игр по порядку. За первое место 100 баллов, за следующие меньше. За нулевой счёт баллов нет. Финал ×2.']})
const shelvesUI={'Все':Object.keys(types),'На 2–4':duets,'Аркады':['coil',...arcadeList],'Карты':['relics','omens'],'За столом':[...classicPair,...extras],'Рисуем':['witness','hearing','scramble','likeness','squiggle','phone','comic','stage','bot','fakeart','tee','beast','pitch'],'Смеёмся':['nominate','quip','meme','quote','bluff'],'Дедукция':['masks','spy','near','mime','crew'],'Интеллект':['badtake','quiz','smart','last'],'Вместе':['nominate','familiar','jukebox','masks','gesture',...extras,'dream','percent','tribe','relay','party']}
let lane='Все',headCount='any'
function filterShelf(label){
 if(label!==lane)document.querySelector('.modes').scrollTop=0
 lane=label
 const count=headCount==='now'?state.players.length:+headCount
 const fits=id=>headCount==='any'||(count>=types[id][2]&&(!duets.includes(id)||count<=4))
 document.querySelectorAll('.mode').forEach(b=>{
  const id=b.dataset.game
  b.hidden=!shelvesUI[lane].includes(id)||!fits(id)
 })
 const shown=document.querySelector('.mode.on:not([hidden])')
 if($('modeSetup')){
  $('modeSetup').hidden=!shown
  $('pickHint').hidden=!!shown
 }
 const total=document.querySelectorAll('.mode:not([hidden])').length
 if($('filtered'))$('filtered').textContent=total?'В каталоге · '+total:'Нет игр. Смените жанр или число игроков.'
 if($('nowCount'))$('nowCount').textContent='Сейчас в лобби · '+state.players.length

 document.querySelectorAll('[data-lane]').forEach(b=>b.classList.toggle('active',b.dataset.lane===lane))
}
function filters(){
 return `<div class="spread headFilter"><label>Игроков <select id="headCount" onchange="headCount=this.value;document.querySelector('.modes').scrollTop=0;filterShelf(lane)"><option value="any">Любое число</option><option id="nowCount" value="now" ${headCount==='now'?'selected':''}>Сейчас в лобби</option>${Array.from({length:16},(_,i)=>`<option value="${i+1}" ${+headCount===i+1?'selected':''}>${i+1}</option>`).join('')}</select></label><small id="filtered"></small></div>`+'<div class="row">'+Object.keys(shelvesUI).map(t=>`<button data-lane="${t}" class="ghost" onclick="filterShelf(this.dataset.lane)">${t}</button>`).join('')+'</div>'
}
function configureExtras(r,pick){
 if(r.mode==='badtake')return badTakeOptions(r,pick)
 if(clubGames.includes(r.mode))return clubSettings(r,pick)
 if(r.mode==='masks')return maskOptions(r,pick)
 if(['coil','gesture','relics','omens'].includes(r.mode))return `<div class="options">${pick('rounds',r.mode==='gesture'?'Кругов':'Партий',[1,2,3,4,5])}${r.mode==='gesture'?pick('art','На показ',[30,45,60,75,90,120])+`<label><input type="checkbox" ${r.hard?'checked':''} onchange="adjust('hard',this.checked)">Сложные фразы</label>`:''}</div>`
 if(extras.includes(r.mode))return pick('rounds','Партий',[1,2,3,4,5])
 if(arcadeList.includes(r.mode))return pick("rounds","Партий",[1,2,3,4,5])+`<p>Победа +100 · ничья по 50</p>`
 if(duets.includes(r.mode))return `<div class="options">${pick('rounds','Партий',[1,2,3,4,5,6,8,10])}</div><small>Без таймера · победа +100 · ничья по 50</small>`
 if(r.mode==='party'){
  return `<p>Нажимайте игры в нужном порядке. Чтобы убрать игру, нажмите ещё раз.</p><div class="row">${Object.entries(types).filter(([id])=>id!=='party').map(([id,[icon,title,min]])=>`<button class="ghost ${r.playlist.includes(id)?'active':''}" onclick="toggleLeg('${id}')">${icon} ${title} · ${duets.includes(id)?'2–4':min+'+'}</button>`).join('')}</div>
  <div class="sheet musiccard">${r.playlist.map((id,i)=>`<div class="spread"><b>${i+1}. ${types[id][1]} ${i===r.playlist.length-1?' ×2':''}</b><button class="ghost" onclick="toggleLeg('${id}')">×</button></div>`).join('')||'Пока пусто'}</div>
  <div class="row">${pick('art','Рисунок',[20,30,45,60,75,90,120,180])}${pick('write','Ответ',[10,15,20,30,45,60])}</div><small>За этап играем один круг. В квизах по три вопроса. В «Умниках» три тура и финал.</small>`
 }
 let ink=['witness','hearing','scramble','crew','fakeart','tee','pitch','beast'].includes(r.mode)
 return `<div class="options">${pick('rounds',r.mode==='dream'?'Кругов':'Раундов',[1,2,3,4,5,6,8,10])}${ink?pick('art','Рисунок',[20,30,45,60,75,90,120,180]):''}${pick('write','Ответ',[10,15,20,30,45,60])}</div>${ink?'<small>Кисть, палитра и отмена доступны всем художникам.</small>':''}`
}
function toggleLeg(id){
 let q=state.room.playlist
 if(!q.includes(id)&&q.length>=12)return note('Не больше 12 игр')
 adjust('playlist',q.includes(id)?q.filter(k=>k!==id):[...q,id])
}
function library(){
 let labels=state.editable.map(id=>`<option value="${id}" ${state.room.mode===id?'selected':''}>${types[id]?.[1]||'Сбой на борту · рисунок'}</option>`).join('')
 return `<details class="sheet"><summary>🗂 Мои задания</summary>
 <p>Одна строка — одно задание. Своя подборка заменяет встроенную до очистки поля.</p>
 <select id="booklet" onchange="readPack()">${labels}</select><small id="sample"></small>
 <textarea id="pack" rows="6" placeholder="Напишите или вставьте задания"></textarea>
 <button class="ghost" onclick="savePack()">Сохранить на ПК</button></details>
 <details class="sheet"><summary>📆 История игр</summary>${state.history.map(h=>`<div class="fame"><small>${esc(h.played)}</small><p>${types[h.mode]?.[1]||esc(h.mode)} · ${h.high}</p><b>${esc(h.names)||'Без победителя'}</b></div>`).join('')||'Здесь появятся итоги партий'}</details>`
}
function readPack(){
 let id=$('booklet').value
 $('pack').value=(state.packs[id]||[]).join('\n')
 $('sample').textContent=({quiz:'Вопрос | Верный ответ | Ошибка 1 | Ошибка 2 | Ошибка 3. Сохраните для запуска квиза.',near:'Пара через запятую. Например, лимон,лайм',tribe:'Вопрос и четыре ответа через запятую',crew:'Два похожих вопроса через запятую',crewArt:'Две темы рисунка через запятую',mime:'Задание, которое можно показать жестом',percent:'Вопрос с ответом «да» или «нет»',pitch:'Запасные проблемы на случай пропуска',spy:'Названия локаций'})[id]||'До 500 строк по 180 символов'
}
async function savePack(){
 let tag=$('booklet').value,text=$('pack').value
 await send('pack',{tag,text})
 if(JSON.stringify(state.packs[tag])===JSON.stringify([...new Set(text.split('\n').map(l=>l.trim().replace(/\s+/g,' ')).filter(Boolean))]))note(state.saved?'Подборка сохранена':'Подборка доступна до закрытия')
}
function tournament(s){
 if(!s.playlist)return ''
 return `<details class="sheet" ${s.phase==='interval'?'open':''}><summary>🏆 Зачёт турнира</summary>${s.track.map(t=>`<h3>${types[t.game][1]}</h3>${t.ranking.map(r=>`<div class="spread"><b>${esc(r.name)}</b><span>${r.score} → +${r.award}</span></div>`).join('')}`).join('')}</details>`
}
function breakTime(s){
 let upcoming=s.playlist[s.track.length]
 root.innerHTML=`<section class="narrow stack"><div class="sheet hero"><b>Вечеринка · ${s.track.length} / ${s.playlist.length}</b><h2>Дальше · ${types[upcoming][0]} ${types[upcoming][1]}</h2><p>${types[upcoming][4]}</p>${onward('Начать этап')}</div><div class="sheet"><h2>Общий зачёт</h2>${[...s.players].sort((a,b)=>b.points-a.points).map(p=>`<div class="spread"><b>${esc(p.name)}</b><b>${p.points}</b></div>`).join('')}</div>${tournament(s)}</section>`
}
function poster([index,topic],caption=''){
 return `<div class="poster"><b>${esc(topic)}</b><div class="reaction" style="background-position:${50*(index%3)}% ${50*Math.floor(index/3)}%"></div><b>${esc(caption)}</b></div>`
}
function tile(t,ordinal){
 let palette=['#ffe081','#cabbff','#9beacf','#ffa5a1','#b0dcff','#faf9ff']
 let idea=t.poster?poster(t.poster,t.text):t.tee!=null?`<div class="jersey" style="background:${palette[t.tee]}"><img src="${t.pic}"><b>${esc(t.text)}</b></div>`:`${t.pic?'<img class="art" src="'+t.pic+'">':''}<h3>${esc(t.text)}</h3>`
 return `<div class="sheet leaf work"><div class="spread"><b>${esc(t.author)||'№ '+(ordinal+1)}</b>${t.stars!=null?'<b>★ '+t.stars+'</b>':''}</div>${idea}${t.sub?'<b>'+esc(t.sub)+'</b>':''}${t.foot?'<p>'+esc(t.foot)+'</p>':''}</div>`
}
function stageCopy(card){
 const personal=Boolean(card.secret)
 const lead=personal?'p':'h2'
 const context=card.context?`<p class="taskLabel">${esc(card.context)}</p>`:''
 const instruction=card.note?`<p>${esc(card.note)}</p>`:''
 const assignment=personal?`<div class="secret"><small>Только для вас</small><h2 class="taskFocus">${esc(card.secret)}</h2>${esc(card.hint)}</div>`:''
 return `${context}<${lead} class="${personal?'taskLabel':'taskFocus'}">${esc(card.title)}</${lead}>${assignment}${instruction}`
}
function playEvent(s,pane){
 if(s.room.mode==='masks')return maskBoard(s,pane)
 if(['coil','gesture','relics','omens'].includes(s.room.mode))return midnightView(s,pane)
 if(arcadeList.includes(s.room.mode))return arcadeView(s,pane)
 if(extras.includes(s.room.mode)||duets.includes(s.room.mode))return pairTable(s,pane)
 if(s.panel.fighters)return ringView(s,pane)
 let x=s.panel,playing=x.participate&&!s.done&&x.action!=='wait'
 let deck=x.tiles?.length?`<div class="grid">${x.tiles.map(tile).join('')}</div>`:''
 let pieces=`<div class="sheet leaf stageheading" style="--wash:${types[s.room.mode][3]}"><div class="spread"><span class="caption">${x.action==='reveal'?'На общем экране':x.needed?'Ход игроков':'Результат'}</span>${s.host&&!x.awaitAll?onward(x.action==='reveal'?'Дальше':'Завершить этап'):''}</div>${stageCopy(x)}
 ${x.places?'<div class="row">'+x.places.map(t=>'<span class="chip">'+esc(t)+'</span>').join('')+'</div>':''}
 ${x.poster?poster(x.poster):''}${x.image?'<img class="art" src="'+x.image+'">':''}
 ${s.done?'<b>Принято ✓</b>':!s.host&&!x.participate&&x.action!=='reveal'?'<b>Сейчас ход других игроков.</b>':''}</div>`
 let controls=''
 if(playing){
  if(x.action==='ok')controls='<button class="primary" onclick="send(\'submit\',{finish:true})">Готово ✓</button>'
  if(x.action==='say'){
   controls=field('Ваш ответ','Готово')
   if(x.suggestions)controls='<div class="grid">'+x.suggestions.map((v,i)=>`<button onclick="document.getElementById('line').value=state.panel.suggestions[${i}];stale=true">${esc(v)}</button>`).join('')+'</div>'+field('Выберите или напишите свой вариант','Передать художникам')
  }
  if(x.action==='sketch')controls=(x.caption?`<input id="line" maxlength="70" value="${esc(s.draft?.line)}" placeholder="${esc(x.caption)}" oninput="stale=true">`:'')+toolsHTML()
  if(x.action==='pin')controls=`<form class="stack" onsubmit="event.preventDefault();submitTask(true)"><input id="line" inputmode="numeric" pattern="[0-9]{${x.length}}" maxlength="${x.length}" autocomplete="off" placeholder="Цифр в коде · ${x.length}" required><button class="primary">Проверить</button></form>`
  if(x.action==='scale')controls=`<div class="sheet center"><h1 id="estimate">50%</h1><input type="range" min="0" max="100" step="1" value="50" id="scale" oninput="$('estimate').textContent=this.value+'%'"><button class="primary wide" onclick="send('submit',{vote:+$('scale').value})">Ответить</button></div>`
 }
 if(x.cards)deck=dreamGallery(s)
 if(!x.cards&&x.action==='choose'&&x.picks&&!s.done&&(playing||s.host&&!x.tiles?.length)){
  controls=`<div class="grid">${x.picks.map((v,i)=>`<button class="answer eventpick" ${s.host||x.blocked?.includes(i)?'disabled':''} onclick="send('submit',{vote:${i}})">${esc(v)}${x.blocked?.includes(i)?' · ваш вариант':''}</button>`).join('')}</div>`
  if(playing&&x.tiles?.length===x.picks.length&&x.picks[0].startsWith('№ ')){
   deck='<div class="grid">'+x.tiles.map((t,i)=>`<div class="stack">${tile(t,i)}<button class="primary eventpick" ${x.blocked?.includes(i)?'disabled':''} onclick="send('submit',{vote:${i}})">${x.blocked?.includes(i)?'Ваша работа':'Выбрать № '+(i+1)}</button></div>`).join('')+'</div>'
   controls=''
  }
 }
 if(clubGames.includes(s.room.mode)){
  pieces+=clubShow(s)
  if(x.action==='nameSong'&&!s.host)controls=musicForm(s)
  if(x.faces&&x.picks)controls=clubFaces(s,playing)
 }
 if(x.gains)pieces+='<div class="row">'+x.gains.map(a=>`<div class="pill">${esc(a.name)} +${a.amount}</div>`).join('')+'</div>'
 pane.innerHTML='<div class="stack studio wide">'+pieces+deck+controls+'</div>'
 if($('pad')){
  if(x.strip!=null)$('pad').outerHTML=`<div class="stripFrame strip${x.strip}">${$('pad').outerHTML}</div>`
  chosen='';setupPad()
 }
}
let audioBus,bar=0,cueId=''
function keysound(hz,when=0,volume=.05,duration=.18){
 if(!audioBus||!localStorage.partySound)return
 let now=audioBus.currentTime+when,tone=audioBus.createOscillator(),gain=audioBus.createGain()
 tone.type='sine';tone.frequency.value=hz;gain.gain.setValueAtTime(.0001,now);gain.gain.exponentialRampToValueAtTime(volume,now+.015);gain.gain.exponentialRampToValueAtTime(.0001,now+duration)
 tone.connect(gain);gain.connect(audioBus.destination);tone.start(now);tone.stop(now+duration+.01)
}
function audioOn(){
 if(window.AudioContext){audioBus??=new AudioContext();audioBus.resume()}
}
function soundtrack(){
 if(state.panel?.clip||!state.host||(typeof boothPlayer!=='undefined'&&(boothPlayer||boothSpeech))||!localStorage.partyMusic||!audioBus)return
 let notes=[261,330,392,494,440,392,330,294,220,262,330,440,392,330,294,247]
 keysound(notes[bar%notes.length],0,.019,.32)
 if(bar%4===0)keysound(notes[bar%notes.length]/2,0,.026,.64)
 bar++
}
setInterval(soundtrack,370)
function hostAudio(){
 return `<button class="ghost" onclick="settingsSound('partySound')">${localStorage.partySound?'🔔':'🔕'} Звук</button><button class="ghost" onclick="settingsSound('partyMusic')">♫ Музыка ${localStorage.partyMusic?'✓':''}</button>${typeof presenterOptions==='function'?presenterOptions():''}`
}
function settingsSound(k){
 audioOn()
 if(localStorage[k])localStorage.removeItem(k)
 else{localStorage[k]='1';if(k==='partyMusic')localStorage.partySound='1'}
 if(k==='partySound'&&!localStorage.partySound)localStorage.removeItem('partyMusic')
 keysound(523);$('soundbar').innerHTML=hostAudio()
}
function soundCue(s){
 if(!s.host||cueId===s.stamp)return
 cueId=s.stamp
 narrateGuide(s)
 if(s.phase==='brief')return
 if(typeof studioCue==='function'&&typeof punchlines!=='undefined')studioCue(s)
 if(s.phase==='lobby'||s.panel?.clip)return
 const finish=s.phase==='end'
 ;(finish?[392,494,587,784,988]:[494,659]).forEach((f,i)=>keysound(f,.115*i))
}
document.addEventListener('pointerdown',()=>{if(state.host)audioOn()})


function dreamFace(card){
 return `<span class="vision" style="background-image:url(/dreams/${card>>4});background-position:${(card%4)*100/3}% ${((card>>2)%4)*100/3}%"></span>`
}
function dreamGallery(s){
 const x=s.panel
 return `<div class="dreamGrid ${x.cards.length===1?'solo':''}">${x.cards.map((card,i)=>{
  const mine=x.blocked?.includes(i),right=x.original===i
  return `<article class="dreamTile ${right?'golden':''}"><button class="magnify" aria-label="Увеличить карту ${i+1}" onclick="zoomDream(${card})">${dreamFace(card)}<b>⤢</b></button>
  ${x.authors?`<strong>${right?'🌙 ':''}${esc(x.authors[i])}</strong><small>${x.support[i].length?'Выбрали · '+x.support[i].map(esc).join(', '):'Нет голосов'}</small>`:
  x.action==='choose'&&x.participate&&!s.done?`<button class="eventpick" ${mine?'disabled':''} onclick="send('submit',{vote:${i}})">${mine?'Ваша карта':'Выбрать № '+(i+1)}</button>`:x.cards.length>1?'№ '+(i+1):''}
  </article>`
 }).join('')}</div>`
}
function zoomDream(card){
 const light=document.createElement('dialog')
 light.className='dreamZoom'
 light.innerHTML=dreamFace(card)+'<button>Закрыть</button>'
 light.onclick=()=>light.close()
 light.onclose=()=>light.remove()
 $('task').append(light)
 light.showModal()
}
function ringView(s,pane){
 const x=s.panel,live=x.action==='duel'
 pane.innerHTML=`<section class="ring studio wide stack center">${live?stageCopy({context:x.title,title:x.note}):stageCopy(x)}
 <div class="fight">${x.fighters.map((r,i)=>`<div class="corner ${x.winner===i?'victor':''}">
 <h2>${x.winner===i?'👑 ':''}${esc(r.text)}</h2>
 <img src="${r.pic}" class="art">
 <strong id="cheer${i}">${x.heat?.[i]??0}</strong>
 ${live&&!s.host?`<button id="support${i}" onclick="send('submit',{vote:${i}})">Голосовать</button>`:''}</div>`).join('')}<em>VS</em></div>
 <div class="tug"><div id="redZone"></div></div>
 ${live?'Голосуйте на телефонах. До гонга можно передумать.':s.host?onward('Дальше'):''}</section>`
 syncDuel(s)
}
function syncDuel(s){
 const heat=s.duel||s.panel.heat
 if(!$('redZone'))return
 $('redZone').style.width=(heat[0]+heat[1]?100*heat[0]/(heat[0]+heat[1]):50)+'%'
 heat.forEach((v,i)=>{
  const tally=$('cheer'+i),btn=$('support'+i)
  if(v>+tally.textContent){
   keysound(i?330:220)
   const blow=i?'-9%':'9%'
   tally.previousElementSibling.animate([{transform:'none'},{transform:'translateX('+blow+') scale(1.05)'},{transform:'none'}],340)
  }
  tally.textContent=v
  if(btn){btn.classList.toggle('yellow',s.side===i);btn.textContent=s.side===i?'✓ Ваш голос':'Голосовать'}
 })
}