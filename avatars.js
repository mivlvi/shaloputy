const maskNames=['Кусь','Глубоковод','Йети','Морошка','Космокот','Граф Клюква','Шипучка','Луноход','Бублик','Барон Мёд','Мармелад','Зефирка','Сэр Перчик','Финик','Соня','Пончик','Капитан Тина','Профессор Писк','Дымок','Бархат','Ракета','Мята','Пиксель','Кекс']
function makeMask(n){
 const [fur,sky,trim]=[
 ['#ff914b','#b6edfd','#fff1ce'],['#9583ff','#ffdb62','#50f5ec'],['#ecfbfc','#96a6ff','#80e4ff'],['#ffc63d','#fda3d2','#fa6e54'],
 ['#7859c4','#9defc7','#fa90e0'],['#ee6588','#c0c3ff','#ffde98'],['#73dc81','#ffde98','#f9fe99'],['#59cddd','#f6a0cd','#d8ffff'],
 ['#f6c577','#9bafff','#fff3d4'],['#ffd445','#68ddd5','#733b55'],['#fa908e','#bfe889','#ffde88'],['#f5edff','#b687f3','#ff95ca'],
 ['#ef5343','#9ceddd','#7fc44b'],['#bf815f','#fbc762','#fbe5bf'],['#8793b9','#fbab85','#d6dfff'],['#fb91c4','#acf1ff','#fff0b0'],
 ['#71dea6','#abafff','#ffffcd'],['#c58beb','#ffe586','#ffc5e0'],['#515675','#86e5e9','#ffaf59'],['#633c87','#ffb8d7','#f1affe'],
 ['#faf1d4','#ff896a','#ef5469'],['#93ecd9','#c986fa','#2ca99e'],['#70acff','#ffcd72','#ff7d84'],['#e89c53','#a7d6fd','#ffdf99']
 ][n]
 const ink='#231c40'
 const pair=bits=>bits+`<g transform="translate(100 0) scale(-1 1)">${bits}</g>`
 const path=(d,c=fur,w=4)=>`<path d="${d}" fill="${c}" stroke="${ink}" stroke-width="${w}"/>`
 const dot=(a,b,r,c,w=0)=>`<circle cx="${a}" cy="${b}" r="${r}" fill="${c}" stroke="${ink}" stroke-width="${w}"/>`
 const ear=pair(path('M17 49Q8 9 15 9Q23 6 42 32Z')+path('M21 36L19 19L32 32Z',trim,0))
 const rounds=pair(dot(24,30,15,fur,4)+dot(24,30,8,trim))
 const horns=pair(path('M22 40Q7 31 16 9Q18 23 37 21Z',trim))
 const wings=pair(path('M31 38Q7 14 6 28L13 43L5 45L21 62Z'))
 const stalk=pair(path('M29 36L20 14','none')+dot(20,14,7,trim,3))
 const topper=[
  ear,stalk,horns,rounds,ear,wings,
  pair(path('M24 50L6 17L31 31L33 8L44 36Z',trim)),stalk,
  pair(path('M16 45Q0 24 16 19Q29 14 37 33Z',trim)),stalk,wings,
  pair(path('M28 42Q11 4 25 4Q38 3 39 36Z')+path('M27 32L25 14L34 32Z',trim,0)),
  path('M39 32Q39 8 64 6L53 24L70 20L59 38Z',trim),rounds,
  ear,rounds,pair(dot(30,30,16,fur,4)),rounds,ear,wings,
  pair(path('M24 53L8 16L38 39Z',trim)),horns,
  pair(path('M26 40V20H12V9H30V31Z',trim)),rounds
 ][n]
 const outline=['M14 58Q12 23 50 23Q88 23 86 58L93 65L70 84Q50 94 30 84L7 65Z','M14 67Q8 22 50 22Q92 22 86 67Q97 89 73 82Q60 96 50 84Q36 96 27 82Q3 89 14 67Z','M12 61Q12 25 50 25Q88 25 88 61Q88 87 50 87Q12 87 12 61Z','M13 44Q14 26 31 26H69Q86 26 87 44V70Q86 87 66 87H34Q14 87 13 70Z'][n%4]
 const blaze=path('M14 61Q29 50 50 71Q71 50 86 61Q76 86 50 86Q24 86 14 61Z',trim,0)
 const brows=pair(path('M19 48L42 42L44 58Q27 75 19 48Z',trim,0))
 const freckles=pair(dot(21,62,3,trim)+dot(28,66,2,trim))
 const spots=pair(dot(33,53,13,trim))
 const stars=pair(path('M32 37L36 46L46 49L38 56L39 66L31 61L22 65L24 55L17 48L27 46Z',trim,0))
 const visor=path('M17 51Q17 38 29 38H71Q83 38 83 51V56Q83 68 71 68H29Q17 68 17 56Z',ink,0)
 const mask=[blaze,freckles,spots,brows,stars,blaze,freckles,visor,blaze,spots,stars,freckles,brows,blaze,spots,stars,freckles,spots,brows,blaze,freckles,brows,visor,blaze][n]
 const eye=(n===7||n===22)?path('M28 49H37V59H28Z',trim,0):n%6===3?path('M26 55Q32 43 39 55','none',5):dot(33,53,7,ink)+dot(31,50,2.4,'white')
 const eyes=pair(eye)
 const mouth=[path('M39 69Q51 76 61 69Q57 87 44 79Z','#fd6385',3),path('M42 70Q50 79 58 70','none'),path('M39 72Q44 77 50 70Q55 77 61 72','none',3)+path('M46 66H54L50 71Z',ink,2),dot(50,72,5,'#ff7789',3)][n%4]
 const crown=path('M35 32L29 12L43 19L50 6L58 19L71 12L65 32Z','#ffe455',3)
 const prop=path('M50 25V12','none',3)+path('M50 13Q18 18 27 7Q34 2 50 13Q80 2 73 13Q69 19 50 13Z',trim,3)
 const flower=dot(70,26,10,trim,3)+dot(70,26,4,'#ffec62')
 const glasses=pair(dot(33,53,12,'none',3))+path('M45 52H55','none',3)
 const cap=path('M27 32Q32 6 55 14Q67 15 71 32Z',trim,3)+path('M28 32H79L72 37H28Z',trim,3)
 const stripe=pair(path('M38 27L41 40L46 26Z',trim,0))
 const spark=path('M52 24L41 34H50L46 44L60 30H52L58 24Z','#ffe757',1)
 const detail=[stripe,'',spark,flower,prop,crown,stripe,'',cap,crown,flower,'',spark,glasses,stripe,flower,cap,glasses,spark,crown,prop,flower,'',cap][n]
 return `<svg class="pal" style="--lag:-${(n*.71).toFixed(2)}s;--tempo:${3+(n%5)*.37}s" viewBox="0 0 100 100" role="img" aria-label="${maskNames[n]}" stroke-linejoin="round" stroke-linecap="round"><title>${maskNames[n]}</title>${dot(50,51,46,sky)}<g class="palMove"><g class="palEar">${topper}</g>${path(outline)}${mask}${pair(dot(25,62,4,'#ff799380'))}<g class="palEyes">${eyes}</g>${mouth}${detail}</g></svg>`
}
const faces=maskNames.map((_,n)=>makeMask(n))
const littleBand=[
 ['Пельмеш','с', '#ff9374','#fff0c4','M12 61Q7 42 21 41Q21 27 33 31Q39 16 49 27Q59 15 66 30Q82 24 80 40Q95 41 88 64Q80 82 50 82T12 61Z','M21 51Q48 23 79 51'],
 ['Тостер Пётр','!', '#c7b5ff','#e89d50','M21 77V45C-5 12 105 12 79 45V77Q50 89 21 77Z','M29 70V40Q50 25 71 40V70Z'],
 ['Кактусик','✦','#ffda7c','#70d499','M32 84V65Q7 63 10 38Q17 30 22 42L30 49V33A20 20 0 0 1 70 33V52L79 42Q81 27 90 38Q97 64 68 69V84Z','M30 35L23 26M46 18L41 6M66 27L78 15'],
 ['Мистер Облако','!', '#76b4ff','#fff','M17 76C1 70 7 39 24 42C16 9 57 11 61 30C78 15 95 39 82 51C106 73 78 87 61 77Q45 95 17 76Z','M25 25L17 16M74 24L81 12'],
 ['Сыр Борис','о','#ffaecb','#ffd844','M14 78V36L61 15L88 43V78Z','M14 36L88 43M31 31L40 28M54 33L67 29'],
 ['Баклажанго','~','#9ce6ce','#bb8ae7','M47 25C27 26 34 41 15 57C-5 88 81 99 80 49Q77 23 47 25Z','M32 27L44 14L56 22L67 12L71 32L54 28L44 35Z'],
 ['Капитан Желе','!','#96e0ff','#ff7a91','M15 68Q22 21 41 24H60Q80 24 85 68Q96 88 66 78Q50 92 37 78Q5 85 15 68Z','M32 34Q48 28 67 34'],
 ['Носок судьбы','с','#f8c46c','#8ed8eb','M36 14H78V62Q78 86 31 84Q6 84 11 67Q12 56 36 53Z','M36 25H78M36 33H78M14 64L26 80']
]
littleBand.forEach(([name,lip,sky,tone,shape,seam],i)=>{
 maskNames.push(name)
 faces.push(`<svg class="pal" viewBox="0 0 100 100" style="--tempo:${2.1+i*.23}s;--lag:-${i*.32}s" role="img" aria-label="${name}" stroke="#241d43" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"><title>${name}</title><circle cx="50" cy="50" r="46" fill="${sky}" stroke="none"/><g class="palMove"><path d="${shape}" fill="${tone}"/><path d="${seam}" fill="none" stroke-width="2.8"/><g class="palEyes">${[39,65].map(x=>`<circle cx="${x}" cy="52" r="9" fill="white"/><circle class="googly" cx="${x}" cy="52" r="4" fill="#241d43" stroke="none"/>`).join('')}</g><path d="M47 65Q52 ${i%2?59:74} 58 65" fill="none"/><path class="palEar" d="${i%2?'M47 64Q50 83 56 65Z':'M33 62h-6M70 62h6'}" stroke="#dc447d" fill="#ff7993"/></g></svg>`)
})
function pickMask(index){
 face=index
 $('palView').innerHTML=faces[face]
 $('palName').textContent=maskNames[face]
 document.querySelectorAll('.faces button').forEach((el,i)=>{el.classList.toggle('on',i===face);el.setAttribute('aria-pressed',String(i===face))})
}
function dressingRoom(){
 return `<div class="dressing"><div id="palView">${faces[face]}</div><div><small>Ваш персонаж</small><h2 id="palName">${maskNames[face]}</h2></div><button type="button" class="ghost" onclick="pickMask((face+1+Math.floor(Math.random()*(faces.length-1)))%faces.length)">Случайный</button></div><div class="faces">${faces.map((art,i)=>`<button type="button" aria-pressed="${i===face}" class="${i===face?'on':''}" onclick="pickMask(${i})">${art}</button>`).join('')}</div>`
}
const closet=document.createElement('style')
closet.textContent=`
.pal{display:inline-block;width:38px;height:38px;vertical-align:middle;overflow:visible}
.pill .pal{width:34px;height:34px}.pill i:has(.pal){display:flex}.rank .pal{width:44px;height:44px}
.dressing{display:flex;align-items:center;justify-content:space-between;text-align:left;width:100%;gap:8px;border-radius:20px;background:linear-gradient(125deg,#ede9ff,#ffedcc);padding:6px 12px}
.dressing .pal{width:clamp(54px,17vw,88px);height:auto}.dressing h2{margin:0;font-size:clamp(16px,4vw,24px);line-height:1.04}.dressing small{font-size:12px}.dressing button.ghost{padding:9px;font-size:13px}
.faces button{min-width:0;padding:1px;display:grid;place-items:center;aspect-ratio:1}.faces .pal{width:100%;height:auto}.faces .on{background:#ffdf56;box-shadow:0 3px #241d43}
.palEyes,.palMove,.palEar{transform-origin:50px 52px}
@media(prefers-reduced-motion:no-preference){
 .googly{animation:googly var(--tempo) var(--lag) infinite}
 .palEyes{animation:palBlink var(--tempo) var(--lag) infinite}
 .palMove{animation:palDance var(--tempo) var(--lag) ease-in-out infinite}
 .palEar{animation:palEars var(--tempo) var(--lag) ease-in-out infinite}
 .faces button:not(.on):not(:hover) .palMove,.faces button:not(.on):not(:hover) .palEar{animation:none}
 #palView .pal{animation:palPop .4s both}
}
@keyframes googly{0%,40%,100%{transform:translateX(-3px)}46%,80%{transform:translateX(3px)}}
@keyframes palDance{0%,100%{transform:translateY(1px) rotate(-3deg)}50%{transform:translateY(-2px) rotate(4deg)}}
@keyframes palBlink{0%,73%,79%,100%{transform:scaleY(1)}76%{transform:scaleY(.06)}}
@keyframes palEars{0%,22%,34%,100%{transform:none}26%{transform:scale(1.09,.92)}30%{transform:scale(.97,1.05)}}
@keyframes palPop{0%{transform:scale(.45) rotate(-13deg)}70%{transform:scale(1.12)}}
`
document.head.append(closet)
