#!/usr/bin/env python3
"""Ручная проверенная расшифровка фото 2643–2652, предоставленных 4 декабря 2026 года.
Шаблоны обозначений ниже соответствуют строкам исходных листов.
"""
from pathlib import Path
import json,datetime,collections,re
ROOT=Path(__file__).resolve().parents[1]
subjects=json.loads((ROOT/'data/subjects.json').read_text('utf-8'))['subjects']
subjectids={s['name']:s['id'] for s in subjects}
teachers=json.loads((ROOT/'data/teachers.json').read_text('utf-8'))['teachers']
teacherids={t['surname']:t['id'] for t in teachers}
S={
 'W':'Самоподготовка',
 'O':'Однодвигательный самолёт и его системы',
 'C':'Двигатель самолёта Cessna-172S',
 'EC':'Основы экономики',
 'AD':'Аэродинамика и динамика полёта',
 'TM':'Техническая механика',
 'IF':'Информатика',
 'MT':'Математика',
 'J':'Иностранный язык',
 'JP':'Иностранный язык в профессиональной деятельности',
 'DR':'Инженерная графика',
 'N':'Воздушная навигация',
 'F':'Физическая подготовка',
 'FO':'Безопасность полётов',
 'EL':'Электротехника и электроника',
 'INS':'Приборное оборудование однодвигательного воздушного судна',
 'INSM':'Приборное оборудование многодвигательного воздушного судна',
 'LTH':'Лётно-технические характеристики воздушных судов',
 'LAW':'Воздушное право Российской Федерации',
 'AP':'Подготовка авиационного персонала в области человеческого фактора',
 'R':'Ресурсы отрасли',
 'TR':'Охрана труда',
 'AS':'Аварийно-спасательная подготовка',
 'AB':'Авиационная безопасность',
 'IFR':'Правила полётов по приборам',
 'ATC':'Управление воздушным движением',
 'FE':'Иностранный язык',
 'POW':'Силовые установки воздушных судов',
 'SD':'Воздушное судно и его системы',
 'MK':'Маркетинговая деятельность',
 'SR':'СРПБЗ',
 'CM':'Масса и центровка многодвигательного воздушного судна',
 'RLE':'Лётная эксплуатация многодвигательного воздушного судна',
 'MULT':'Многодвигательный самолёт и его системы',
 'MP':'Силовые установки многодвигательного воздушного судна',
 'LEGAL':'Правовое обеспечение профессиональной деятельности',
 'LIFE':'Безопасность жизнедеятельности',
 'MET':'Метрология, стандартизация и сертификация',
 'PRA':'Практическая аэродинамика многодвигательного воздушного судна',
 'BAS':'Общий курс беспилотных авиационных систем',
}
T={'П':'Пелешко','Р':'Ребенок','Л':'Лифарь','Ж':'Жданова','Ч':'Чижов','Ш':'Широцкий','В':'Володько','К':'Капустян','С':'Салтыкова','Б':'Бражникова','Я':'Якунин','По':'Понкрашёв','Ки':'Киселёв','Д':'Данилова','Со':'Сотников','Ба':'Батагралиева'}
# У каждой группы 6 строк (понедельник-суббота), в каждой строке пары разделены ;
# Формат Предмет@кабинет@преподаватель, W = самоподготовка.
# Одновременные подгруппы разделены ~. При записи «подготовка к экзамену» нет номеров пар.
DATA={
'101':[
 'O@22@П;EC@32@Р;AD@23@Л;W',
 'EC@32@Р;IF@37@Ж;TM@30@Ч;W',
 'F@с/з@Со~W@с/п@-;AD@23@Л;C@21@Ш;W@с/п@-~F@с/з@Со',
 'EC@32@Р;TM@30@Ч;INS@35@Пш;W',
 'N@42@В;EL@40@К;IF@37@Ж~DR@24@Б;W',
 'INS@35@Пш;N@42@В;DR@24@Б~IF@37@Ж',
],
'102':[
 'AD@23@Л;O@22@П;EC@32@Р;W',
 'F@с/з@Со~W@с/п@-;TM@30@Ч;EC@32@Р;W@с/п@-~F@с/з@Со',
 'C@21@Ш;IF@37@Ж;AD@23@Л;W',
 'INS@35@Пш;EC@32@Р;TM@30@Ч;W',
 'IF@37@Ж~DR@24@Б;N@42@В;EL@40@К;W',
 'DR@24@Б~IF@37@Ж;INS@35@Пш;N@42@В',
],
'103':[
 'EC@32@Р;AD@23@Л;O@22@П;W',
 'TM@30@Ч;EC@32@Р;IF@37@Ж;W',
 'AD@23@Л;C@21@Ш;W@с/п@-~F@с/з@Со;F@с/з@Со~W@с/п@-',
 'TM@30@Ч;INS@35@Пш;EC@32@Р;W',
 'EL@40@К;IF@37@Ж~DR@24@Б;N@42@В;W',
 'N@42@В;DR@24@Б~IF@37@Ж;INS@35@Пш',
],
'104':[
 'C@21@Ш;MT@37@Ж;FO@38@По;W',
 'INS@40@К;F@с/з@Со~DR@24@Б;AD@23@Л;W',
 'N@41@Я;FO@38@По;TM@30@Ч;W',
 'MT@37@Ж;DR@24@Б~F@с/з@Со;EL@40@К;W',
 'O@22@П;TM@30@Ч;AD@23@Л;W',
 'INS@40@К;N@41@Я;EC@32@Р',
],
'105':[
 'INS@40@К;FO@38@По;C@21@Ш;W',
 'MT@37@Ж;AD@23@Л;F@с/з@Со~DR@24@Б;W',
 'FO@38@По;TM@30@Ч;N@41@Я;W',
 'EL@40@К;MT@37@Ж;DR@24@Б~F@с/з@Со;W',
 'AD@23@Л;O@22@П;TM@30@Ч;W',
 'N@41@Я;EC@32@Р;INS@40@К',
],
'201':[
 'R@48@Д;LAW@49@Ки;ATC@30@Ч;W',
 'TR@24@Б;AB@49@Ки;N@41@Я;W',
 'ATC@30@Ч;J@33@Ба~J@31@С;AP@48@Д;W',
 'SD@22@П;AS@49@Ки;AD@23@Л;W',
 'R@48@Д;IFR@38@По;LTH@22@П;W',
 'F@с/з@Со;AS@49@Ки;J@33@Ба~J@31@С',
],
'202':[
 'ATC@30@Ч;R@48@Д;TR@24@Б;W',
 'AD@23@Л;LTH@22@П;AB@49@Ки;W',
 'AP@48@Д;LAW@49@Ки;SD@22@П;W',
 'N@41@Я;J@33@Ба~J@31@С;AS@49@Ки;W',
 'ATC@30@Ч;R@48@Д;F@с/з@Со;W',
 'J@33@Ба~J@31@С;IFR@38@По;AS@49@Ки',
],
'203':[
 'IFR@38@По;ATC@30@Ч;R@48@Д;W',
 'POW@21@Ш;N@41@Я;LTH@22@П;W',
 'J@33@Ба~J@31@С;AP@48@Д;LAW@49@Ки;W',
 'AS@38@По;AD@23@Л;SD@22@П;W',
 'N@41@Я;F@с/з@Со;R@48@Д;W',
 'MK@48@Д;J@33@Ба~J@31@С;ATC@30@Ч',
],
'204':[
 'N@41@Я;POW@21@Ш;F@с/з@Со;W',
 'J@33@Ба~J@31@С;LTH@38@По;R@48@Д;W',
 'LAW@49@Ки;SD@22@П;AS@38@По;W',
 'AP@48@Д;R@48@Д;J@33@Ба~J@31@С;W',
 'IFR@38@По;AD@23@Л;N@41@Я;W',
 'ATC@30@Ч;MK@48@Д;LTH@38@По',
],
'205':[
 'LAW@49@Ки;J@33@Ба~J@31@С;N@41@Я;W',
 'AP@48@Д;R@48@Д;LTH@38@По;W',
 'SD@22@П;F@с/з@Со;J@33@Ба~J@31@С;W',
 'AD@23@Л;AS@38@По;R@48@Д;W',
 'POW@21@Ш;N@41@Я;IFR@38@По;W',
 'LTH@38@По;ATC@30@Ч;MK@48@Д',
],
'301':[
 'W;SR@40@К;CM@42@В;RLE@42@В',
 'CM@42@В;RLE@42@В;SR@40@К;W',
 'CM@42@В;SR@40@К;W;W',
 'W;RLE@42@В;CM@42@В;W',
 'EXAM301',
 'EXAM301',
],
'302':[
 'RLE@42@В;CM@42@В;SR@40@К;W',
 'W;SR@40@К;RLE@42@В;CM@42@В',
 'SR@40@К;CM@42@В;RLE@42@В;W',
 'CM@42@В;W;W;W',
 'EXAM302',
 'EXAM302',
],
'303':[
 'JP@31@С;MET@24@Б;W;BAS@30@Ч',
 'MULT@22@П;MP@21@Ш;JP@31@С;W',
 'LIFE@32@Р;LEGAL@32@Р;W;PRA@42@В',
 'MET@24@Б;N@41@Я;MP@21@Ш;W',
 'LIFE@32@Р;JP@31@С;JP@31@С;W',
 'LEGAL@32@Р;F@с/з@Со;N@41@Я',
],
'304':[
 'MET@24@Б;N@41@Я;JP@31@С;W',
 'RLE@49@Ки;JP@31@С;W;LIFE@32@Р',
 'W;N@41@Я;LEGAL@32@Р;BAS@30@Ч',
 'JP@31@С;INSM@40@К;W;PRA@42@В',
 'JP@31@С;LIFE@32@Р;LEGAL@32@Р;W',
 'RLE@49@Ки;INSM@40@К;F@с/з@Со',
],
}
# Дополнительный преподаватель для приборного оборудования однодвигательного ВС.
T['Пш']='Пшеничников'
notes={
'EXAM301':'Подготовка к экзамену по самолёту, силовым установкам и авиационному радиоэлектронному оборудованию многодвигательного воздушного судна',
'EXAM302':'Подготовка к экзамену по аэродинамике, лётной эксплуатации и аварийно-спасательной подготовке многодвигательного воздушного судна',
}
weekStart=datetime.date(2026,12,7)
data={
 'schemaVersion':2,'weekStart':'2026-12-07','weekEnd':'2026-12-12','academicWeek':15,'specialty':'25.02.04',
 'source':{'kind':'photo','originalWeekText':'с 07 по 12 декабря 2026 года',
 'description':'Десять фотографий 2643–2652 от 4 декабря 2026 года. Группы 101–105, 201–205, 301–304. 305-я не заполнена.',
 'photos':[f'{n}.jpg' for n in range(2643,2653)],
 'reviewNotes':['Для 301-й и 302-й групп 11–12 декабря обозначена подготовка к экзаменам без номеров пар, преподавателей и кабинетов. Сохранена как примечание к целому дню, расписание не выдумано.',
 'СРПБЗ не расшифровано: на снимках дано только сокращение.',
 'В расписании младших курсов одновременно указываются физкультура и самоподготовка для разных потоков; запись по подгруппам сохранена как два варианта.',
 'Киселёв ведёт РЛЭ у 304-й группы; это подтверждённое обычное назначение, а не аномалия.']},
 'missingGroups':['305'],'groups':{}
}
def parse_part(raw):
 c,*other=raw.split('@')
 if c not in S: raise ValueError(f'unknown subject {c}')
 r=other[0] if len(other)>0 else None
 t=T.get(other[1]) if len(other)>1 else None
 if len(other)>1 and other[1]!='-' and not t: raise ValueError(f'unknown teacher {other[1]}')
 return dict(subject=S[c],room=None if r in ('-','с/п',None) else r, teacher=t,
            **({'teacherId':teacherids[t]} if t else {}),
            subjectId='activity-self-study' if c=='W' else subjectids.get(S[c], 'subject-'+re.sub(r'[^a-z0-9]+','-',S[c].lower().translate(str.maketrans({'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'yo','ж':'zh','з':'z','и':'i','й':'y','к':'k','л':'l','м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'kh','ц':'ts','ч':'ch','ш':'sh','щ':'shch','ъ':'','ы':'y','ь':'','э':'e','ю':'yu','я':'ya'}))).strip('-')),
            kind='self_study' if c=='W' else 'lesson')
for grp,rows in DATA.items():
 assert len(rows)==6,(grp,len(rows))
 out={'course':int(grp)//100,'description':'Cessna-172S' + (' / Da-42' if int(grp)>=300 else ''),'days':{}}
 for di,raw in enumerate(rows):
  date=(weekStart+datetime.timedelta(days=di)).isoformat()
  if raw in notes:
   out['days'][date]={'lessons':[], 'note':notes[raw], 'noteKind':'exam_preparation'}
   continue
  arr=[]
  for number,chunk in enumerate(raw.split(';'),1):
   if '~' in chunk:
    variants=[parse_part(x) for x in chunk.split('~')]
    val={'id':f'{grp}-{date}-{number}','number':number,'kind':'split','variants':variants,
    'subject':' / '.join(v['subject'] for v in variants), 'subjectIds':[v['subjectId'] for v in variants],
    'teacher':' / '.join(v['teacher'] or '—' for v in variants),'teacherIds':[v['teacherId'] for v in variants if v.get('teacherId')],
    'room':' / '.join(v['room'] or 'с/п' for v in variants)}
   else:
    val={'id':f'{grp}-{date}-{number}', 'number':number, **parse_part(chunk)}
   arr.append(val)
  assert all(x['number']==idx for idx,x in enumerate(arr,1))
  out['days'][date]={'lessons':arr}
 data['groups'][grp]=out
p=ROOT/'data/weeks/2026-12-07.json';p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n','utf-8')
mp=ROOT/'data/weeks/manifest.json'
m=json.loads(mp.read_text('utf-8'))
m=[e for e in m if e['weekStart']!='2026-12-07']
m.append({'weekStart':'2026-12-07','weekEnd':'2026-12-12','academicWeek':15,'file':'data/weeks/2026-12-07.json'})
m.sort(key=lambda e:e['weekStart']);mp.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n','utf-8')
print('groups',len(data['groups']),'days',sum(len(g['days']) for g in data['groups'].values()),'rows',sum(len(day['lessons']) for g in data['groups'].values() for day in g['days'].values()),'special notes',sum(bool(day.get('note')) for g in data['groups'].values() for day in g['days'].values()))
