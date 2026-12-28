import io,sys,wave
from pathlib import Path
from functools import lru_cache
import numpy as np

music_dir=(Path(sys.executable).parent if getattr(sys,'frozen',False) else Path(__file__).parent.parent)/'Музыка'
library='Своя музыка'
_score="""
Классика
К Элизе|180|e d# e d# e B d c A3 C E A B3 E G# B c3 E e d# e d# e B d c A4
Ода к радости|310|E E F G G F E D C C D E E D D2 E E F G G F E D C C D E D C C2
Симфония № 5 Бетховена|205|G G G Eb6 -2 F F F D6 -2 G G G Eb2 Ab Ab Ab G2 c c c G5
Маленькая ночная серенада|165|G2 - D G2 - D G D G B d4 c2 - A c2 - A c A F# A D4
В пещере горного короля|215|A- B- C D E C E2 D# B- D#2 D Bb- D2 A- B- C D E C E A G E C E G4
Прелюдия до мажор Баха|180|C E G c e G c e C E G c e G c e C D A d f A d f C D A d f A d f B- D G d f G d f B- D G d f G d f C E G c e G c e
Канкан|135|C2 C D E F G A G2 E2 C2 G2 A2 A G F E D C D2 B-2 G-2 D2 E2 E F G A B c B2 G2 E2 B2 c2 c B A G F E D E F D C4
Менуэт соль мажор|190|d2 G A B c d2 G2 G2 e2 c d e f g2 G2 G2 c2 d c B A B2 c B A G F#2 G A B G A6
Народные
Греби, греби, греби на лодке|160|C3 C3 C2 D E3 E2 D E2 F G6 c c c G G G E E E C C C G2 F E2 D C6
Во поле берёза стояла|285|A A A A G F E2 A A A A G F E2 D D F E D2 D2 D D F E D2 D2
Коробейники|147|e2 B c d2 c B A2 A c e2 d c B3 c d2 e2 c2 A2 A4 d3 f a2 g f e3 c e2 d c B2 B c d2 e2 c2 A2 A4
Когда святые маршируют|250|C E F G5 C E F G5 C E F G3 E3 C3 E2 D5 E E D C3 C E G G F5 E F G3 E3 C3 D2 C5
Лондонский мост|225|G3 A G2 F2 E2 F2 G4 D2 E2 F4 E2 F2 G4 G3 A G2 F2 E2 F2 G4 D4 G4 E2 C6
Зелёные рукава|190|A3 c4 d2 e3 f e2 d4 B2 G3 A B2 c4 A2 A3 G# A2 B4 G#2 E6
Где же ты, братец Жак?|250|C D E C C D E C E F G2 E F G2 G A G F E C G A G F E C C G- C2 C G- C2
О, Сюзанна|210|C D E2 G2 G3 A G E C2 D2 E2 E2 D2 C2 D4 C D E2 G2 G3 A G E C2 D2 E2 D2 C4
Праздники и детство
С днём рождения|180|C C D2 C2 F2 E4 C C D2 C2 G2 F4 C C c2 A2 F2 E2 D4 Bb Bb A2 F2 G2 F4
Jingle Bells|235|E E E2 E E E2 E G C D E4 F F F F F E E E E D D E D2 G2
Тихая ночь|240|G3 A G2 E6 G3 A G2 E6 d4 d2 B6 c4 c2 G6
We Wish You a Merry Christmas|195|G c2 c d c B A2 A2 A d2 d e d c B2 G2 G e2 e f e d c2 A2 G G2 A2 d2 B2 c4
В лесу родилась ёлочка|210|G- E E D E C G- G- G A A F G E2 E F D D F E C G- G- G A A F G E2
У старика Макдональда|215|G G G D E E D2 B B A A G3 D G G G D E E D2 B B A A G4
Мерцай, звёздочка|265|C C G G A A G2 F F E E D D C2 G G F F E E D2 G G F F E E D2
У Мэри был барашек|245|E D C D E E E2 D D D2 E G G2 E D C D E E E E D D E D C4
"""
albums={}
tunes={}
for row in _score.strip().splitlines():
 if '|' not in row:
  group=albums[row]=[]
  continue
 title,pace,notes=row.split('|')
 group.append(title)
 tunes[title]=int(pace),notes

from random import shuffle
from answers import folded
from collections import deque

def _sleeve(title):
 return folded(title.replace('ё','е'))

def liner_notes():
 try:
  rows=(music_dir/'Подборка.tsv').read_text('utf-8-sig').splitlines()[1:]
  return {_sleeve(row[0]):row[1:5] for row in map(lambda line:line.split('\t'),rows) if len(row)>=5}
 except (OSError,UnicodeError):return {}

def records(settings=None):
 if not music_dir.is_dir():return {}
 notes=liner_notes()
 blocked={key for key,info in notes.items() if info[3]=='18+'} if settings and not settings.get('adult') else set()
 found={}
 for path in sorted(music_dir.iterdir(),key=lambda entry:entry.name.casefold()):
  if path.suffix.lower() not in ('.mp3','.wav','.ogg','.m4a'):continue
  try:
   if path.is_symlink() or not path.is_file() or not path.stat().st_size:continue
  except OSError:continue
  key=_sleeve(path.stem)
  if key and key not in blocked:found.setdefault(key,path)
 return {entry.stem:entry for entry in found.values()}

_history=deque(maxlen=400)
def turntable(pool):
 pending=list(pool)
 shuffle(pending)
 order={hit:slot for slot,hit in enumerate(_history)}
 pending.sort(key=lambda hit:order.get(hit,-1))
 artist=lambda hit:hit.partition(' — ')[0].casefold()
 previous=artist(_history[-1]) if _history else ''
 while pending:
  offset=next((slot for slot,title in enumerate(pending) if artist(title)!=previous),0)
  title=pending.pop(offset)
  previous=artist(title)
  _history.append(title)
  yield title

def neighbours(hit,pool,notes):
 ref=notes.get(_sleeve(hit))
 def affinity(title):
  alt=notes.get(_sleeve(title))
  if not ref or not alt:return 0
  return sum(points for points,a,b in zip((2,4,1),ref,alt) if a==b)
 choices=[label for label in pool if label!=hit]
 shuffle(choices)
 choices.sort(key=affinity,reverse=True)
 return choices[:3]

@lru_cache(maxsize=24)
def synth(title):
 pace,score=tunes[title]
 pulse=round(22.05*pace)
 song=np.zeros(sum(int(m[-1]) if m[-1].isdigit() else 1 for m in score.split())*pulse+6500)
 cursor=0
 for mark in score.split():
  duration=pulse*(int(mark[-1]) if mark[-1].isdigit() else 1)
  if mark[0]!='-':
   step='C D EF G A B'.index(mark[0].upper())+12*mark[0].islower()+('#' in mark)-('b' in mark[1:])-12*('-' in mark)
   wavelet=np.arange(duration+6500)/22050
   angle=2*np.pi*261.626*2**(step/12)*wavelet
   envelope=np.minimum(1,wavelet*130)*np.exp(-3.9*wavelet-20*np.maximum(0,wavelet-duration/22050))
   song[cursor:cursor+len(angle)]+=envelope*(np.sin(angle)+.28*np.sin(2*angle)+.13*np.sin(3*angle)+.20*np.sin(.5*angle))
  cursor+=duration
 audio=io.BytesIO()
 with wave.open(audio,'wb') as out:
  out.setparams((1,2,22050,0,'NONE',''))
  out.writeframes((song[:cursor+6500]*15000).clip(-32000,32000).astype('<i2').tobytes())
 return audio.getvalue()


