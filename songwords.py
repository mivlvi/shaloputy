from functools import lru_cache
from pathlib import Path
import gzip,re,unicodedata
from answers import folded,near

@lru_cache(maxsize=1)
def _sounds():
 content=gzip.decompress(Path(__file__).with_name('songbook.gz').read_bytes()).decode()
 return dict(line.split(' ',1) for line in content.split('@CMU@\n',1)[1].splitlines())

_signatures={}
for row in """Ed Sheeran|Эд Ширан|Эд Шеран|Ширан|Шеран|Sheeran
Mumiy Troll|Мумий Тролль|Mumiy Troll
Кино|Кино|Виктор Цой|Цой|Kino
Руки Вверх|Ruki Vverh|Ruki Vverkh
Земфира|Zemfira
The Weeknd|Weeknd|The Weekend|Уикенд|Уикнд|Зе Уикенд|Викенд
Imagine Dragons|Имэджин Дрэгонс|Имеджин Драгонс|Имагин Драгонс|Имаджин Драгонс|Имэджин Драгонс
Daft Punk|Дафт Панк|Дэфт Панк
Shape of You|Шейп оф ю|Шэйп ов ю|Шейп ов ю
Blinding Lights|Блайндинг Лайтс|Блайндин Лайтс
Get Lucky|Гет Лаки|Гэт Лаки
Believer|Беливер|Биливер|Биливэр
Billie Eilish|Билли Айлиш|Айлиш|Eilish
Taylor Swift|Тейлор Свифт|Свифт|Swift
Linkin Park|Линкин Парк
Lady Gaga|Леди Гага
Michael Jackson|Майкл Джексон|Джексон|Jackson
Queen|Квин
Eminem|Эминем
Drake|Дрейк
Adele|Адель
Rihanna|Рианна
Coldplay|Колдплей
ACDC|Эй Си Ди Си|АСДС
ABBA|Абба
Nirvana|Нирвана
The Beatles|Битлз|Битлс|Битлз
Jingle Bells|Джингл Беллс|Джингл Белс
We Wish You a Merry Christmas|Ви виш ю э мэри крисмас|Ви виш ю а мери крисмас""".splitlines():
 original,*readings=row.split('|')
 _signatures[folded(original)]=readings

for credits in '''Король и Шут|КиШ|Король и шут
МакSим|Максим|Maksim
Иванушки International|Иванушки|Иванушки Интернешнл
t.A.T.u.|Тату
Михаил Круг|Круг
Miyagi & Эндшпиль|Мияги|Мияги и Эндшпиль|Эндшпиль|Miyagi
Oxxxymiron|Оксимирон|Окси
CENTR|Центр
Гуф|Guf
Feduk|Федук
PHARAOH|Фараон
Zivert|Зиверт
LOBODA|Лобода
IOWA|Айова
SEREBRO|Серебро
Little Big|Литл биг|Литтл биг
Matrang|Матранг
Hi-Fi|Хай фай
2Pac|Тупак|2пак|Tupac
50 Cent|Фифти цент|Фифти сент|50 цент
Britney Spears|Бритни Спирс|Спирс|Бритни
Backstreet Boys|Бэкстрит бойз|Бекстрит бойс
Eiffel 65|Эйфель 65|Эйфел 65
Aqua|Аква
Spice Girls|Спайс герлз|Спайс герлс
Haddaway|Хэддавэй|Хаддавей
Ace of Base|Эйс оф бейс
Céline Dion|Селин Дион|Дион
Snoop Dogg|Снуп дог|Снуп догг
Jay-Z|Джей зи
Dr. Dre|Доктор Дре
Kanye West|Канье Уэст|Канье Вест|Канье
Katy Perry|Кэти Перри|Кети Перри
Beyoncé|Бейонсе|Бейонси
Shakira|Шакира
Sean Paul|Шон Пол
Maroon 5|Марун файв|Марун 5
P!nk|Пинк
Sia|Сиа|Сия
Dua Lipa|Дуа Липа
Ariana Grande|Ариана Гранде
Kendrick Lamar|Кендрик Ламар
The Black Eyed Peas|Блэк айд пис|Блек айд пиз
Evanescence|Эванесенс|Эванесценс
Red Hot Chili Peppers|RHCP|Ред хот чили пепперс
The Cranberries|Крэнберрис|Кренберис
Bon Jovi|Бон Джови
O-Zone|Озон
Gangsta's Paradise|Гангстерс парадайз|Гангста парадайс|Гангстас парадайз
I Got Love|Ай гот лав
Выпускной|Медлячок
Мой мармеладный|Мармеладный|Мой мармеладный я не права
18 мне уже|Восемнадцать мне уже
Баклажан|Лада седан|Лада седан баклажан
I Want It That Way|Ай вонт ит зэт вэй|Ай вонт ит зет вей
Oops!...I Did It Again|Упс ай дид ит эгейн|Упс ай дид ит эген
Baby One More Time|Бейби уан мор тайм|Беби ван мор тайм
Lose Yourself|Луз юрселф|Луз ёрселф
In Da Club|Ин да клаб
Still D.R.E.|Стилл дре|Стил ди ар и
In the End|Ин зе энд|Ин зи энд
Numb|Намб
Dragostea Din Tei|Драгостя дин тей|Драгостеа дин тей'''.splitlines():
 credit,*spoken=credits.split('|')
 _signatures.setdefault(folded(credit),[]).extend(spoken)

_letters=dict(zip('abcdefghijklmnopqrstuvwxyz','а б к д е ф г х и дж к л м н о п к р с т у в в кс й з'.split()))
_pairs={'sh':'ш','ch':'ч','ph':'ф','ee':'и','oo':'у','th':'т','ck':'к','ay':'ей','ou':'ау','qu':'кв','zh':'ж','ya':'я','yu':'ю','yo':'ё','kh':'х'}
_slang={'of':'оф','the':'зе','you':'ю','my':'май','love':'лав','baby':'бейби','in':'ин','me':'ми','to':'ту','a':'а','and':'энд','i':'ай','is':'из','we':'ви','no':'ноу','on':'он','feat':'фит','with':'виз','ed':'эд','be':'би','she':'ши','one':'уан','bad':'бэд','dance':'дэнс','all':'ол','night':'найт','girl':'герл','your':'йор'}

def _ear(word):
 return re.sub(r'(.)\1+',r'\1',folded(word).translate(str.maketrans('эйз','еис')))

def _spell(word):
 return re.sub('|'.join(_pairs)+'|[a-z]',lambda m:_pairs.get(m[0]) or _letters[m[0]],word)

def _forms(phrase,performer):
 clean=unicodedata.normalize('NFKD',phrase.casefold().replace('’',"'")).replace('й','й')
 clean=''.join(c for c in clean if not unicodedata.combining(c))
 stem=re.split(r'\s+(?:feat\.?|ft\.?|featuring)\s+|\s*[\[(]',clean,1)[0].strip()
 forms={phrase,stem}
 basic=re.sub('^the +','',stem)
 forms.add(basic)
 if performer and len(stem.split())==2 and stem.split()[0] in _given and len(stem.split()[-1])>=4:
  forms.add(stem.split()[-1])
 for text in tuple(forms):
  forms.update(_signatures.get(folded(text),()))
 for text in tuple(forms):
  if not re.search('[a-z]',text.lower()):continue
  for style in (_spell,lambda t:_slang.get(t) or _sounds().get(t) or _spell(t)):
   forms.add(re.sub("[a-z]+(?:'[a-z]+)?",lambda m:style(m[0]),text.lower()))
 return {folded(v) for v in forms if folded(v)}

_given=set('ed james john paul george harry justin katy bruno selena jennifer taylor britney lana michael david billie miley sam alan dua shawn robbie elton phil avril ariana charlie stevie tom harvey freddie shakira chris sia elvis frank bob макс алла сергей виктор владимир дима валерий иван анна наталья ольга егор михаил григорий'.split())

def fits(raw,forms):
 heard=folded(raw)
 if not heard:return False
 if heard in forms:return True
 if len(heard)>=4 and any(near(heard,v) for v in forms if len(v)>=4):return True
 if not re.search('[а-я]',heard):return False
 sound=_ear(heard)
 return any(sound==_ear(v) or len(sound)>=6 and near(sound,_ear(v)) for v in forms if len(v)>=4)

def song_parts(label):
 stripped=re.sub(r'^\s*\d{1,2}[.)]\s+','',label)
 pieces=re.split(r'\s+[-–—]\s+|[–—]',stripped,maxsplit=1)
 fields={'song':_forms(pieces[-1],False)}
 if len(pieces)==2 and all(map(folded,pieces)):fields['singer']=_forms(pieces[0],True)
 return fields

