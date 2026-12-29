const usedLines=new Map()
let boothPlayer=null,boothSpeech=null,lastKind='',lastTurn=0,lastAir=-Infinity,previousCue=''
function micKey(field){return state.host?field:'guest.'+field}
function micLevel(){return Math.max(0,Math.min(1,Number(localStorage[micKey('micGain')]??.85)))}
function micRoute(){
 if(state.host)return localStorage.hostVoice==='off'?'off':'common'
 return localStorage['guest.route']||'common'
}
function micMode(){
 if(micRoute()!==(state.host?'common':'here'))return 'off'
 return localStorage[micKey('hostVoice')]||'studio'
}
function micTalk(){return localStorage[micKey('hostTalk')]||'normal'}
function micStatus(){
 if(micRoute()==='off')return 'выкл.'
 if(micRoute()==='here')return 'у меня'
 return !state.host&&state.commonVoice===false?'на ПК выкл.':'общий'
}
function presenterOptions(){
 const menu=(key,caption,selected,options)=>`<label>${caption}<select id="${key}" onchange="setMic(this.id,this.value)">${options.map(([value,name])=>`<option value="${value}" ${value===selected?'selected':''}>${name}</option>`).join('')}</select></label>`
 const routes=state.host?[['common','Общий · с этого ПК'],['off','Выключить на ПК']]:[['common','Общий · с ПК ведущего'],['here','На этом устройстве'],['off','Выключить у меня']]
 const active=micMode()!=='off'
 return `<details id="onAir"><summary>🎙 Ведущий · <span id="micStatus">${micStatus()}</span></summary><div class="boothCard stack">
 ${menu('route','Где слушать',micRoute(),routes)}
 <small>${state.host?'Каждый игрок может включить голос у себя, даже если на ПК он выключен.':micRoute()==='here'?'Личная озвучка. Чтобы избежать эха, используйте наушники.':micRoute()==='common'?'Голос звучит только с общего ПК. Для личной озвучки выберите «На этом устройстве».':'Здесь ведущий выключен. Звук на других устройствах не изменится.'}</small>
 ${active?`${menu('hostVoice','Озвучка',micMode(),[['studio','Шоу · нейроголос'],['mix','Шоу + имена и слова'],['system','Системный голос']])}
 ${menu('hostTalk','Как часто',micTalk(),[['sparse','Начало и финал'],['normal','По ходу игры'],['chatty','Больше шуток']])}
 <label>Громкость<input id="micGain" type="range" min="0" max="1" step="0.05" value="${micLevel()}" oninput="localStorage[micKey(this.id)]=this.value;if(boothPlayer)boothPlayer.volume=+this.value;if(!+this.value)stopMic()"></label>
 <button class="yellow" id="tryMic" onclick="previewMic()" ${state.panel?.clip?'disabled':''}>▶ Проба голоса</button>
 ${!online&&state.host&&state.phase==='lobby'?'<button class="ghost" id="tryLocal" onclick="sampleLocal()">▶ Мой MP3</button>':''}`:''}
 <button class="ghost" onclick="$('onAir').open=false">Готово</button></div></details>`
}
function setMic(key,value){
 stopMic()
 if(state.host&&key==='route'){
  if(value==='off'){
   localStorage.savedVoice=micMode()
   localStorage.hostVoice='off'
  }else localStorage.hostVoice=localStorage.savedVoice||'studio'
 }else localStorage[micKey(key)]=value
 $('onAir').outerHTML=presenterOptions()
 $('onAir').open=true
 if(state.host&&key==='route')send()
 if(key==='hostTalk'||micMode()==='off'||state.panel?.clip)return
 if(state.phase==='brief')narrateGuide(state,true)
 else previewMic()
}
const voiceDeck=new Audio()
function boothClip(code){
 voiceDeck.onplaying=voiceDeck.onended=null
 voiceDeck.src='/booth/'+code+(state.host?'?take=2':'?builtIn=1')
 voiceDeck.volume=micLevel()
 return boothPlayer=voiceDeck
}
function rotateLine(cue){
 const tray=punchlines[cue]
 if(!tray)return null
 let {bag=[],recent} = usedLines.get(cue)||{}
 if(!bag.length)bag=tray.slice()
 let allowed=bag.filter(entry=>entry!==recent)
 if(!allowed.length)allowed=bag
 const next=allowed[Math.floor(Math.random()*allowed.length)]
 usedLines.set(cue,{bag:bag.filter(v=>v!==next),recent:next})
 return next
}
function micCaption(text='',guest=null){
 const stripe=$('micCaption')
 stripe.hidden=!text
 stripe.textContent=text?'🎙 '+text:''
 if(guest&&text){
  const tag=document.createElement('span')
  tag.className='ribName'
  tag.innerHTML='<i>'+faces[guest.face]+'</i>'
  tag.append(document.createTextNode(guest.name))
  stripe.prepend(tag)
 }
}
function stopMic(){
 clearTimeout(boothDelay)
 liveTease=''
 if(boothPlayer){boothPlayer.pause();boothPlayer=null}
 if(boothSpeech){boothSpeech=null;window.speechSynthesis?.cancel()}
 micCaption()
}
function localLine(text){
 const system=window.speechSynthesis
 if(!system||!window.SpeechSynthesisUtterance)return false
 const voices=system.getVoices()
 const russian=voices.find(v=>v.localService&&v.lang.toLowerCase().startsWith('ru'))
 if(!russian)return false
 const line=boothSpeech=new SpeechSynthesisUtterance(text)
 line.voice=russian;line.lang='ru-RU';line.volume=micLevel();line.rate=1.04
 line.onend=line.onerror=()=>{if(boothSpeech===line){boothSpeech=null;liveTease='';micCaption()}}
 system.speak(line)
 return true
}
function deliver(cue,custom='',demo=false,guest=null){
 if(state.paused||state.panel?.clip||micMode()==='off'||!micLevel())return
 const mood=state.room?.adult?'late':state.room?.friends?'pals':''
 const spot=mood&&micTalk()==='chatty'&&(cue==='ribNom'?'Nom':cue.startsWith('ribSelf')?'Self':'')
 const item=rotateLine(spot&&(demo||Math.random()<.66)?mood+spot:cue)
 if(!item)return
 const [id,script]=item
 stopMic()
 liveTease=guest?cue:''
 if(guest)custom=guest.name+'! '+script
 lastAir=performance.now()
 if(micMode()==='system'||custom&&micMode()==='mix'){
  if(localLine(custom||script)){micCaption(guest?script:custom||script,guest);return}
  if(demo)note('Нет локального русского голоса. Включена запись.')
 }
 const player=boothClip(id),take=player.src
 player.onplaying=()=>{if(boothPlayer===player)micCaption(script,guest)}
 player.onended=()=>{if(boothPlayer===player){boothPlayer=null;liveTease='';micCaption()}}
 player.play().catch(err=>{
  if(boothPlayer!==player||take!==player.src||err.name==='AbortError')return
  boothPlayer=null
  micCaption()
  if(err.name==='NotAllowedError')note('Откройте «Ведущий» и нажмите «Проба голоса», чтобы разрешить звук.')
  else if(!localLine(script))note('Не удалось воспроизвести реплику')
 })
}
function sampleLocal(){
 stopMic()
 const demo=boothPlayer=new Audio('/booth/preview?at='+Date.now())
 demo.volume=micLevel()
 demo.onended=()=>{if(boothPlayer===demo)boothPlayer=null}
 demo.play().catch(()=>{
  if(boothPlayer!==demo)return
  boothPlayer=null
  note('Положите Проба.mp3 в папку «Голос» рядом с игрой')
 })
}
function previewMic(){
 audioOn()
 if(micTalk()==='chatty')deliver('ribSelf','',true)
 else deliver(Math.random()<.5?'test':'hello','',true)
}
function closingCue(s){
 const rank=s.players.slice().sort((a,b)=>b.points-a.points)
 if(!rank[0]?.points)return ['empty']
 if(rank.length===1)return ['one']
 const margin=rank[0].points-rank[1].points
 if(!margin)return ['tied']
 const close=margin<=Math.max(1,rank[0].points*.05)
 return [close?'close':'end',`Первое место занимает ${rank[0].name}! ${close?'Вот это отрыв! Где моя лупа?':'Аплодисменты чемпиону!'}`]
}
function eventCue(s,mode,x){
 if(x.action==='duel')return x.title==='Финал'?'finalduel':'duel'
 if(x.action==='sketch')return 'draw'
 if(x.action==='choose'&&x.tiles?.length)return 'vote'
 if(x.action!=='reveal')return ''
 if(mode==='likeness'&&x.image)return 'portrait'
 if(mode==='coil'&&x.title.startsWith('Уцелел'))return 'snake'
 if(mode==='nominate'&&x.bars?.[0]?.total===s.players.length)return 'unanimous'
 if(mode==='familiar'&&x.bars){
  const winners=x.gains.filter(p=>p.amount>0).length
  if(winners===s.players.length)return 'known'
  if(!winners)return 'unknown'
 }
 if(mode==='jukebox'&&x.gains){
  const solved=x.gains.filter(p=>p.amount>=100).length
  return solved===s.players.length&&solved>1?'tuneall':x.gains.every(p=>!p.amount)?'tunenone':'tune'
 }
 if(mode==='gesture'&&x.note.startsWith('Угадал'))return 'right'
 return x.gains?'reveal':''
}
function pickCue(s,first,newTurn){
 const x=s.panel||{},mode=s.room.mode
 if(s.phase==='end')return closingCue(s)
 if(s.phase==='interval')return ['interval']
 if(first&&punchlines['intro_'+mode])return ['intro_'+mode]
 if(s.phase==='exact')return ['exact']
 if(s.phase==='meaning'){
  const [a,b]=s.words.map(word=>word.line)
  return ['compare',a.length+b.length<60?`Было «${a}», стало «${b}». Где они свернули? Голосуйте!`:'']
 }
 if(s.phase==='prize'){
  const v=s.verdict
  if(v?.exact)return ['vote']
  return [v.yes===v.no?'split':v.yes>v.no?'saved':'lost']
 }
 if(s.phase==='explain'&&s.results?.length){
  const hits=s.results.filter(r=>r.hit).length
  return [!hits?'none':s.results.length===1?'right':hits===s.results.length?'all':hits===1?'solo':'']
 }
 if(s.phase==='event'){
  const line=eventCue(s,mode,x)
  return [line||(newTurn&&mode!=='jukebox'?'round':'')]
 }
 return [({guess:'guess',draw:'draw',live:'draw',review:s.players.some(p=>p.ready)?'right':'reveal',show:'gallery',question:mode==='bluff'?'bluffvote':'question',invent:'invent',gap:'invent',judge:'bluffvote',unmask:'unmask',pick:'round'})[s.phase]||'']
}
const banterBook={runs:new Map(),targets:[],teases:0,top:'',turns:0,phase:'',since:0,waiting:'',once:false}
let boothDelay=0,liveTease=''
function restartAsides(){
 clearTimeout(boothDelay)
 banterBook.runs.clear()
 Object.assign(banterBook,{targets:[],teases:0,top:'',turns:0,phase:'',since:0,waiting:'',once:false})
}
function selfLine(mode){
 if(['phone','comic','stage','bot','likeness','squiggle','beast','tee','fakeart'].includes(mode))return 'ribSelfDraw'
 if(['quiz','smart','bluff'].includes(mode))return 'ribSelfQuiz'
 return mode==='jukebox'?'ribSelfTune':'ribSelf'
}
function uniqueFirst(list,score){
 const ordered=list.slice().sort((a,b)=>b[score]-a[score])
 return ordered[0]?.[score]>0&&ordered[0][score]!==ordered[1]?.[score]?ordered[0]:null
}
function matchTease(s){
 const x=s.panel||{},mode=s.room.mode,rank=s.players.slice().sort((a,b)=>b.points-a.points)
 const top=uniqueFirst(rank,'points'),past=banterBook.top
 if(top)banterBook.top=top.name
 if(s.phase==='end'){
  if(!top||rank.length===1)return null
  return rank[1].points>0&&top.points-rank[1].points<=Math.max(1,top.points*.05)&&rank[1].points!==rank[2]?.points?['ribSilver',rank[1].name]:['ribChamp',top.name]
 }
 if(s.phase==='explain'&&s.results?.length){
  const hits=s.results.filter(p=>p.hit),miss=s.results.filter(p=>!p.hit&&p.reply)
  const streak=[],returning=[]
  for(const p of s.results){
   const old=banterBook.runs.get(p.who)||0
   const tally=p.hit?Math.max(old,0)+1:Math.min(old,0)-1
   banterBook.runs.set(p.who,tally)
   if(tally>=3)streak.push(p.who)
   if(p.hit&&old<=-2)returning.push(p.who)
  }
  if(returning.length===1)return ['ribReturn',returning[0]]
  if(streak.length===1)return ['ribStreak',streak[0]]
  if(hits.length===1&&rank.length>=2)return ['ribBrain',hits[0].who]
  if(miss.length===1&&hits.length===rank.length-1&&rank.length>=3)return ['ribMiss',miss[0].who]
 }
 if(s.phase==='prize'){
  const v=s.verdict
  if(v.no>v.yes&&s.pages.length)return ['ribPhone',s.pages.at(-1).who]
 }
 if(s.phase==='exact')return ['ribExact',s.words.at(-1).who]
 if(s.phase==='meaning'&&s.words?.[1]?.line!=='Без ответа')return ['ribTranslation',s.words[1].who]
 if(s.phase==='review'&&mode==='stage'&&s.pages?.[0]?.pic)return ['ribPhone',s.pages[0].who]
 if(x.action==='reveal'){
  if(mode==='nominate'){
   const star=uniqueFirst(x.bars||[],'total')
   if(star)return ['ribNom',star.name]
  }
  if(mode==='jukebox'){
   const half=x.gains?.filter(p=>p.amount===50)||[],full=x.gains?.filter(p=>p.amount>=100)||[]
   if(half.length===1)return ['ribHalf',half[0].name]
   if(full.length===1)return ['ribTune',full[0].name]
  }
  if(mode==='squiggle'){
   const best=uniqueFirst(x.tiles||[],'stars')
   if(best)return ['ribSketch',best.author]
  }
  if(mode==='likeness'&&x.image)return ['ribPortrait',x.title]
  if(mode==='beast'&&x.fighters)return ['ribDuel',x.title.slice('Победа · '.length)]
  if(mode==='gesture'&&x.note.startsWith('Угадал · '))return ['ribMime',x.note.slice('Угадал · '.length)]
  if(mode==='coil'&&x.title.startsWith('Уцелел · '))return ['ribSnake',x.title.slice('Уцелел · '.length)]
 }
 if(top&&rank.length>1&&(x.gains||s.phase==='explain'||s.phase==='unmask'||s.phase==='review')){
  if(past&&past!==top.name)return ['ribSwap',top.name]
  if(top.points>rank[1].points*1.3)return ['ribLeader',top.name]
 }
 return null
}
function teaseChoice(s){
 const found=matchTease(s),mode=s.room.mode
 const result=['explain','unmask','review','prize'].includes(s.phase)||s.panel?.action==='reveal'
 if(s.phase==='end')return found||['ribSelfEnd']
 if(result||found){
  banterBook.turns++
  if(banterBook.teases>=2||found&&banterBook.targets.includes(found[1]))return [banterBook.turns%2?selfLine(mode):'ribSelf']
  if(found)return found
  if(banterBook.turns%2===0)return [selfLine(mode)]
 }
 return null
}
function playAside(s,pick){
 const [cue,who]=pick
 const guest=s.players.find(p=>p.name===who)
 if(who&&(!guest||guest.offline||banterBook.targets.includes(who)))return false
 if(guest){
  banterBook.targets=[who,...banterBook.targets].slice(0,s.players.length>=5?2:1)
  banterBook.teases++
 }else banterBook.teases=0
 previousCue=cue
 deliver(cue,'',false,guest)
 return true
}
function pauseForAside(s,pick){
 const started=performance.now()
 function tryLater(){
  if(state.stamp!==s.stamp||state.paused||state.panel?.clip||micTalk()!=='chatty'||micMode()==='off'||!micLevel())return
  if(performance.now()-started>6000||s.left&&state.left<3)return
  if(boothPlayer||boothSpeech||performance.now()-lastAir<3200){
   boothDelay=setTimeout(tryLater,250)
   return
  }
  playAside(state,pick)
 }
 tryLater()
}
function checkWait(s){
 const book=banterBook
 if(s.paused||micMode()==='off'||micTalk()!=='chatty'||!micLevel()||s.panel?.clip)return
 const drawing=s.phase==='draw'||s.panel?.action==='sketch'&&s.panel.needed===s.players.length
 if(!drawing&&!['guess','question','story'].includes(s.phase))return
 const now=performance.now()
 if(book.phase!==s.stamp)Object.assign(book,{phase:s.stamp,since:now,once:false,waiting:'',held:0})
 const lag=s.players.filter(p=>!p.ready)
 const waiting=lag.length===1&&!lag[0].offline?lag[0].name:''
 if(waiting!==book.waiting){
  if(liveTease==='ribCanvas'||liveTease==='ribWait')stopMic()
  book.waiting=waiting;book.held=now
 }
 if(book.once||s.players.length<2||s.left&&s.left<=6||boothPlayer||boothSpeech||now-lastAir<7000)return
 const elapsed=now-book.since
 const first=s.players.filter(p=>p.ready&&!p.offline)
 let pick
 if(first.length===1&&s.players.length>2&&elapsed<4600&&s.phase==='question')pick=['ribFast',first[0].name]
 else if(waiting&&elapsed>13000&&now-book.held>5200)pick=[drawing?'ribCanvas':'ribWait',waiting]
 else if(elapsed>24000&&drawing)pick=['ribSelfDraw']
 if(!pick)return
 if(book.teases>=2||book.targets.includes(pick[1]))pick=['ribSelf']
 book.once=playAside(s,pick)
}


function studioCue(s){
 if(!s.host&&micMode()==='off'){lastKind='';restartAsides();return}
 clearTimeout(boothDelay)
 if(liveTease==='ribCanvas'||liveTease==='ribWait')stopMic()
 const mode=s.room.mode
 if(s.phase==='lobby'){
  if(lastKind)stopMic()
  restartAsides()
  lastKind='';lastTurn=0;previousCue='';lastAir=-Infinity
  return
 }
 const first=lastKind!==mode,newTurn=s.turn!==lastTurn
 lastKind=mode;lastTurn=s.turn
 if(s.panel?.clip){stopMic();return}
 if(first)restartAsides()
 if(micTalk()==='chatty'&&micMode()!=='off'&&!first){
  const pick=teaseChoice(s)
  if(pick){
   if(s.phase==='end'){
    if(!playAside(s,pick))playAside(s,['ribSelfEnd'])
   }else pauseForAside(s,pick)
   return
  }
 }
 const [cue,custom]=pickCue(s,first,newTurn)
 const finish=['interval','end'].includes(s.phase)
 if(!cue||micMode()==='off')return
 if(!first&&!finish){
  if(micTalk()==='sparse')return
  const gap=performance.now()-lastAir
  if(gap<(micTalk()==='chatty'?3200:8500)||boothPlayer||boothSpeech)return
  if(cue===previousCue&&micTalk()!=='chatty'&&gap<23000)return
 }
 previousCue=cue
 deliver(cue,custom)
}
document.addEventListener('pointerdown',e=>{const panel=$('onAir');if(panel?.open&&!panel.contains(e.target))panel.open=false})
document.body.insertAdjacentHTML('beforeend','<div id="micCaption" hidden></div>')
document.head.insertAdjacentHTML('beforeend',`<style>
#onAir{position:relative;z-index:25}#onAir summary{cursor:pointer;list-style:none;padding:9px 13px;background:#fff;border:2px solid #302044;border-radius:16px;font-weight:700;font-size:15px}
#onAir[open] summary{background:#ffde84}
.boothCard{position:absolute;top:calc(100% + 9px);right:0;width:min(310px,88vw);max-height:74dvh;overflow:auto;overscroll-behavior:contain;padding:16px;background:#fff;border:3px solid #302044;border-radius:20px;box-shadow:0 6px #30204433;text-align:left}
.boothCard label{display:grid;gap:4px}.boothCard select,.boothCard input{width:100%;min-width:0}
.ribName{display:inline-flex;align-items:center;gap:7px;vertical-align:middle;border-radius:20px;padding:3px 12px 3px 4px;margin-right:10px;background:#ffcf77;color:#241842;font-size:.95em;animation:ribBounce .35s ease-out}
.ribName i,.ribName i>*{display:inline-flex;width:32px;height:32px}
@keyframes ribBounce{from{transform:rotate(-6deg) scale(.8)}70%{transform:rotate(3deg) scale(1.05)}}
@media(prefers-reduced-motion:reduce){.ribName{animation:none}}
#micCaption{position:fixed;bottom:15px;left:50%;transform:translateX(-50%);border-radius:18px;background:#211a42ef;color:white;font-size:clamp(15px,1.3vw,22px);font-weight:600;max-width:90%;width:max-content;padding:12px 19px;text-align:center;z-index:22;pointer-events:none;box-shadow:0 4px 20px #23143e33}
@media(max-width:850px){.boothCard{position:fixed;top:10dvh;right:5vw}}
</style>`)
