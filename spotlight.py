from time import monotonic
from songwords import song_parts,fits
from random import choice,sample,shuffle
from collections import Counter
from itertools import product
from secrets import token_hex
from jukebox import turntable,neighbours,liner_notes,albums,tunes,library,records
from masks import _costumes
from words import deal

spotlight={
 'nominate':('👉','Голосуй за своих',2,'#ffb6cf','Кто проспит собственную свадьбу? Тайно выберите, кому подходит ситуация. Можно выбрать себя. Каждый голос приносит выбранному игроку 10 очков.'),
 'familiar':('💞','Знаешь меня?',2,'#c7beff','Каждый по очереди отвечает на один вопрос. Остальные одновременно предсказывают ответ. За совпадение +100, герою +10 за каждого угадавшего.'),
 'jukebox':('🎧','Узнай трек на слух',1,'#90e4fe','Послушайте отрывок на ПК и выберите ответ на телефоне. В сложном режиме впишите ответ без подсказок.'),
 'likeness':('🖼️','Портрет соседа',3,'#ffdb85','Каждый рисует тайно назначенного участника без подписей. Все, кроме художника, угадывают, кто на портрете. Угадавшему +50, художнику +25 за каждое попадание.'),
 'squiggle':('🖌️','Дорисуй',2,'#96edc5','У всех одинаковое начало. Превратите его во что угодно, затем выберите лучшую работу. За голос +50. Вдвоём можно голосовать за себя.')
}
from afterhours import friends,spicy,extra_shelf,stock
mixed='Все категории'
party_lines={
 'Друзья':'отправит голосовое на восемь минут|потеряется по дороге на собственную вечеринку|организует встречу через десять лет|споёт в караоке за всех|спасёт неловкую паузу анекдотом|познакомится со всеми соседями за вечер|принесёт настолку с правилами на сто страниц|уснёт первым на киноночи|выйдет за хлебом и вернётся с котом|последним уйдёт с танцпола|запомнит дни рождения всей компании|составит мемы про эту вечеринку|напишет «я у подъезда» из душа|соберёт всех на спонтанную поездку|случайно запустит новый тренд|откроет кафе вместе с друзьями',
 'Приключения':'сумеет выжить на необитаемом острове|разведёт костёр под дождём|уговорит пилота показать кабину|найдёт клад в первый день отпуска|забудет паспорт в такси|закажет самое странное блюдо в меню|поедет за северным сиянием в тапочках|привезёт чемодан сувениров|изучит новый язык за лето|перепутает поезда и прекрасно проведёт время|устроит фотосессию на краю вулкана|проспит остановку в другой стране',
 'Работа':'станет директором после первой планёрки|забудет выключить микрофон на созвоне|придумает стартап за обедом|устроит отпуск вместо совещания|сделает презентацию из одних мемов|откроет приют для офисных растений|ответит на письмо через год|придёт на работу в выходной|заведёт десять будильников и проспит|попросит прибавку в первый день|приручит офисный принтер|переведёт весь офис на четырёхдневку',
 'Абсурд':'продаст холодильник пингвину|поспорит с навигатором и выиграет|согласится стать питомцем инопланетян|случайно вызовет дух шаурмы|приручит зомби и научит его готовить|первым начнёт брать аренду с домового|станет министром пельменей|откроет спа для картошки|будет судиться с гороскопом|пойдёт на свидание с голосовым помощником|поменяет суперсилу на безлимитную пиццу|победит дракона силой занудства|выиграет чемпионат по драматичным вздохам|перейдёт на тёмную сторону за печенье',
 spicy:'утром обнаружит у себя чужую рубашку|назначит два свидания на один вечер|первым предложит сыграть в покер на раздевание|отправит пикантное сообщение в рабочий чат|зафлиртует с барменом ради бесплатного коктейля|проснётся после вечеринки в другом городе|тайно вернётся к бывшим|на спор поцелуется с незнакомцем|устроит свидание в отеле под вымышленным именем|перепутает имя партнёра на свидании|купит наручники и потеряет ключ|признается в симпатии после третьего коктейля'
}
profiles={
 'Привычки':"""Что я делаю после будильника?|Встаю|Ещё пять минут|Открываю чат|Ищу кофе
Моё идеальное утро?|В тишине|Под музыку|С пробежки|Ближе к обеду
Что я всегда забываю?|Ключи|Имена|Пароли|Ничего
Что первым исчезнет с моей тарелки?|Мясо|Гарнир|Овощи|Десерт
Как я выбираю фильм?|По актёрам|По отзывам|По обложке|Пусть решат другие
Как я отвечаю в чате?|Голосовым|Стикером|Целым романом|Молча читаю
Что у меня в наушниках?|Музыка|Подкаст|Книга|Тишина
Что я обычно беру в кино?|Попкорн|Начос|Напиток|Ничего
Когда я собираю чемодан?|За неделю|Накануне|Утром|Когда такси приехало
Как я справляюсь со стрессом?|Сплю|Ем|Гуляю|Выговорюсь
Какой подарок меня обрадует?|Впечатление|Гаджет|Деньги|Что-то ручной работы
Какая у меня суперсила дома?|Готовить|Чинить|Убирать|Уютно лежать""",
 'Мечты':"""Куда я отправлюсь на год?|Япония|Италия|Бразилия|Исландия
Какую способность выберу?|Телепорт|Чтение мыслей|Полёт|Остановка времени
Что куплю после выигрыша?|Дом|Машину|Путешествие|Свой бизнес
В каком кино сыграю?|Ужасы|Комедия|Детектив|Фантастика
Кем я хочу быть в другой жизни?|Артистом|Учёным|Пилотом|Котом
Что хочу научиться делать за секунду?|Играть на гитаре|Танцевать|Говорить на всех языках|Рисовать
Где мой идеальный дом?|В горах|У океана|В мегаполисе|В лесу
Какой питомец мне нужен?|Кот|Пёс|Попугай|Дракон
Какое дело я открою?|Кофейню|Студию игр|Отель|Книжный магазин
Что я выберу на выходные?|Палатку|Спа|Концерт|Игровой марафон
Какой транспорт будущего мне по душе?|Летающая машина|Личный портал|Реактивный ранец|Подводная капсула
В какую эпоху я загляну?|Античность|Средневековье|80-е|Далёкое будущее""",
 'Друзья':"""Моя роль на вечеринке?|Диджей|Фотограф|Повар|Главный зритель
Что важнее в дружбе?|Честность|Юмор|Поддержка|Общие интересы
Какой сюрприз я оценю?|Тайная вечеринка|Билеты|Поездка|Вечер вдвоём
Если все опаздывают, что я делаю?|Звоню|Заказываю еду|Гуляю|Сам ещё дома
Какую игру я предложу?|Рисовалку|Квиз|Мафию|Карты
Куда я позову друзей?|В парк|В боулинг|Домой|В кафе
Что возьму на пикник?|Мяч|Колонку|Угощения|Плед
Как я спасу скучный вечер?|Караоке|Истории|Конкурс|Предложу лечь спать
Какой я попутчик?|Планировщик|Искатель приключений|Соня|Экскурсовод
Что я сделаю при встрече спустя год?|Обниму|Пошучу|Расплачусь|Предложу поесть
Что друзья чаще просят у меня?|Совет|Помощь с техникой|Рецепт|Мем
Мой стиль караоке?|Дуэт|Только припев|Соло со спецэффектами|Хлопаю другим""",
 spicy:"""Как я флиртую на вечеринке?|Взглядом|Шутками|Говорю прямо|Делаю вид, что занят
Что выберу на ночном свидании?|Коктейли|Танцы|Номер в отеле|Прогулку до утра
Что хуже утром после бара?|Проверить чат|Посмотреть расходы|Увидеть фото|Вспомнить караоке
Сообщение от бывших в два ночи. Моя реакция?|Игнор|Отвечу|Покажу друзьям|Заблокирую
Что заставит меня сбежать со свидания?|Разговор о бывших|Флирт с официантом|Хвастовство|Звонок супругу
Что для меня важнее в романтике?|Страсть|Нежность|Юмор|Спонтанность
Что я выберу для двоих?|Массаж|Ванна со свечами|Завтрак в постель|Медленный танец
Как я отнесусь к поцелую на первом свидании?|За|Против|По ситуации|Жду инициативы
Какой бар мне ближе?|Караоке|Тихий винный|Шумный паб|Секретный коктейльный
Курортный роман для меня — это…|Приключение|Начало отношений|Лишняя драма|Сюжет кино"""
}
styles={'Классика':'Как в жизни|Рисунок одной линией|Смешная карикатура|Портрет на монете|Ретро-плакат|Семейное фото','Фантазия':'Пират|Волшебник|Покоритель космоса|Супергерой|Повелитель драконов|Рыцарь','Абсурд':'На пачке пельменей|В теле кота|После ста чашек кофе|Король картошки|За рулём НЛО|На обложке журнала для енотов'}
doodles=['Петли','Геометрия','Символы']
late_words='Похмелье|Свидание в отеле|Стриптиз|Коктейль|Засос|Шампанское|Наручники|Поцелуй в лифте|Барная стойка|Холостяцкая вечеринка|Танец на баре|Курортный роман|Виски со льдом|Флирт|Бывшие|Ночной клуб|Бутылка вина|Игра на раздевание|Ревность|Пьяное караоке'
word_sets={**_costumes,spicy:late_words}

themes={
 'Отпуск':'в аэропорту|на пляже|в поезде|на экскурсии|в палатке|в отеле|на яхте|на вокзале|в пустыне|в аквапарке|в походе|на необитаемом острове',
 'Вечеринка':'на танцполе|в караоке|на пикнике|в гостях|на свадьбе|на концерте|на кухне|в такси|за настолкой|на маскараде|за праздничным столом|в очереди за пиццей',
 'Фантастика':'на Марсе|на Луне|в машине времени|на летающей тарелке|на дне океана|в параллельной вселенной|в школе магии|в логове дракона|на космодроме|в замке вампира|на орбите|в городе роботов',
 spicy:'в ночном клубе|на вечеринке для взрослых|в баре после полуночи|в казино|на свидании вслепую|в номере для молодожёнов|на мальчишнике|на девичнике|в винном погребе|на вечеринке бывших|на эротической фотосессии|наутро после бурной ночи'
}
stock(party_lines,profiles,word_sets,themes)
late_words=word_sets[spicy]
framing={
 'meme':['Моё лицо {}','Когда все уже {}','Мама узнала, что я {}'],
 'quip':['Худшая фраза {}','Самое нелепое правило {}','Объявление, которое никто не ожидал услышать {}'],
 'beast':['Кто станет легендой {}?','Кто устроит хаос {}?','Кто спасёт всех {}?'],
 'tee':['Талисман {}','Мой двойник {}','Скрытая угроза {}'],
 'fakeart':['Ленивец {}','Танцующий пельмень {}','Кот в короне {}','Влюблённый робот {}','Супергерой в тапках {}'],
 'quote':['Что вы забыли {}?','Кого вы бы не хотели встретить {}?','Что вы крикнете {}?'],
 'pitch':['Потерялся телефон {}','Нечего есть {}','Невозможно уснуть {}']
}
places={'Город':'Метро|Супермаркет|Стадион|Аптека|Такси|Театр|Почта|Парк|Ресторан|Поликлиника|Банк|Музей','Отдых':'Пляж|Горы|Отель|Санаторий|Кемпинг|Бассейн|Зоопарк|Круизный лайнер|Аквапарк|Кинотеатр|Каток|Лес'}
duos={
 'Еда':'Пельмени,Вареники|Кефир,Йогурт|Блин,Оладья|Сыр,Творог|Креветка,Краб|Вишня,Черешня|Кетчуп,Аджика|Мандарин,Апельсин|Торт,Пирог|Щи,Борщ|Пончик,Бублик|Чай,Кофе',
 'Путешествия':'Остров,Полуостров|Поезд,Электричка|Палатка,Шалаш|Санаторий,Отель|Билет,Посадочный талон|Море,Океан|Парк,Сквер|Поход,Экскурсия|Река,Канал|Рюкзак,Чемодан|Бассейн,Аквапарк|Виза,Паспорт',
 'Животные':'Волк,Собака|Кошка,Рысь|Крокодил,Аллигатор|Кит,Дельфин|Ворона,Сорока|Оса,Пчела|Гепард,Леопард|Кролик,Заяц|Бобр,Выдра|Гусь,Утка|Сова,Филин|Коза,Овца'
}
shortlist={'comic':themes,'percent':party_lines,'tribe':profiles,'near':duos,'crew':duos,'nominate':party_lines,'familiar':profiles,'jukebox':[*albums,library],'likeness':styles,'squiggle':doodles,'spy':places,**dict.fromkeys(framing,themes),**dict.fromkeys(('gesture','phone','stage','mime'),word_sets)}
def catalogue(adult,pals=False):
 return {mode:[mixed,*[name for name in labels if name not in (friends,spicy) or name==(spicy if adult else friends if pals else None)]] for mode,labels in shortlist.items()}

def current(settings):
 theme=settings['flavours'].get(settings['mode'],mixed)
 return theme if theme not in (friends,spicy) or theme==extra_shelf(settings) else mixed

def themed_hand(settings):
 pack=word_sets.get(current(settings))
 hand=sample(pack.split('|'),4) if pack else deal(settings['hard'])
 tier=extra_shelf(settings)
 if tier and current(settings)!=tier:hand[-1]=choice(word_sets[tier].split('|'));shuffle(hand)
 return hand

def extra_deck(settings):
 mode=settings['mode']
 tier=extra_shelf(settings)
 if tier and current(settings)!=tier and tier in shortlist.get(mode,[]):
  return supplied(dict(settings,flavours={mode:tier}),{}).get(mode,[])
 return []

def supplied(settings,custom):
 tag=settings['mode']
 label=current(settings)
 if label==mixed:return custom
 if tag=='percent':pack=['Верите, что кто-нибудь из нас '+part+'?' for part in party_lines[label].split('|')]
 elif tag=='tribe':pack=[line.replace(',',' ').replace('|',',') for line in profiles[label].splitlines()]
 elif tag=='near':pack=duos[label].split('|')
 elif tag=='crew':
  links=duos[label].split('|')
  return {**custom,'crew':['Дайте подсказку к слову «'+pair.replace(',','»,Дайте подсказку к слову «')+'»' for pair in links],'crewArt':links}
 elif tag in framing:
  pack=[frame.format(place) for frame,place in product(framing[tag],themes[label].split('|'))]
 elif tag=='spy':pack=places[label].split('|')
 elif tag=='mime':pack=['Покажите без слов · '+w for w in word_sets[label].split('|')]
 else:return custom
 return {**custom,tag:pack}

def variants(source,label):
 return [part for key,text in source.items() if key==label or label==mixed and key not in (spicy,friends) for part in text.splitlines()]

class Spotlight:
 def _fresh(s,pool):
  if not s.turn or not s.stackline:
   s.stackline=sample(pool,len(pool))
   if s.turn and len(pool)>1 and s.stackline[-1]==s.lastPrompt:s.stackline.reverse()
  s.lastPrompt=s.stackline[-1]
  return s.stackline.pop()
 def spotlight_topic(s):
  return (extra_shelf(s.prefs) if s.turn%3==0 else None) or current(s.prefs)
 def _party_pick(s,topics):
  label=s.spotlight_topic()
  if not s.turn:s.trays={}
  if not s.trays.get(label):
   pool=variants(topics,label)
   if topics is party_lines:pool=[w for block in pool for w in block.split('|')]
   s.trays[label]=sample(pool,len(pool))
   if s.turn and s.trays[label][-1]==getattr(s,'lastPrompt',None):s.trays[label].reverse()
  s.lastPrompt=s.trays[label].pop()
  return s.lastPrompt
 def nominate(s):
  question='Кто из нас '+s._party_pick(party_lines)+'?'
  names=list(map(s.nick,s.order))
  ballots=yield from s.scene('choose',question,'Можно выбрать себя. Голосование анонимное.',picks=names,faces=True)
  result=Counter(ballots.values())
  for i,amount in result.items():
   s.pay(s.order[i],amount*10)
  for k in ballots:s.stats[k]['votes']+=1
  yield from s.recap(question,'Каждый голос приносит 10 очков.',bars=[dict(name=names[i],total=result[i]) for i in sorted(range(s.size),key=lambda i:-result[i])])
 def familiar(s):
  star=s.order[0]
  query,*picks=s._party_pick(profiles).split('|')
  name=s.nick(star)
  answers=yield from s.scene('choose',query,'Как ответит '+name+'?',picks=picks,private={star:dict(note='Вы в центре внимания! Выберите свой ответ. Остальные попробуют его угадать.')},seconds=0,manual=True)
  if star not in answers:
   yield from s.recap('Ход пропущен',name+' не ответил')
   return
  correct=answers[star]
  matches=[k for k,v in answers.items() if k!=star and v==correct]
  for k in matches:s.pay(k,100)
  s.pay(star,10*len(matches))
  yield from s.recap(name+' · '+picks[correct],query,bars=[dict(name=p,total=sum(v==i and k!=star for k,v in answers.items())) for i,p in enumerate(picks)])
 def likeness(s):
  label=current(s.prefs)
  style=s._fresh([word for block in variants(styles,label) for word in block.split('|')])
  models={k:s.order[i-1-s.turn%(s.size-1)] for i,k in enumerate(s.order)}
  drawings=yield from s.scene('sketch','Портрет соседа',style+' · без подписей и инициалов',private={k:dict(secret='Нарисуйте · '+s.nick(v)) for k,v in models.items()})
  for index,artist in enumerate(sample(list(drawings),len(drawings)),1):
   person=models[artist]
   image=drawings[artist][0]
   votes=yield from s.scene('choose',f'Кто на портрете? · {index} из {len(drawings)}','Художник пропускает голосование.',image=image,who=[k for k in s.order if k!=artist],picks=list(map(s.nick,s.order)),faces=True)
   winners=[k for k,i in votes.items() if s.order[i]==person]
   for k in winners:s.pay(k,50)
   s.pay(artist,len(winners)*25)
   yield from s.scene('reveal',s.nick(person),'Автор · '+s.nick(artist)+'　Угадали · '+(', '.join(map(s.nick,winners)) or 'никто'),image=image,seconds=5)
  yield from s.recap('Портретная галерея','Угадавшим +50, художнику +25 за каждое попадание.',tiles=[dict(pic=v[0],author=s.nick(models[k]),sub='Автор · '+s.nick(k)) for k,v in drawings.items()])
 def squiggle(s):
  label=current(s.prefs)
  seed=s._fresh([i for i in range(24) if label==mixed or doodles[i//8]==label])
  sketches=yield from s.scene('sketch','Дорисуй','Начальные линии одинаковы для всех. Добавьте свою идею!',seed=seed,caption='Название работы (по желанию)')
  deck=sample(list(sketches),len(sketches))
  tiles=[dict(pic=sketches[k][0],text=sketches[k][1]) for k in deck]
  if not deck:
   yield from s.recap('Нет готовых работ')
   return
  ballots=yield from s.scene('choose','Чья идея интереснее?','Вдвоём можно выбрать себя.' if s.size==2 else 'За свою работу голосовать нельзя.',tiles=tiles,picks=['№ '+str(i+1) for i in range(len(deck))],private={k:dict(blocked=[i]) for i,k in enumerate(deck) if s.size>2},who=[k for k in s.order if s.size==2 or len(deck)>1 or k not in deck])
  for k in ballots:s.stats[k]['votes']+=1
  count=Counter(ballots.values())
  for i,k in enumerate(deck):
   s.pay(k,count[i]*50)
   tiles[i].update(author=s.nick(k),stars=count[i])
  yield from s.recap('Выставка работ','За каждый голос +50.',tiles=sorted(tiles,key=lambda v:-v['stars']),seed=seed)
 def jukebox(s):
  label=current(s.prefs)
  if not s.turn:
   s.records=records(s.prefs) if label==library else {}
   s.sleeves=liner_notes() if label==library else {}
   s.spins=iter(())
  pool=list(s.records) if label==library else list(albums.get(label,tunes))
  manual=s.prefs['songInput']
  if not pool or not manual and len(pool)<4:
   yield from s.recap('Мало записей','Добавьте минимум четыре песни с разными названиями в папку «Музыка».')
   return
  if label==library:
   hit=next(s.spins,None)
   if hit is None:
    s.spins=turntable(pool)
    hit=next(s.spins)
  else:hit=s._fresh(pool)
  if manual:s.keynotes=song_parts(hit)
  s.trackfile=s.records.get(hit)
  s.composition=hit
  clip=token_hex(12)
  yield from s.scene('wait','Слушайте внимательно','Ведущий запускает фрагмент на ПК.',seconds=0,manual=True,clip=clip,localSong=bool(s.trackfile))
  if getattr(s,'missed',False):
   s.missed=False
   yield from s.recap('Запись пропущена')
   return
  if manual:
   yield from s.music_quiz(clip)
   return
  menu=[hit]+neighbours(hit,pool,s.sleeves)
  shuffle(menu)
  answers=yield from s.scene('choose','Что звучит?','Выберите название на телефоне.',picks=menu,clip=clip,localSong=bool(s.trackfile))
  for k,i in answers.items():
   if menu[i]==hit:s.pay(k,100)
  yield from s.recap('♫ '+hit,'Правильный ответ приносит 100 очков.',bars=[dict(name=p,total=list(answers.values()).count(i)) for i,p in enumerate(menu)])


 def music_quiz(s,clip):
  s.marks={}
  duet='singer' in s.keynotes
  rules='По 50 за исполнителя и название.' if duet else '100 за название.'
  yield from s.scene('nameSong','Что звучит?',rules+('' if s.prefs.get('untimed') else ' До 50 за скорость полного ответа.'),clip=clip,duet=duet,localSong=bool(s.trackfile))
  totals=Counter(mark for slip in s.marks.values() for mark in slip)
  labels={'singer':'Исполнитель','song':'Название'}
  yield from s.recap('♫ '+s.composition,rules+('' if s.prefs.get('untimed') else ' Бонус за скорость включён в итог.'),bars=[dict(name=labels[mark],total=totals[mark]) for mark in labels if mark in s.keynotes])
 def check_song(s,key,data):
  if key in s.done:return
  marks=s.marks.setdefault(key,{})
  before=len(marks)
  for part,forms in s.keynotes.items():
   guess=data.get(part)
   if part not in marks and isinstance(guess,str) and fits(guess[:150],forms):
    marks[part]=100//len(s.keynotes)
    s.pay(key,marks[part])
  if len(marks)==len(s.keynotes):
   premium=max(0,min(50,round(50*(s.deadline-monotonic())/s.prefs['write'])))
   s.pay(key,premium)
   marks['speed']=premium
   s.done.add(key)
  elif data.get('passSong') is True:s.done.add(key)
  elif before==len(marks):return 'Пока нет. Попробуйте ещё раз!'
  if s.done==s.active:s.cue()
