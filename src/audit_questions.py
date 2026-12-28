import re
from types import SimpleNamespace
from afterhours import festival_reel
from arena import Arena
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
            for screen.kind in ('quiz', 'smart'):
                rendered = Arena.public_question(screen, None)
                assert chapter in rendered['subject']
                inspect_card(rendered['question'], row[1], alternatives(row))

hunter, = (row for row in shelves['Гарри Поттер'] if 'охотники забрасывают' in row[0])
assert hunter[1][0] == 'Квоффл' and 'Quaffle' in hunter[1]
assert {'Бладжер','Снитч'}.issubset(alternatives(hunter))
bonus = [frame for label in ('adult','friends') for frame in festival_reel({label: True})]
for frame in bonus:
    inspect_card(*frame)
print(sum(map(len,shelves.values())), 'quiz cards and', len(bonus), 'bonus questions passed')
