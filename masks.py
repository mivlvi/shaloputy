from random import choice
from answers import folded,scene as guessed

mask_show=('🎭','Кто я?',2,'#ffd77e','На телефоне видны чужие карточки. Задайте вопрос вслух или напишите его. Для разгадки выберите «Я знаю!». Друзья голосуют, затем ход переходит по кругу. За разгадку с первого хода 100 очков, за каждый лишний ход на 5 меньше.')
_costumes={
 'Мемы':'Шлёпа|Кот за салатом|Нян Кэт|Доге|Грустный Киану|Чимс|Пепе|Мистер Исключительный|Гигачад|Троллфейс|Гарольд, скрывающий боль|Ждун|Странный Эл|Кот Бонго|Упоротый лис|Девочка на фоне пожара|Наташа, мы всё уронили|Невозмутимая капибара|Поп Кэт|Лягушонок Кермит|Кот Максвелл|Дрейк|Рик Эстли|Собака в горящей комнате',
 'Знаменитости':'Юрий Гагарин|Леонардо Ди Каприо|Мэрилин Монро|Майкл Джексон|Сергей Жуков|Джеки Чан|Лионель Месси|Леди Гага|Фредди Меркьюри|Сергей Бурунов|Александр Пушкин|Тейлор Свифт|Киану Ривз|Альберт Эйнштейн|Ольга Бузова|Джим Керри|Криштиану Роналду|Билли Айлиш|Квентин Тарантино|Илон Маск|Чарли Чаплин|Алла Пугачёва|Уилл Смит|Адель',
 'Кино':'Гарри Поттер|Гермиона|Дарт Вейдер|Шерлок Холмс|Джек Воробей|Терминатор|Шрек|Фродо|Гэндальф|Голлум|Марти Макфлай|Рокки Бальбоа|Джеймс Бонд|Индиана Джонс|Мэри Поппинс|Нео|Джокер|Бэтмен|Человек-паук|Чебурашка|Шурик|Дэдпул|Уэнсдей|Халк|Железный человек|Йода|Джек из «Титаника»|Кот в сапогах',
 'Аниме':'Наруто|Итачи|Какаши|Саске|Сакура|Луффи|Зоро|Нами|Санджи|Сайтама|Гоку|Пикачу|Эш Кетчум|Рюк|Лайт Ягами|Тоторо|Хаул|Тихиро|Аня Форджер|Микаса|Эрен Йегер|Сейлор Мун|Леви|Ичиго|Годжо|Нэдзуко|Тандзиро|Безликий',
 'Животные':'Енот|Капибара|Жираф|Носорог|Пингвин|Акула|Голубь|Шиншилла|Морж|Медуза|Жаба|Панда|Крокодил|Киви|Лама|Страус|Осьминог|Сова|Летучая мышь|Кот|Бегемот|Верблюд|Слон|Утконос|Комар|Кенгуру|Хомяк|Ленивец|Дельфин|Кобра|Лиса|Бобр|Павлин|Пчела|Сурикат|Попугай',
 'Профессии':'Детектив|Пожарный|Бариста|Стюардесса|Актёр|Блогер|Стоматолог|Космонавт|Программист|Пират|Повар|Ветеринар|Таксист|Каскадёр|Клоун|Фотограф|Архитектор|Диджей|Курьер|Парикмахер|Дирижёр|Учитель|Тренер|Кондитер|Звукорежиссёр|Переводчик|Фокусник|Лётчик|Массажист|Официант',
 'Предметы':'Тостер|Унитаз|Фен|Подушка|Холодильник|Половник|Зонт|Скейтборд|Гитара|Скакалка|Будильник|Чайник|Чемодан|Зубная щётка|Гантель|Пульт|Робот-пылесос|Самокат|Клавиатура|Сковорода|Штопор|Кактус|Термос|Зеркало|Носок|Барабан|Наушники|Лампочка|Микроволновка|Калькулятор',
 'Абсурд':'Пельмень с мечтой|Дракон-веган|Кот в ипотеке|Тревожный огурец|Последний процент зарядки|Злой будильник|Сосед с перфоратором|Вампир на пляже|Уставший супергерой|Сыр с амнезией|Пират в отпуске|Говорящий холодильник|Чайка с картошкой фри|Понедельник утром|Одинокий левый носок|Грустный клоун|Помидор-ниндзя|Таракан в спортзале|Дед Мороз в июле|Невидимый директор|Привидение на диете|Космическая шаурма|Зомби на собеседовании|Очень бодрый ленивец'
}
mask_topics=['Всё подряд',*_costumes,'Свои карточки']

class Masquerade:
 def mark_mask(s,key,data,line):
  if key in s.done:return
  action=s.stagecard['action']
  button=data.get('vote')
  if action=='inscribe':
   if not folded(line) or len(line)>42:return 'Введите название до 42 символов'
   if folded(line) in map(folded,s.moves.values()):return 'Такая карточка уже есть, придумайте другую'
   entry=line
  elif action=='interview':
   if type(button)!=int or button not in (0,1,2):return
   if button==2 and not data.get('passTurn'):return
   entry=(button,line)
  else:
   if type(button)!=int or button not in range(3 if action=='jury' else 1):return
   entry=button
  s.moves[key]=entry
  s.done.add(key)
  if s.done==s.active:s.cue()

 def _cast_masks(s,topic):
  gifts={}
  if topic==mask_topics[-1]:
   receivers={k:s.order[i-1] for i,k in enumerate(s.order)}
   gifts=yield from s.scene('inscribe','Придумайте карточку','Не называйте карточку вслух.',seconds=0,private={k:dict(forName=s.nick(v)) for k,v in receivers.items()})
   gifts={receivers[k]:word for k,word in gifts.items()}
  from spotlight import word_sets,extra_shelf
  tier=extra_shelf(s.prefs)
  if tier and topic==tier:
   bag=word_sets[tier].split('|')
  else:bag=list(dict.fromkeys(_costumes.get(topic,'|'.join(_costumes.values())).split('|')))
  used=set(map(folded,gifts.values()))
  bonus=[]
  if tier and topic not in (tier,mask_topics[-1]):
   bonus=word_sets[tier].split('|')
  for i,k in enumerate(s.order):
   if k in gifts:continue
   pool=bonus if bonus and i%3==0 else bag
   free=[word for word in pool if folded(word) not in used]
   gifts[k]=choice([word for word in free if word not in s.seen] or free)
   used.add(folded(gifts[k]))
   s.seen.add(gifts[k])
  return gifts

 def masks(s):
  topic=s.prefs['maskTopic']
  labels=yield from s._cast_masks(topic)
  if s.prefs['forehead']:
   yield from s.scene('lift','Телефон ко лбу','Нажмите «Готово» и поверните экран к друзьям. Опустите телефон, когда они скажут.',seconds=0)
   yield from s.scene('brace','Поднимите телефоны','Экраном к друзьям! Через 5 секунд откроются карточки.',seconds=5,timed=True)
   yield from s.scene('flash','Запоминайте чужие карточки','Скажите друзьям опустить телефоны после исчезновения карточек.',private={k:dict(flash=word) for k,word in labels.items()},seconds=7,timed=True)
  turns=dict.fromkeys(s.order,0)
  history={k:[] for k in s.order}
  solved=set()
  cap=s.prefs['maskCap']
  for lap in range(cap):
   for actor in s.order:
    if actor in solved:continue
    turns[actor]+=1
    people=[dict(name=s.nick(k),turns=turns[k],won=k in solved) for k in s.order]
    private={k:dict(neighbours=[dict(name=s.nick(v),word=labels[v]) for v in s.order if v!=k],hint=labels[actor] if k!=actor else '') for k in s.order}
    details=dict(actor=s.nick(actor),attempt=turns[actor],cap=cap,history=history[actor],people=people)
    prompt=yield from s.scene('interview','Ходит '+s.nick(actor),'Задайте вопрос или назовите ответ.',who=[actor],seconds=0,private=private,**details)
    mode,line=prompt.get(actor,(2,''))
    guessed_it=False
    tally=[]
    statement=line or ('Вопрос вслух','Версия вслух','Пропуск')[mode]
    if mode==2:outcome='Ход пропущен'
    elif mode==1 and folded(line) and guessed(line,labels[actor]):
     guessed_it=True
     outcome='Верно!'
    else:
     verdict=yield from s.scene('jury','Версия' if mode else 'Вопрос',statement,who=[k for k in s.order if k!=actor],seconds=0,private=private,claim=bool(mode),**details)
     tally=[list(verdict.values()).count(side) for side in range(3)]
     yes,no,unsure=tally
     agreed=yes>no and yes>unsure
     guessed_it=bool(mode and agreed)
     outcome=('Верно!' if mode else 'Да') if agreed else 'Нет' if no>max(yes,unsure) else 'Не знаю'
    if guessed_it:
     solved.add(actor)
     s.pay(actor,100-5*lap)
    history[actor].append((statement,outcome))
    reveal=guessed_it or lap+1==cap
    yield from s.scene('ruling',outcome,statement,seconds=4,actor=s.nick(actor),answer=labels[actor] if reveal else '',bonus=100-5*lap if guessed_it else 0,tally=tally)
   if len(solved)==s.size:break
  yield from s.recap('Маски сняты','За первый ход 100 очков. Каждый следующий уменьшает награду на 5.',rows=[dict(name=s.nick(k),word=labels[k],turns=turns[k],won=k in solved) for k in sorted(s.order,key=lambda k:(k not in solved,turns[k]))])
