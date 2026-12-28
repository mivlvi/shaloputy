from random import choice, sample, shuffle
import base64, io
from PIL import Image, ImageOps
from answers import accepted, folded
from misheard import film_order

premieres = {
 'witness':('🕵️','Фоторобот',3,'#9bdefb','Свидетель описывает подозреваемого. Остальные рисуют его по описанию. Свидетель выбирает самый похожий портрет.'),
 'scramble':('🧩','Испорченный художник',3,'#ffc794','Три художника рисуют голову, туловище и ноги, не видя друг друга. Соберите чудиков и выберите любимого.'),
 'hearing':('⚖️','Суд художников',3,'#cfc1ff','Нарисуйте улику по нелепому делу, защитите работу одной фразой и голосуйте за лучшую защиту.'),
 'badtake':('🌍','Плохой перевод',1,'#a8efce','Узнайте фильм по абсурдному обратному переводу. Правильный ответ приносит 100 очков.')
}
def _lineup():
    heads=sample(['Пират','Буфетчица','Капитан','Леший','Профессор','Таксист','Садовник','Фокусник','Русалка','Космонавт','Курьер','Дирижёр'],4)
    return [f'{hero} {choice(("с зелёными усами","с носом-кнопкой","с бровями домиком","с четырьмя глазами","с хвостом единорога","с румяными щеками"))} {choice(("в шляпе из сыра","в короне из вилок","в наушниках из пончиков","с утёнком на голове","в очках в форме звёзд","в кепке с пропеллером"))}' for hero in heads]

def _join_strips(strips):
    roll=Image.new('RGB',(480,1008),'white')
    for row,part in enumerate(strips):
        if not part:continue
        try:
            with Image.open(io.BytesIO(base64.b64decode(part.partition(',')[2]))) as art:
                if art.size!=(800,560):continue
                roll.paste(art.convert('RGB').resize((480,336)),(0,336*row))
        except (ValueError,OSError,Image.DecompressionBombError):continue
    png=io.BytesIO()
    roll.save(png,'PNG')
    return 'data:image/png;base64,'+base64.b64encode(png.getvalue()).decode()

class Workshop:
 def witness(s):
    speaker,*artists=s.order
    options=_lineup()
    text=yield from s.scene('say','Свидетель · '+s.nick(speaker),'Придумайте описание или измените одно из четырёх предложенных.',who=[speaker],private={speaker:dict(suggestions=options)})
    brief=text.get(speaker,options[0])
    drawings=yield from s.scene('sketch',brief,context='Составьте фоторобот',who=artists)
    line=list(drawings)
    shuffle(line)
    if not line:
        yield from s.recap('Дело приостановлено','Нет готовых портретов.')
        return
    portraits=[dict(pic=drawings[k][0]) for k in line]
    ballot=yield from s.scene('choose',brief,context='Кого видел свидетель?',who=[speaker],tiles=portraits,picks=['№ '+str(i+1) for i in range(len(line))])
    if speaker in ballot:
        winner=line[ballot[speaker]]
        s.pay(winner,100)
        portraits[ballot[speaker]]['stars']=1
    yield from s.recap('Опознание завершено',brief,tiles=[dict(p,author=s.nick(k)) for p,k in zip(portraits,line)])

 def scramble(s):
    parts=[{} for _ in s.order]
    for layer,(label,guide) in enumerate([('Голова','Нарисуйте шею у нижних меток.'),('Туловище','Начните с шеи сверху, закончите ногами снизу.'),('Ноги','От верхних меток дорисуйте ноги и обувь.')]):
        art=yield from s.scene('sketch',f'{layer+1}/3 · {label}',guide+' Вы рисуете часть другого персонажа на каждом шаге.',strip=layer)
        for i,k in enumerate(s.order):
            if k in art:parts[(i-layer)%s.size][layer]=(k,art[k][0])
    gallery=[dict(pic=_join_strips([page.get(j,(None,''))[1] for j in range(3)])) for page in parts]
    if not any(parts):
        yield from s.recap('Холсты остались пустыми')
        return
    ballots=yield from s.scene('choose','Кого берём в мультфильм?','Каждый голос приносит по 20 очков авторам частей.',tiles=gallery,picks=['№ '+str(i+1) for i in range(s.size)],private={k:dict(blocked=[i for i,p in enumerate(parts) if not p]) for k in s.order})
    for i,page in enumerate(parts):
        stars=list(ballots.values()).count(i)
        names=[]
        for layer in sorted(page):
            k=page[layer][0]
            s.pay(k,stars*20)
            names.append(s.nick(k))
        gallery[i].update(author=' · '.join(names) or 'Пропуск',stars=stars)
        if names:s.snapshots.append(dict(who=gallery[i]['author'],line='Чудик № '+str(i+1),pic=gallery[i]['pic'],stars=stars))
    fav=yield from s.scene('choose','Какая часть удалась лучше всего?','Выберите голову, туловище или ноги своего фаворита. Автор получит ещё 30 очков.',who=[k for k,i in ballots.items() if any(item[0]!=k for item in parts[i].values())],private={k:dict(image=gallery[i]['pic'],picks=['Голова','Туловище','Ноги'],blocked=[j for j in range(3) if j not in parts[i] or parts[i][j][0]==k]) for k,i in ballots.items() if any(item[0]!=k for item in parts[i].values())})
    for k,j in fav.items():
        if j in parts[ballots[k]]:s.pay(parts[ballots[k]][j][0],30)
    yield from s.recap('Собрали по частям','Авторы перечислены сверху вниз. За любимую деталь +30.',tiles=gallery)

 def hearing(s):
    if not s.turn:
        s.cases=sample(['Кто съел Луну','Кто запер лето в шкафу','Как пропал последний пельмень','Почему море солёное','Куда уходят вторые носки','Кто подменил снег сахаром','Кто украл выходные','Почему опоздал Новый год','Кто разбудил вулкан','Кто спрятал пульт','Кто научил чайник свистеть','Кто выключил гравитацию'],10)
    case=s.cases.pop()+'?'
    evidence=yield from s.scene('sketch',case,'Нарисуйте главную улику. Дальше вам придётся объяснить, что она доказывает.')
    if len(evidence)<2:
        yield from s.recap('Слушание перенесено','Нужны хотя бы две улики.')
        return
    defence=yield from s.scene('say',case,context='Защитите свою версию',who=evidence,private={k:dict(image=p[0],hint='Одной фразой') for k,p in evidence.items()})
    labels={k:dict(pic=art[0],text=defence.get(k,'Без комментариев')) for k,art in evidence.items()}
    counts,tiles=yield from s.vote(labels,evidence,case,'За голос +50. За себя голосовать нельзя.',context='Вердикт присяжных')
    yield from s.recap(case,context='Суд объявляет результаты',tiles=tiles)

 def badtake(s):
    if not s.turn:
        s.reels=film_order(s.config['region'])
        s.candidates=[row[0] for row in s.reels]
    title,alias,clue=s.reels.pop()
    pool=[t for t in s.candidates if t!=title]
    picks=[title,*sample(pool,3)]
    shuffle(picks)
    if s.config['movieText']:
        votes=yield from s.scene('say',clue,context='Что за фильм?')
        hits=[k for k,v in votes.items() if accepted(v,[title,alias],{folded(x) for x in pool})]
    else:
        votes=yield from s.scene('choose',clue,context='Что за фильм?',picks=picks)
        hits=[k for k,v in votes.items() if picks[v]==title]
    for k in hits:s.pay(k,100,'hits')
    yield from s.recap(title,clue+' · Угадали '+str(len(hits))+' из '+str(s.size))
