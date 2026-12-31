from collections import defaultdict
from random import sample,choice
from answers import lexicon,_extra
from words import _shelves
from popcorn import collection,decoys

shelves=defaultdict(list)
def card(topic,prompt,answer,pool=None):
 shelves[topic].append((prompt,answer.split('/'),pool or topic))

def catalog(topic,lines,pattern='{}'):
 for row in lines.strip().splitlines():
  clue,keys=row.split('|')
  card(topic,pattern.format(clue),keys)

catalog('Космос',"""
Какая планета ближе всех к Солнцу?|Меркурий/Mercury
У какой планеты знаменитое шестигранное облачное образование на северном полюсе?|Сатурн/Saturn
На какой планете находится вулкан Олимп?|Марс/Mars
Как называют нашу галактику?|Млечный Путь/Milky Way/The Milky Way
У какой планеты есть Большое Красное Пятно?|Юпитер/Jupiter
Как называется самый крупный спутник Земли?|Луна/Moon/The Moon
У какой планеты самый длинный период вращения вокруг оси в Солнечной системе?|Венера/Venus
Какая планета Солнечной системы самая дальняя от Солнца?|Нептун/Neptune
У какой планеты ось вращения наклонена примерно на 98 градусов?|Уран/Uranus
Какая звезда ближе всего к Земле?|Солнце/Sun/The Sun
Какой спутник Сатурна известен озёрами жидкого метана?|Титан/Titan
Как называется крупнейший спутник Юпитера?|Ганимед/Ganymede
Какую карликовую планету до 2006 года считали девятой планетой?|Плутон/Pluto
Как называют вспышку света от сгорающей в атмосфере космической частицы?|Метеор/Meteor
Какая звезда указывает на север в Малом Ковше?|Полярная звезда/Полярная/Polaris/North Star
Какой газ преобладает в составе Солнца?|Водород/Hydrogen
Как называется путь планеты вокруг звезды?|Орбита/Orbit
В каком созвездии находится знаменитый пояс из трёх звёзд?|Орион/Орионе/Orion
Как называется первая ступень лунного цикла, когда диск почти не виден?|Новолуние/New moon
Как называется оптический прибор для наблюдения далёких звёзд?|Телескоп/Telescope
""")
catalog('Животные',"""
Какое животное изображено на логотипе WWF?|Панда/Большая панда/Panda/Giant panda
Какое млекопитающее строит плотины?|Бобр/Бобёр/Beaver
Какой зверь носит детёныша в сумке и прыгает по Австралии?|Кенгуру/Kangaroo
У какого наземного животного самая длинная шея?|Жираф/Giraffe
Какое животное называют кораблём пустыни?|Верблюд/Camel
Какое самое крупное животное на Земле?|Синий кит/Голубой кит/Blue whale
Какое наземное животное быстрее всех бегает на короткой дистанции?|Гепард/Cheetah
Какая современная птица самая крупная?|Страус/Африканский страус/Ostrich
Какая птица способна долго лететь хвостом вперёд?|Колибри/Hummingbird
У какого морского головоногого восемь рук и три сердца?|Осьминог/Octopus
Какое австралийское млекопитающее с утиным клювом откладывает яйца?|Утконос/Platypus
Как называют детёныша лошади?|Жеребёнок/Foal
Как называется личинка лягушки?|Головастик/Головастика/Tadpole
У какого насекомого личинка называется гусеницей?|Бабочка/Бабочки/Butterfly
Кто из кошачьих носит гриву?|Лев/Lion
Какое полосатое животное состоит в одном роде с лошадью?|Зебра/Zebra
Какое животное питается в основном листьями эвкалипта?|Коала/Koala
Какой морской зверь держится за руки с сородичами во время отдыха на воде?|Калан/Морская выдра/Sea otter
Какая птица ассоциируется с доставкой младенцев?|Аист/Stork
У какого моллюска две створки и иногда бывает жемчужина в раковине, его подают с лимоном?|Устрица/Oyster
Какая рептилия умеет менять окраску и двигать глазами независимо?|Хамелеон/Chameleon
Какой медведь охотится на тюленей среди льдов Арктики?|Белый медведь/Полярный медведь/Polar bear
Какое морское животное называют единорогом за длинный бивень?|Нарвал/Narwhal
Какая птица прячет яйца в чужих гнёздах и даёт имя часам?|Кукушка/Cuckoo
""")
catalog('Кухня',"""
Из какого плода делают гуакамоле?|Авокадо/Avocado
Из какого молока традиционно делают моцареллу ди буфала?|Буйволиное/Буйволицы/Буйволиного/Buffalo milk
Как называется холодный испанский суп с помидорами?|Гаспачо/Gazpacho
Как называется японский суп с пшеничной лапшой из теста на щелочной воде?|Рамен/Рамэн/Ramen
Какая крупа лежит в основе ризотто?|Рис/Rice
Какая пряность придаёт классической паэлье золотистый цвет и делается из рылец крокуса?|Шафран/Saffron
Из каких бобов делают тофу?|Соя/Соевых/Соевые бобы/Soy/Soybeans
Как называется мексиканская лепёшка из кукурузы или пшеницы?|Тортилья/Tortilla
Как называется слоёный десерт с маскарпоне, кофе и савоярди?|Тирамису/Tiramisu
Из чего делают традиционную тахини?|Кунжут/Кунжута/Sesame/Sesame seeds
Какой орех входит в классический марципан?|Миндаль/Almond
Какой бобовый продукт составляет основу хумуса?|Нут/Chickpeas/Chickpea
Какая зелень даёт цвет классическому генуэзскому песто?|Базилик/Basil
Как называется открытый французский пирог с яичной заливкой и грудинкой из Лотарингии?|Киш/Киш лорен/Quiche/Quiche Lorraine
Какой фрукт сушат для получения изюма?|Виноград/Grapes/Grape
Какой фрукт сушат для получения кураги?|Абрикос/Apricot
Из какой страны происходит фета?|Греция/Греции/Greece
Какая ягода дала название классическому красному соусу к индейке в США?|Клюква/Cranberry
Как называется корейская закуска из ферментированных овощей, часто из капусты?|Кимчи/Kimchi
В какой стране появилась пицца «Маргарита»?|Италия/Италии/Italy
Как называется напиток из эспрессо с добавлением горячей воды?|Американо/Americano
Какой продукт получается при взбивании сливок до отделения пахты?|Масло/Сливочное масло/Butter
""")
catalog('Спорт',"""
В каком виде спорта есть буллиты, шайба и вбрасывания?|Хоккей/Хоккей с шайбой/Ice hockey/Hockey
В какой игре очки в гейме считают как 15, 30 и 40?|Теннис/Большой теннис/Tennis
В каком спорте используют волан?|Бадминтон/Badminton
На каком покрытии проходит Уимблдон?|Трава/Траве/Grass
В какой игре используют клюшку и лунки на поле?|Гольф/Golf
Какой спорт объединяет лыжные гонки и стрельбу?|Биатлон/Biathlon
В каком командном виде спорта делают слэм-данк?|Баскетбол/Basketball
В какой игре есть позиции либеро и связующего у сетки?|Волейбол/Volleyball
Как называется бег на 42 км 195 м?|Марафон/Marathon
В каком виде спорта спортсмены трут лёд щётками перед камнем?|Кёрлинг/Curling
Как называется удар с одиннадцатиметровой отметки в футболе?|Пенальти/Penalty/Penalty kick
В каком единоборстве бойцы выступают на дохё?|Сумо/Sumo
В какой командной игре есть схватка и овальный мяч, а пас руками вперёд запрещён?|Регби/Rugby
Как называется ничья в шахматах, когда ходить нечем и король не под шахом?|Пат/Stalemate
Какая шахматная фигура может перепрыгивать через другие обычным ходом?|Конь/Knight
Какая шахматная фигура ходит только по диагонали на любое расстояние?|Слон/Bishop
Какой стиль плавания по-английски называется «бабочка»?|Баттерфляй/Butterfly
В каком спорте на помосте выполняют рывок и толчок штанги?|Тяжёлая атлетика/Weightlifting
Как называется состязание из плавания, велогонки и бега?|Триатлон/Triathlon
В какой игре надо выбить страйк одним броском шара по кеглям?|Боулинг/Bowling
""")
catalog('Наука',"""
Какая сила удерживает планеты на орбитах?|Гравитация/Сила тяжести/Тяготение/Gravity
Какой газ составляет большую часть атмосферы Земли?|Азот/Nitrogen
Как называется переход вещества из твёрдого состояния сразу в газообразное?|Сублимация/Возгонка/Sublimation
Как называется переход пара в жидкость?|Конденсация/Condensation
Какая часть растения обычно поглощает воду из почвы?|Корень/Корни/Root/Roots
Какой зелёный пигмент поглощает свет при фотосинтезе?|Хлорофилл/Chlorophyll
Как называется наука о грибах?|Микология/Mycology
Какая наука изучает насекомых?|Энтомология/Entomology
Какая наука изучает птиц?|Орнитология/Ornithology
В каких единицах СИ измеряют силу?|Ньютон/Ньютонах/Ньютоны/Newton/Newtons
В каких единицах СИ измеряется частота?|Герц/Герцах/Hertz
Какой прибор измеряет атмосферное давление?|Барометр/Barometer
Как называется отрицательно заряженная частица в атоме?|Электрон/Electron
Как называют положительно заряженную частицу в ядре атома?|Протон/Proton
Какая частица в ядре атома электрически нейтральна?|Нейтрон/Neutron
Как называется самая длинная сторона прямоугольного треугольника?|Гипотенуза/Hypotenuse
Как называется отрезок от центра окружности до её точки?|Радиус/Radius
Как называется число, делящееся только на единицу и себя, большее единицы?|Простое/Простое число/Prime/Prime number
Какая форма углерода используется в простом карандаше?|Графит/Graphite
Какой минерал имеет твёрдость 10 по шкале Мооса?|Алмаз/Diamond
Как называется минимальная единица информации с двумя возможными значениями?|Бит/Bit
Как называется процесс получения растениями энергии света с образованием органических веществ?|Фотосинтез/Photosynthesis
""")
_atoms='''H Водород Hydrogen
He Гелий Helium
Li Литий Lithium
Be Бериллий Beryllium
B Бор Boron
C Углерод Carbon
N Азот Nitrogen
O Кислород Oxygen
F Фтор Fluorine
Ne Неон Neon
Na Натрий Sodium
Mg Магний Magnesium
Al Алюминий Aluminium/Aluminum
Si Кремний Silicon
P Фосфор Phosphorus
S Сера Sulfur/Sulphur
Cl Хлор Chlorine
Ar Аргон Argon
K Калий Potassium
Ca Кальций Calcium
Sc Скандий Scandium
Ti Титан Titanium
V Ванадий Vanadium
Cr Хром Chromium
Mn Марганец Manganese
Fe Железо Iron
Co Кобальт Cobalt
Ni Никель Nickel
Cu Медь Copper
Zn Цинк Zinc
Ga Галлий Gallium
Ge Германий Germanium
As Мышьяк Arsenic
Se Селен Selenium
Br Бром Bromine
Kr Криптон Krypton
Rb Рубидий Rubidium
Sr Стронций Strontium
Y Иттрий Yttrium
Zr Цирконий Zirconium
Nb Ниобий Niobium
Mo Молибден Molybdenum
Tc Технеций Technetium
Ru Рутений Ruthenium
Rh Родий Rhodium
Pd Палладий Palladium
Ag Серебро Silver
Cd Кадмий Cadmium
In Индий Indium
Sn Олово Tin
Sb Сурьма Antimony
Te Теллур Tellurium
I Иод/Йод Iodine
Xe Ксенон Xenon
Cs Цезий Caesium/Cesium
Ba Барий Barium
La Лантан Lanthanum
Ce Церий Cerium
Pr Празеодим Praseodymium
Nd Неодим Neodymium
Pm Прометий Promethium
Sm Самарий Samarium
Eu Европий Europium
Gd Гадолиний Gadolinium
Tb Тербий Terbium
Dy Диспрозий Dysprosium
Ho Гольмий Holmium
Er Эрбий Erbium
Tm Тулий Thulium
Yb Иттербий Ytterbium
Lu Лютеций Lutetium
Hf Гафний Hafnium
Ta Тантал Tantalum
W Вольфрам Tungsten
Re Рений Rhenium
Os Осмий Osmium
Ir Иридий Iridium
Pt Платина Platinum
Au Золото Gold
Hg Ртуть Mercury
Tl Таллий Thallium
Pb Свинец Lead
Bi Висмут Bismuth
Po Полоний Polonium
At Астат Astatine
Rn Радон Radon'''
for atom in _atoms.splitlines():
 symbol,ru,en=atom.split()
 card('Химия',f'Какой элемент обозначают символом {symbol}?',ru+'/'+en)
def roman(amount):
 out=''
 for weight,token in [(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]:
  times,amount=divmod(amount,weight)
  out+=token*times
 return out
for n in range(1,101):
 card('Римские числа',f'Какое число обозначает римская запись {roman(n)}?',str(n))
 card('Римские числа',f'Как записать число {n*17} римскими цифрами?',roman(n*17),'Римская запись')
for n in range(2,32):
 for factor in [3,5,7,9]:
  card('Счёт',f'{n} × {factor} + {n+1} = ?',str(n*factor+n+1))
  card('Счёт',f'Сколько будет {factor*5}% от {20*n}?',str(n*factor))
  card('Логика',f'Какое число пропущено в арифметической прогрессии {n}, {n+factor}, …, {n+factor*3}, {n+factor*4}?',str(n+factor*2))
  card('Логика',f'Во дворе {n+factor} кур и кроликов. У них {n*2+4*factor} ног. Сколько кур?',str(n))
for word in _shelves[0]:
 extras=[v for v in _extra.get(word,'').split('|') if v.isascii() and v]
 card('Перевод',f'Как по-английски «{word}»?','/'.join([lexicon[word],*extras]))
 if len(word)>=5:
  code=word[1::2]+word[::2]
  if word!=code:card('Анаграммы',f'Какое существительное получится, если переставить буквы в «{code.upper()}»?',word+'/'+lexicon[word])

bluff_topics=[*list(shelves)[:6],*collection]
shelves.update({title:cards[:] for title,cards in collection.items()})
from quiz_sections import assemble
sections=assemble(shelves,decoys)
from compendium import expand, _lore_choices
expand(sections,shelves,decoys,_atoms)
from cinema import screenings
screenings(sections,shelves,decoys)
_lore_choices(sections,decoys)
section_counts={topic:{tag:len(pack) for tag,pack in groups.items()} for topic,groups in sections.items()}
options=defaultdict(set)
for group in shelves.values():
 for _,forms,bucket in group:options[bucket].add(forms[0])
def question_parts(topic,record,chapter=''):
 label,divider,line=record[0].partition(' · ')
 if not chapter:
  chapter=next((tag for tag,group in sections[topic].items() if record in group),'')
 extra=label if divider and label.strip('«»')!=chapter else ''
 caption=' · '.join(dict.fromkeys(filter(None,(topic,chapter,extra))))
 return caption,line if divider else record[0]

def alternatives(record,count=3):
 prompt,forms,bucket=record
 if prompt in decoys:
  prepared=decoys[prompt]
  if count<=len(prepared):return sample(prepared,count)
  return prepared+sample(sorted(options[bucket]-set(forms)-set(prepared)),count-len(prepared))
 if forms[0].isdigit():
  anchor=int(forms[0])
  return sample([str(v) for v in range(max(0,anchor-6),anchor+7) if v!=anchor],count)
 if bucket=='Римская запись':
  anchor=int(prompt.split()[3])
  return sample([roman(v) for v in range(anchor-6,anchor+7) if v!=anchor],count)
 if bucket=='Анаграммы':
  candidates=sorted(v for v in options[bucket] if v!=forms[0] and len(v)==len(forms[0]))
  if len(candidates)>=count:return sample(candidates,count)
 return sample(sorted(options[bucket]-set(forms)),count)

used=defaultdict(list)
def take(topic,exclude):
 if not used[topic]:used[topic]=sample(shelves[topic],len(shelves[topic]))
 while used[topic]:
  pick=used[topic].pop()
  if pick[0] not in exclude:return pick
 return choice([q for q in shelves[topic] if q[0] not in exclude])


_rings={}
def carousel(track,candidates):
 queue,last=_rings.get(track,([],None))
 queue=[ticket for ticket in queue if ticket in candidates]
 if not queue:
  queue=sample(list(candidates),len(candidates))
  if len(queue)>1 and queue[-1]==last:queue.reverse()
 drawn=queue.pop()
 _rings[track]=queue,drawn
 return drawn

def deal_quiz(topic,chapter,amount,excluded=()):
 pool=defaultdict(list)
 for card in sections[topic][chapter]:
  if card[0] not in excluded:pool[card[1][0]].append(card)
 dealt=[]
 for _ in range(amount):
  answer=carousel(('answers',topic,chapter),pool)
  cards=pool[answer]
  title=carousel(('cards',topic,chapter,answer),[q[0] for q in cards])
  chosen=next(q for q in cards if q[0]==title)
  dealt.append(chosen)
  cards.remove(chosen)
  if not cards:del pool[answer]
 return dealt[::-1]
