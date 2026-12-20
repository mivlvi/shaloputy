import re,unicodedata
from words import _shelves,_cast,_acts
from itertools import product

_literals="""apricot bus car shark pineapple angel orange watermelon butterfly eggplant banana jar drum battery tower hippo squirrel binoculars pancake beaver barrel broccoli alarm_clock bouquet sandwich
bottle bucket bicycle camel helicopter fork grapes cherry waterfall wolf crow volcano hamburger nail guitar eye globe pigeon mountain peas mushroom pear door tree sofa
dinosaur house domino dragon shower melon hedgehog Christmas_tree giraffe beetle fence castle hare star zebra snake umbrella tooth needle cactus pencil potato pot swing whale
key book wheel bell computer candy ship cow crown astronaut campfire cat crab crocodile bed rabbit mug corn chicken lamp lion ladder lemon fox boat
spoon horse onion moon frog shop lighthouse bear jellyfish broom microphone lightning milk hammer carrot ice_cream bridge motorcycle fly soap mouse ball knife scissors nose
sock cloud monkey cucumber octopus glasses palm_tree panda spider penguin pyramid pirate pizza dress train tomato parrot piglet briefcase ghost princess bird rainbow rocket comb
robot rose fish airplane boot candle pig heart skateboard violin elephant smiley snowman dog owl sun sausage chair cheese taxi plate phone television tiger cake
tractor pipe snail duck ear flag flashlight camera T-shirt bread flower clock kettle turtle hat scarf chocolate apple egg anchor lizard harp ram bow shoe
boomerang mitten scales screw gate goose caterpillar dolphin jeans airship raccoon acorn mirror toothpick turkey stone cabbage kangaroo brick cage clown carpet goat mosquito ring
piggy_bank bone coffee tap cube swan petal leaf shovel skis magnet mask car ant headphones thread hoop deer eagle nut island tent feather glove saw
bee seashell belt backpack fireworks scooter traffic_light skeleton snow snowflake spiral arrow tank slipper storm_cloud pumpkin fountain hill suitcase hat pine_cone shorts brush spinning_top berry""".split()
_say="""cringe|vibe|crush|meme|bug|rofl|spoiler|deadline|stream|living meme|neural network|Mercury retrograde|make a mountain out of a molehill|sit in a puddle|a pig in a poke|when pigs fly|twiddle your thumbs|pull the wool over your eyes|work can wait|tone deaf|out of the blue|out of sight|black sheep|quiet as a mouse|head in the clouds|a shot in the dark|neither fish nor fowl|play a dirty trick|Groundhog Day|life of the party|second wind|love at first sight|Friday the thirteenth|Black Friday|brainstorming|lose your head|drive someone crazy|Monday morning|broken telephone|hot potato|tears of joy|the ice is broken|the city sleeps|double edged sword|knight in shining armor|burn with shame|save our souls|end of the world|leave your comfort zone|battle of psychics|king of the party|fear has big eyes|from ship to ball|first pancake is a flop|time flies|time is money|daydreaming|golden hands|spoiled for choice|burnout|goosebumps|lucky ticket|a goose is no friend to a pig|on the same wavelength|first paycheck|sleep paralysis|brain drain|forbidden fruit|surf the internet|black belt in laziness|chicken dance|sleep through an exam|sit on two chairs|faint|bull in a china shop|battleship|invisible friend|discover America|life without a cat|miss a chance|dead battery|last slice of pizza""".split('|')
_actors='cat robot grandpa dragon hamster pirate ghost gnome penguin alien zombie knight dinosaur unicorn cactus astronaut bear vampire octopus ninja'.split()
_verbs='is skiing|drinks coffee|is late for the train|flies to the moon|looks for a sock|sings in the shower|makes pancakes|goes on a date|is stuck in an elevator|fixes a rocket|plays chess|works in an office|sleeps in the fridge|walks a dog|dances ballet|takes a selfie|goes fishing|is afraid of a mouse|delivers pizza|goes skydiving|vacuums the desert|sunbathes on the beach|is streaming|plays guitar|cooks borscht|rides a skateboard|runs from bees|lost a phone|watches a horror movie|builds a snowman'.split('|')
lexicon=dict(zip(sum(_shelves,[]),[v.replace('_',' ') for v in _literals]+_say+[' '.join(pair) for pair in product(_actors,_verbs)],strict=True))
_extra={'кот':'кошка|kitty|kitten','машина':'автомобиль|auto|automobile','автомобиль':'машина|automobile','самолёт':'plane|aeroplane','кружка':'cup','дом':'home','замок':'lock','лук':'bow','лестница':'stairs','телефон':'telephone|smartphone','фонарь':'lantern','часы':'watch','велосипед':'bike','диван':'couch','заяц':'rabbit','ёж':'ёжик','собака':'пёс|puppy','бегемот':'hippopotamus','телевизор':'tv','мороженое':'icecream','кошка':'cat','слон в посудной лавке':'elephant in a china shop','из мухи слона':'mountain out of a molehill'}
def folded(text):
 return re.sub(r'[^а-яa-z0-9]','',unicodedata.normalize('NFKD',text.casefold().replace('ё','е')).replace('й','й'))
def near(left,right):
 if left==right:return True
 if len(left)==len(right)==3 and left.isalpha() and right.isalpha():
  return left in (right[1]+right[0]+right[2],right[0]+right[2]+right[1])
 if min(len(left),len(right))<3 or max(len(left),len(right))<4 or abs(len(left)-len(right))>1 or re.search('[0-9]',left+right):return False
 if len(left)>len(right):left,right=right,left
 k=next((k for k,c in enumerate(left) if right[k]!=c),len(left))
 if len(left)<len(right):return left[k:]==right[k+1:]
 return left[k+1:]==right[k+1:] or left[k:k+2]==right[k:k+2][::-1] and left[k+2:]==right[k+2:]
def accepted(raw,forms,blocked=()):
 value=folded(raw)
 correct={folded(t) for t in forms if t}
 if not value:return False
 if value in correct:return True
 if value in blocked:return False
 return any(near(value,v) for v in correct)
_english={name.casefold():term for name,term in lexicon.items()}
def scene(raw,goal):
 base=goal.casefold().strip()
 english=_english.get(base,'')
 variants=[base,english,*_extra.get(base,'').split('|')]
 if english:
  variants.extend([english.replace(' is ',' '),english.replace(' a ',' '),english.replace(' the ',' ')])
 return accepted(raw,variants,_known)
_known={folded(w) for w in [*lexicon,*lexicon.values()]}



