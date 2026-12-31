import re
from types import SimpleNamespace
from afterhours import festival_reel
from arena import Arena
from compendium import _lore
from answers import folded
from trivia import alternatives, sections, shelves

interrogative = re.compile(r'\b(?:как\w*|кто|кем|кого|кому|ком|что|где|когда|сколь\w*|зачем|куд\w*|ч[ьеё]\w*|почему|котор\w*|откуда)\b|=\s*\?', re.I)

def inspect_card(line, forms, distractors):
    assert line == line.strip() and ' · ' not in line, line
    assert line.endswith('?') and interrogative.search(line), line
    assert len(set(map(folded, distractors))) == len(distractors) == 3, line
    assert not set(map(folded, forms)).intersection(map(folded, distractors)), line

screen = SimpleNamespace(odd=False, phase='question', final=False, completed=[], stakes={},
                         menu=[], personal=False, film=False, leaf='')
for subject, chapters in sections.items():
    screen.subject = subject
    assert {row[0] for row in shelves[subject]} == {row[0] for book in chapters.values() for row in book}
    for chapter, book in chapters.items():
        screen.chapter = chapter
        for row in book:
            screen.item = row
            for screen.kind in ('quiz', 'smart', 'bluff'):
                rendered = Arena.public_question(screen, None)
                assert chapter in rendered['subject']
                inspect_card(rendered['question'], row[1], alternatives(row))

hunter, = (row for row in shelves['Гарри Поттер'] if 'охотники забрасывают' in row[0])
assert hunter[1][0] == 'Квоффл' and 'Quaffle' in hunter[1]
assert 'Бладжер' in alternatives(hunter)
invented = {folded(word) for rows in _lore.values() for _, words in rows for word in words.split()}
mixed = 0
for subject, chapters in sections.items():
    screen.subject = subject
    for label in chapters.keys() & _lore.keys():
        for cast, _ in _lore[label]:
            for row in chapters[label]:
                if row[1][0] not in cast.split():
                    continue
                screen.item = row
                picks = alternatives(row)
                assert len(set(cast.split()).intersection(picks)) == 1, row
                assert len(invented.intersection(map(folded, picks))) == 2, row
                assert all(not Arena.valid(screen, choice) for choice in picks), row
                assert all(Arena.valid(screen, spelling) for spelling in row[1]), row
                mixed += 1
print(mixed, 'lore questions with two invented distractors')
bonus = [frame for label in ('adult','friends') for frame in festival_reel({label: True})]
for frame in bonus:
    inspect_card(*frame)
print(sum(map(len,shelves.values())), 'quiz cards and', len(bonus), 'bonus questions passed')

import os
os.environ['PARTY_TEST']='yes'
import party
bench=party.app.test_client()
seat='f'*32
def dispatch(move, guest=False, **fields):
    packet=dict(action=move,host='' if guest else party.master,key=seat if guest else '',stamp=party.table.stamp,**fields)
    snapshot=bench.post('/play',json=packet).get_json()
    assert 'error' not in snapshot, snapshot.get('error')
    return snapshot
dispatch('join',True,name='Гость')
from unittest.mock import patch
topic,example=next((name,row) for name,rows in shelves.items() for row in rows if 'breathtaking' in row[0])
bench.post('/play',json=dict(action='join',key='b'*32,name='Игрок'))
with patch('carnival.choice',return_value=topic),patch('carnival.take',return_value=example):
    dispatch('start',room=dict(party.room,mode='last'))
    for player in (False,True):
        panel=dispatch('state',player)['panel']
        assert panel['title'].startswith('Со сцены E3') and ' · ' not in panel['title']
        assert panel['context'].count('Люди и вирусные ролики')==1
dispatch('reset')
bench.post('/play',json=dict(action='leave',key='b'*32))
for mode in ('quiz','party'):
    for manual in (False,True):
        room=dict(party.room,mode=mode,typed=manual,playlist=['quiz','bot'],untimed=True)
        desk=dispatch('start',room=room)
        client=dispatch('state',True)
        assert desk['menu']==client['menu'] and len(client['menu'])==(0 if manual else 4)
        right=party.table.item[1][0]
        entry=dict(line=right,finish=True)
        touch=dict(vote=0 if manual else client['menu'].index(right))
        assert dispatch('submit',True,**(touch if manual else entry))['phase']=='question'
        reveal=dispatch('submit',True,**(entry if manual else touch))
        assert reveal['phase']=='explain' and reveal['results'][0]['hit']
        dispatch('reset')
print('Quiz and tournament input modes passed')
