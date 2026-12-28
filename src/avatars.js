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
 return `<svg class="pal" style="--lag:-${(n*.71).toFixed(2)}s;--tempo:${3+(n%5)*.37}s" viewBox="0 0 100 100" role="img" aria-label="Аватар ${n+1}" stroke-linejoin="round" stroke-linecap="round">${dot(50,51,46,sky)}<g class="palMove"><g class="palEar">${topper}</g>${path(outline)}${mask}${pair(dot(25,62,4,'#ff799380'))}<g class="palEyes">${eyes}</g>${mouth}${detail}</g></svg>`
}
const faces=Array.from({length:24},(_,n)=>makeMask(n))
const littleBand=[
 ['с', '#ff9374','#fff0c4','M12 61Q7 42 21 41Q21 27 33 31Q39 16 49 27Q59 15 66 30Q82 24 80 40Q95 41 88 64Q80 82 50 82T12 61Z','M21 51Q48 23 79 51'],
 ['!', '#c7b5ff','#e89d50','M21 77V45C-5 12 105 12 79 45V77Q50 89 21 77Z','M29 70V40Q50 25 71 40V70Z'],
 ['✦','#ffda7c','#70d499','M32 84V65Q7 63 10 38Q17 30 22 42L30 49V33A20 20 0 0 1 70 33V52L79 42Q81 27 90 38Q97 64 68 69V84Z','M30 35L23 26M46 18L41 6M66 27L78 15'],
 ['!', '#76b4ff','#fff','M17 76C1 70 7 39 24 42C16 9 57 11 61 30C78 15 95 39 82 51C106 73 78 87 61 77Q45 95 17 76Z','M25 25L17 16M74 24L81 12'],
 ['о','#ffaecb','#ffd844','M14 78V36L61 15L88 43V78Z','M14 36L88 43M31 31L40 28M54 33L67 29'],
 ['~','#9ce6ce','#bb8ae7','M47 25C27 26 34 41 15 57C-5 88 81 99 80 49Q77 23 47 25Z','M32 27L44 14L56 22L67 12L71 32L54 28L44 35Z'],
 ['!','#96e0ff','#ff7a91','M15 68Q22 21 41 24H60Q80 24 85 68Q96 88 66 78Q50 92 37 78Q5 85 15 68Z','M32 34Q48 28 67 34'],
 ['с','#f8c46c','#8ed8eb','M36 14H78V62Q78 86 31 84Q6 84 11 67Q12 56 36 53Z','M36 25H78M36 33H78M14 64L26 80']
]
littleBand.forEach(([lip,sky,tone,shape,seam],i)=>{
 faces.push(`<svg class="pal" viewBox="0 0 100 100" style="--tempo:${2.1+i*.23}s;--lag:-${i*.32}s" role="img" aria-label="Аватар ${25+i}" stroke="#241d43" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"><circle cx="50" cy="50" r="46" fill="${sky}" stroke="none"/><g class="palMove"><path d="${shape}" fill="${tone}"/><path d="${seam}" fill="none" stroke-width="2.8"/><g class="palEyes">${[39,65].map(x=>`<circle cx="${x}" cy="52" r="9" fill="white"/><circle class="googly" cx="${x}" cy="52" r="4" fill="#241d43" stroke="none"/>`).join('')}</g><path d="M47 65Q52 ${i%2?59:74} 58 65" fill="none"/><path class="palEar" d="${i%2?'M47 64Q50 83 56 65Z':'M33 62h-6M70 62h6'}" stroke="#dc447d" fill="#ff7993"/></g></svg>`)
})
function fillWardrobe(){
 const midnight='#241d43',honey='#ffda57',ice='#89faff',blush='#ff5188'
 const mark=(d,c='none',w=3.6)=>`<path d="${d}" fill="${c}" stroke-width="${w}"/>`
 const bead=(x,y,r,c,w=0)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke-width="${w}"/>`
 const twins=art=>art+`<g transform="translate(100 0) scale(-1 1)">${art}</g>`
 const gem=mark('M50 14L57 23L50 31L43 23Z',honey,2.5)
 const round='M15 58Q15 25 50 25T85 58Q85 87 50 87T15 58Z'
 const ears=twins(mark('M18 45L15 14L39 30Z','#ffb25a'))
 const fins=twins(mark('M25 42L4 30Q5 55 25 60Z','#8de7a4'))
 const pupils=twins(bead(34,54,7,midnight)+bead(32,51,2.5,'white'))
 const glare=twins(mark('M20 43L43 52Q40 64 28 59Q22 57 20 43Z','#fff6a2')+bead(33,53,4,midnight))
 const wink=bead(34,54,7,midnight)+bead(32,51,2,'white')+mark('M59 48L73 54L59 58','none',5)
 const visor=mark('M18 53Q18 40 33 40H67Q82 40 82 53T67 66H33Q18 66 18 53Z',midnight)+twins(mark('M30 48H37V59H30Z',ice,0))
 const tongue=mark('M33 65Q51 72 67 63Q63 80 46 77Z',midnight)+mark('M46 70Q48 88 60 84Q66 82 62 68Z',blush,2.6)+mark('M54 71L55 76','none',2)
 const grin=mark('M39 69Q51 81 62 67')
 const fang=mark('M32 68L45 66L51 71L59 65L70 63')+mark('M35 68L42 77L46 67Z','white',2)
 const owl=twins(bead(33,52,16,'white',3))+pupils
 const blushes=twins(bead(24,64,4,'#ff746f99'))
 const crest=mark('M16 33L8 20Q49 -7 92 20L83 33Z','#476ce4')+mark('M16 31H84Q76 45 50 43Q24 45 16 31Z','#302d55')+mark('M41 17L50 14L59 17Q59 29 50 32Q41 29 41 17Z',honey,2.6)
 const hood=mark('M13 38L30 28L46 5L72 11L57 17L72 30L88 38Q55 45 13 38Z','#8654d9')+mark('M29 30Q48 34 71 30L77 36H22Z',honey,2)+bead(47,20,3,'white')
 const leaves=twins(mark('M50 32Q18 41 19 8Q46 6 50 32Z','#6ee980')+mark('M50 32L32 19'))
 const jet=twins(mark('M25 45L6 12L33 23L42 36Z','#566d9e')+mark('M20 27L30 32','none',3))
 const pins=twins(mark('M28 34L19 15')+bead(19,15,7,ice,3))
 const wrap=mark('M19 78Q43 89 81 77L79 88Q46 99 20 88Z','#cf395b')+twins(mark('M31 83L34 91M42 85L44 92', 'none',3))
 const specs=twins(bead(34,54,13,'#fff9dc',3))+mark('M47 54H53')+pupils
 const parade=[
 ['В полицейской фуражке','#83eddf','#ffbc65',ears,pupils,grin,crest],
 ['Сердитый огонёк','#ffe264','#ff534b','',glare,fang,'','M50 89Q3 88 13 49L27 25L30 44Q51 32 47 5Q74 16 72 45L84 31Q102 83 50 89Z'],
 ['Злой колючий шар','#b2f3ff','#9857cc',twins(mark('M28 44L5 23L31 27L30 7L48 31Z','#7343ac')),glare,mark('M35 76Q50 60 65 76'),mark('M43 32L49 39L57 30')],
 ['Дразнящийся лис','#ffb0da','#ff9949',ears,wink,tongue,mark('M14 60H5M15 67L6 69M85 60H95M84 67L94 69')],
 ['Дразнящаяся лягушка','#aa9cff','#7cec82',twins(bead(30,33,16,'#7cec82',3)),twins(bead(30,39,14,'white',3)+bead(35,42,6,midnight)),tongue,twins(bead(45,56,2,midnight))],
 ['Волшебник в лиловом колпаке','#91f1ff','#f4ac78','',pupils,grin,hood],
 ['Почтовая сова с письмом','#ffbe71','#eedfc6',twins(mark('M19 46L12 16L42 32Z','#dfb28b')),owl,mark('M42 64L58 64L50 73Z',honey,2),mark('M28 71H72V92H28Z','white',3)+mark('M29 72L50 85L71 72')+bead(50,84,5,blush)],
 ['Колба с зельем','#ffdd8e','#8af1ee','',wink,grin,mark('M37 9H63V22H37Z','#ce8752')+mark('M34 22H66V29H34Z','white',3)+bead(18,21,6,blush,2)+bead(78,13,4,blush,2),'M38 26H62V38C100 49 90 90 64 90H36C10 90 0 49 38 38Z'],
 ['Книга чар с закладкой','#71e2dd','#ae79f3','',specs,grin,mark('M19 30L28 17H80L72 30ZM24 31V81','#fff6da',3)+mark('M55 19H68V40L61 34L55 40Z','#ff5477',2),'M16 30H77L84 18V74L76 85H16Z'],
 ['Кричащий корешок','#ffb2ca','#dd9b62','',twins(mark('M24 47L40 55L24 58','none',5)),bead(50,70,10,midnight,2)+bead(50,75,5,blush),leaves,'M20 67Q8 25 50 25T80 67L85 86L65 80L55 94L40 83L25 90Z'],
 ['Свеча с золотым пламенем','#7567d7','#fff6da','',pupils,grin,mark('M50 28Q31 20 50 3Q71 22 50 28Z','#ff9439',3)+bead(50,20,5,honey)+mark('M21 32Q31 19 79 32V48Q72 53 69 37L43 39Q34 51 30 39L21 42Z',honey,3),'M21 32H79V82Q50 91 21 82Z'],
 ['Кот в полосатом шарфе','#ffd684','#8b81ba',ears,twins(bead(34,54,10,honey)+bead(34,54,4,midnight)),mark('M41 68Q47 75 50 67Q53 75 59 68'),wrap+mark('M52 27L43 34H57Z',honey,1)],
 ['Лесной эльф с диадемой','#97e9ba','#ffce9d',fins,pupils,grin,mark('M14 48Q6 10 54 13Q89 12 86 55L67 28Q40 45 14 48Z','#f9edb1')+mark('M20 24L50 35L80 23')+bead(50,34,6,'#46dea4',2)],
 ['Бородатый горный страж','#ffcb86','#ed9956','',glare,mark('M24 64Q34 82 50 68Q66 82 76 64Q82 91 50 95Q18 91 24 64Z','#a04730'),mark('M13 40Q15 9 50 9Q85 9 87 40H57L50 55L43 40Z','#83acc6')+gem+mark('M20 32H37M63 32H80')],
 ['Дух древнего дерева','#fcd27b','#b78055',twins(mark('M29 40L9 25L12 10L20 21L31 8L30 26L44 36Z','#89553b')),twins(bead(34,54,8,midnight)+bead(34,54,4,'#caff75')),grin,leaves+mark('M27 67L34 77M68 73L73 68')],
 ['Дракон с золотыми рогами','#ffabc1','#49cea5',twins(mark('M26 42Q3 30 18 5L39 35Z',honey)+mark('M21 54L3 41L8 62L20 69Z','#36987e')),glare,fang,gem+twins(bead(46,60,2,midnight))],
 ['Звёздный пилот','#847ae5','#ecf5ff',twins(mark('M20 41H7V66H20Z','#ff725a')),visor,mark('M39 76H61M44 82H56'),mark('M39 24V10H61V24L50 33Z','#ff725a',3),'M13 58V40Q13 11 50 11T87 40V61L70 86H30Z'],
 ['Инопланетный путешественник','#f979b3','#9efad4',pins,twins(mark('M20 45Q39 41 43 61Q23 64 20 45Z',midnight)+bead(29,50,3,'white')),grin,bead(50,39,4,'#6885de'),'M50 90Q6 71 14 40Q18 20 50 20T86 40Q94 69 50 90Z'],
 ['Ремонтный дроид','#81e5ff',honey,mark('M50 31V11H71')+bead(71,11,6,blush,3),bead(40,52,16,midnight)+bead(40,52,10,ice)+bead(37,49,4,'white')+bead(70,50,7,blush,3),mark('M30 74H70M38 81H62'),mark('M22 30H77L70 36H28Z','white',2),'M12 38L24 25H76L88 38V75L74 88H26L12 75Z'],
 ['Космическая рысь','#ffb573','#7062b4',jet,visor,mark('M41 72L50 78L59 72Z','#ff8ec0',2),mark('M30 24L50 37L70 24L50 13Z',ice,3)+twins(mark('M14 65L7 72M20 72L13 80'))]
 ]
 parade.forEach(([alt,sky,tone,back,eyes,lip,front,shape=round],beat)=>{
  faces.push(`<svg class="pal" viewBox="0 0 100 100" style="--tempo:${2.6+beat%6*.25}s;--lag:-${beat*.46}s" role="img" aria-label="${alt}" stroke="${midnight}" stroke-linecap="round" stroke-linejoin="round">${bead(50,51,46,sky)}<g class="palMove"><g class="palEar">${back}</g>${mark(shape,tone)}${blushes}<g class="palEyes">${eyes}</g>${lip}${front}</g></svg>`)
 })
}
fillWardrobe()

function pixelGuests(){
 const ink='#1c1926',cream='#fff4e6'
 const layer=(paint,edges)=>`<path fill="${paint}" d="${edges}"/>`
 const badge=(alt,tint,art)=>faces.push(`<svg class="pal" viewBox="0 0 40 40" role="img" aria-label="${alt}"><circle cx="20" cy="20" r="19" fill="${tint}"/><g shape-rendering="crispEdges">${art}</g></svg>`)
 const flip=art=>`<g transform="translate(40 0) scale(-1 1)">${art}</g>`
 const twice=art=>art+flip(art)
 const squint=layer(ink,'M6 17h2v-2h10v1h1v3H6zM9 13h7v1H9z')+layer('#ffeec0','M8 17h2v1H8zM15 16h2v2h-2zM12 16h1v1h-1z')
 badge('Пиксельная ухмылка','#ebd29c',
   `<g class="wryArch">${layer(ink,'M6 12v-2h2V9h6v1h4v2h-5v-1H8v1z')}</g>`+
   layer(ink,'M22 10h4V9h5v1h2v2h-3v-1h-4v1h-4z')+twice(squint)+
   layer(ink,'M12 26h1v1h7v-1h4v-1h3v-1h2v1h-1v1h-2v1h-3v1H13v1h-1zM31 22h1v2h-1v5h-1v-6h1z'))
 const calico=layer(ink,'M5 5h4v2h4v2h3v2h10V9h3V7h3V5h3v16h2v8h-2v3h-2v5H7v-5h2v-4H7v-5H5z')+
   layer('#cab9b7','M7 8h2v1h4v2h3v2h11v-2h3V9h3v13h2v6h-2v3h-2v4H9v-3h2v-5H9v-6H7z')+
   layer(cream,'M12 15h5v-2h13v3h3v6h2v5h-3v2H17v-2h-4v-5h-2z')+
   layer('#97603d','M7 7h2v2h4v2h3v2h7v1h-3v2h-3v2h-3v3h-3v5H9v-4H7zM29 12h4v6h-2v-3h-2z')+
   layer('#f4a8aa','M7 9h2v2h3v3h2v2h-2v2H9v-3H7zM30 11h2V9h1v6h-2v-2h-1z')
 const stare=layer(ink,'M13 18h2v-2h5v5h-8v-2h1zM26 18h2v-2h4v5h-6zM18 25h2v1h9v-1h1v2H19v-1h-1zM23 23h1v3h-1z')+
   layer('white','M16 17h2v2h-2zM29 17h2v2h-2z')+layer('#b66675','M22 22h4v1h-1v1h-2v-1h-1z')
 const yowl=layer(ink,'M13 17h2v-2h4v1h1v2h-7zM27 16h4v-2h2v4h-6zM16 23h2v-2h3v-1h7v1h2v2h2v7h-2v2h-3v1h-6v-1h-3v-2h-2z')+
   layer('#572e30','M18 24h2v-2h8v2h2v5h-2v2h-8v-2h-2z')+layer('#c66b67','M20 29h3v-1h4v1h1v2h-8z')+layer('#df8590','M22 18h4v1h-1v1h-2v-1h-1z')
 badge('Кот открывает рот','#ffbc80',`<g class="mewRest">${calico+stare}</g><g class="mewPop" transform="translate(0 -2)">${calico+yowl}</g>`)
 const loaf=layer('#151825','M3 21h1v-4h2v-3h3v-2h4v-2h12v2h4v3h4v5h2v9h-3v3h-5v2H12v-2H7v-2H4v-3H3z')+
   layer('#36364a','M5 20h1v-3h2v-2h3v-2h5v-1h6v2h-8v1h-3v2H9v3H7v6H5z')
 const ruff=layer('#ebe5de','M22 22h12v5h-2v2h-2v3h-2v-3h-2v-2h-2v-2h-2z')
 const tail=layer('#48465b','M9 23h3v3h3v2h10v-2h4v3h-2v1H13v-2h-2v-2H9z')+layer(cream,'M25 25h4v3h-4z')
 const head=layer('#171923','M18 7h3v1h4v2h6V8h3V6h2v9h2v6h-2v2h-3v2h-8v-1h-4v-2h-2v-9h-1z')
 const look=layer('#b3e780','M22 16h5v3h-4v-1h-1zM31 16h5v2h-1v1h-4z')+layer(ink,'M24 16h2v2h-2zM32 16h2v2h-2z')+layer(cream,'M25 22h7v-1h2v2h-2v1h-6v-1h-1zM20 20h5v1h-5z')+layer('#81788c','M28 20h3v1h-1v1h-1v-1h-1z')
 const front=`<g transform="translate(-8 0)">${ruff+head+look}</g>`
 const straight=layer('#171923','M8 24h2v-6h3v-3h12v2h4v4h2v10h-3v3H11v-3H8z')
 const profile=loaf+ruff+head+look
 const side=loaf+head+layer('#b3e780','M32 16h5v2h-2v1h-3z')+layer('#191625','M34 16h1v2h-1z')
 const back=head+loaf+tail
 const spin=[profile,straight+front,flip(profile),flip(side),flip(back),`<g transform="translate(-8 0)">${head}</g>`+straight+tail,back,side]
 badge('Кот крутится вокруг своей оси','#a2e8de',spin.map((art,step)=>`<g class="loafFrame" style="--step:${step}">${art}</g>`).join(''))
 const black=layer('#15131c','M5 16h2v-3h2v-3h2V6h2V4h2v3h2v2h9V7h4V5h3v9h-1v4h2v8h-2v5h2v4H5z')
 const ring=layer('white','M12 22h1v-1h4v1h1v4h-1v1h-4v-1h-1z')+layer('#15131c','M13 22h4v4h-4z')
 const bib=layer(cream,'M9 29h3v1h6v1h5v-1h5v1h2v1h-5v2h-2v2h-2v-2h-6v-1h-3v-2H9z')
 const wheel=Array.from({length:8},(_,slot)=>`<rect transform="rotate(${slot*45} 21 15)" x="20" y="9" width="2" height="3" opacity="${.22+slot*.11}" fill="white"/>`).join('')
 badge('Кот с индикатором загрузки','#c6c5dc',black+twice(ring)+bib+layer('#66566e','M19 27h3v1h-1v1h-1v-1h-1z')+`<g class="catBuffer">${wheel}</g>`)
 const tearFace=layer('#422d29','M8 5h4v2h3v2h3V8h8v2h2V8h3V6h4v10h-1v3h2v4h2v6h-2v3h1v5H7v-4h2v-3H6V20h2v-4h2v-2H8z')+
   layer('#b57a50','M10 7h2v2h3v2h4v-1h6v2h4v-2h3V8h1v9h-1v2h2v4h2v5H8v-7h2v-4h2v-3h-2z')+
   layer('#f4b39b','M10 9h2v2h2v3h-3v-1h-1zM30 13h2v-2h1v5h-3z')+
   layer(cream,'M8 25h5v-2h3v-3h2v-3h4v2h2v3h3v3h9v3h-2v5h1v2H9v-3h2v-3H8z')+
   layer('#493030','M17 25h4v1h-1v2h2v1h2v-1h1v2h-4v-1h-3v1h-4v-2h1v1h2v-1h1v-2h-1z')+layer('#f29798','M18 25h2v1h-2z')
 const gleam=layer('#2a2833','M10 22h1v-2h2v-1h3v2h1v4h-7z')+layer('#525063','M11 23h5v2h-5z')+layer('white','M12 20h2v2h-2zM15 22h1v1h-1z')
 const paw=layer('#63423d','M2 28h2v-3h2v-3h3v6h2v6H8v2H5v-2H3v-2H2z')+layer(cream,'M4 28h2v-2h1v-2h1v5h2v3H8v2H6v-2H4z')+layer('#dfb5ac','M5 29h3v1H5zM7 31h2v1H7z')
 badge('Кот со слезинками','#bcd9ff',tearFace+twice(gleam)+twice(layer('#23bcf5','M10 24h3v2h-3z'))+
   `<g class="catTear">${layer('#25b9f1','M28 25h2v2h1v2h-3z')+layer('white','M29 27h1v1h-1z')}</g><g class="tearPaw">${paw}</g>`)
 const ginger=layer(ink,'M6 4h3v2h4v2h12v2h4V8h4V6h2v10h-2v4h1v8h-2v3h2v6H3v-5h2v-4h2V17h2v-4H7V9H6z')+
   layer('#fffdf7','M8 7h1v1h4v2h12v2h5v-2h3v5h-2v6h1v6h-2v4h2v4H5v-2h2v-4h2V18h2v-6H9V9H8z')+
   layer('#b67242','M13 10h12v2h5v3h-2v4h-6v-2h-2v-4h-2v2h-2v1h-2v2h-2v-5h1z')+
   layer('#ff93b9','M8 8h1v2h2v2H9v-1H8zM29 14h2v-2h1v-2h1v6h-4zM15 26h3v1h-3z')+
   layer(ink,'M10 27h1v1h2v1h3v-2h1v2h5v-1h2v1h-1v1h-9v-1h-3v-1h-1zM8 32h4v1H8zM12 33h2v2h-2z')
 const cool=layer('#100f1a','M4 18h4v1h7v1h5v-1h12v3h-2v2h-2v2h-7v-1h-2v-2h-3v1h-2v1H8v-1H6v-2H4z')+
   layer('#484865','M7 20h3v1H8v1H7zM22 20h4v1h-3v1h-1z')
 const push=layer(ink,'M26 34v-6h2v-3h-1v-3h2v-2h3v1h2v2h2v3h2v8z')+layer('#fffdf7','M28 34v-5h2v-4h-2v-2h2v-1h2v1h2v3h2v8z')+layer(ink,'M30 24h1v2h2v1h-3z')
 badge('Кот поправляет очки','#ffd770',ginger+`<g class="shadyLens">${cool}</g><g class="shadyPaw">${push}</g>`)
}
pixelGuests()

function revealMask(){
 const shelf=document.querySelector('.faces')
 const tile=shelf?.querySelector('.on')
 if(!tile)return
 const gap=tile.offsetTop-shelf.scrollTop
 if(gap<0||gap+tile.offsetHeight>shelf.clientHeight)shelf.scrollTop=tile.offsetTop-(shelf.clientHeight-tile.offsetHeight)/2
}
function pickMask(index){
 face=index
 $('palView').innerHTML=faces[face]
 document.querySelectorAll('.faces button').forEach((el,i)=>{el.classList.toggle('on',i===face);el.setAttribute('aria-pressed',String(i===face))})
 revealMask()
}
function animateFaces(enabled){
 document.documentElement.classList.toggle('lively',enabled)
}
animateFaces(localStorage.faceMotion==null?!matchMedia('(prefers-reduced-motion: reduce)').matches:localStorage.faceMotion==='yes')
function motionButton(){
 const on=document.documentElement.classList.contains('lively')
 return `<button type="button" class="ghost" aria-pressed="${on}" onclick="toggleFaces(this)">Анимация аватарок · ${on?'вкл':'выкл'}</button>`
}
function toggleFaces(button){
 const on=!document.documentElement.classList.contains('lively')
 localStorage.faceMotion=on?'yes':'no'
 animateFaces(on)
 button.outerHTML=motionButton()
}
function dressingRoom(){
 return `<div class="dressing"><div id="palView">${faces[face]}</div><button type="button" class="ghost" onclick="pickMask((face+1+Math.floor(Math.random()*(faces.length-1)))%faces.length)">🎲 Случайная аватарка</button></div><div class="faces" role="group" aria-label="Выберите аватарку">${faces.map((art,i)=>`<button type="button" aria-pressed="${i===face}" class="${i===face?'on':''}" onclick="pickMask(${i})">${art}</button>`).join('')}</div>${motionButton()}`
}
const closet=document.createElement('style')
closet.textContent=`
.pal{display:inline-block;width:38px;height:38px;vertical-align:middle;overflow:visible}
.pill .pal{width:34px;height:34px}.pill i:has(.pal){display:flex}.rank .pal{width:44px;height:44px}
.dressing{display:flex;align-items:center;justify-content:space-between;text-align:left;width:100%;gap:8px;border-radius:20px;background:linear-gradient(125deg,#ede9ff,#ffedcc);padding:6px 12px}
.dressing .pal{width:clamp(54px,17vw,88px);height:auto}.dressing button.ghost{padding:9px;font-size:13px}
#enterParty:disabled{background:#d6d6df;color:#58586b;border-color:#aaaaba;box-shadow:none;opacity:1;cursor:not-allowed}
.faces{position:relative;max-height:clamp(170px,37dvh,345px);overflow-y:auto;padding:3px 4px 8px;align-content:start}
.faces button{min-width:0;padding:1px;display:grid;place-items:center;aspect-ratio:1}.faces .pal{width:100%;height:auto}.faces .on{background:#ffdf56;box-shadow:0 3px #241d43}
.palEyes,.palMove,.palEar{transform-origin:50px 52px}
.mewPop,.loafFrame:not(:first-child){opacity:0}
@keyframes pawLift{0%,55%,85%,100%{transform:none}65%,75%{transform:translateY(-2px)}}
@keyframes tearDrop{0%,25%{opacity:0;transform:none}30%,55%{opacity:1}78%,100%{opacity:0;transform:translateY(6px)}}
@keyframes nudgeLens{0%,55%,100%{transform:none}62%,75%{transform:translateY(-2px)}}
@keyframes nudgePaw{0%,44%,92%,100%{transform:translate(1px,4px)}54%{transform:none}62%,75%{transform:translateY(-2px)}}
@keyframes slyLook{0%,55%,85%,100%{transform:none}65%,75%{transform:translateY(-2px)}}
@keyframes catChatter{0%,32%,47%,60%,100%{opacity:0}22%,39%,54%{opacity:1}}
@keyframes catQuiet{0%,32%,47%,60%,100%{opacity:1}22%,39%,54%{opacity:0}}
@keyframes loafTurn{0%{opacity:1}3.125%,100%{opacity:0}}
@keyframes loafPause{0%,100%{opacity:1}3.125%{opacity:0}25%{opacity:1}}
@keyframes catThink{to{transform:rotate(360deg)}}
html.lively .shadyLens{animation:nudgeLens 3.6s steps(2) infinite!important}
html.lively .shadyPaw{animation:nudgePaw 3.6s steps(4) infinite!important}
html.lively .catTear{animation:tearDrop 2.8s steps(5) infinite!important}
html.lively .tearPaw{animation:pawLift 3s steps(2) infinite!important}
html.lively .wryArch{animation:slyLook 3.8s steps(2) infinite!important}
html.lively .mewRest{animation:catQuiet 2.6s step-end infinite!important}
html.lively .mewPop{animation:catChatter 2.6s step-end infinite!important}
html.lively .loafFrame:first-child{animation:loafPause 4s step-end infinite!important}
html.lively .loafFrame:not(:first-child){animation:loafTurn 4s step-end calc(var(--step)*.125s) infinite!important}
html.lively .catBuffer{transform-origin:21px 15px;animation:catThink 1s steps(8) infinite!important}
html.lively .googly{animation:googly var(--tempo) var(--lag) infinite!important}
html.lively .palEyes{animation:palBlink var(--tempo) var(--lag) infinite!important}
html.lively .palMove{animation:palDance var(--tempo) var(--lag) ease-in-out infinite!important}
html.lively .palEar{animation:palEars var(--tempo) var(--lag) ease-in-out infinite!important}
html.lively #palView .pal{animation:palPop .4s both!important}
@keyframes googly{0%,40%,100%{transform:translateX(-3px)}46%,80%{transform:translateX(3px)}}
@keyframes palDance{0%,100%{transform:translateY(2px) rotate(-5deg)}50%{transform:translateY(-4px) rotate(5deg)}}
@keyframes palBlink{0%,73%,79%,100%{transform:scaleY(1)}76%{transform:scaleY(.06)}}
@keyframes palEars{0%,22%,34%,100%{transform:none}26%{transform:scale(1.09,.92)}30%{transform:scale(.97,1.05)}}
@keyframes palPop{0%{transform:scale(.45) rotate(-13deg)}70%{transform:scale(1.12)}}
`
document.head.append(closet)
