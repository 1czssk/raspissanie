#!/usr/bin/env python3
"""Import the photographed timetable for 14–19 Dec 2026 and assessment dates through 23 Dec."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent.parent

def lesson(g,date,n,subject,teacher=None,room=None,subject_id=None,teacher_id=None,kind='lesson'):
    x={'id':f'{g}-{date}-{n}','number':n,'kind':kind,'subject':subject,'room':room,'teacher':teacher}
    if subject_id:x['subjectId']=subject_id
    if teacher_id:x['teacherId']=teacher_id
    return x

def all_day(g,date,subject,room=None,subject_id=None):
    return lesson(g,date,1,subject,None,room,subject_id,None,'all_day')

def split(g,date,n,variants):
    v=[]
    for subject,teacher,room,sid,tid in variants:
        item={'subject':subject,'teacher':teacher,'room':room}
        if sid:item['subjectId']=sid
        if tid:item['teacherId']=tid
        v.append(item)
    return {'id':f'{g}-{date}-{n}','number':n,'kind':'split','subject':' / '.join(x['subject'] for x in v),'teacher':' / '.join(x['teacher'] for x in v),'room':' / '.join(x['room'] or '' for x in v),'variants':v}

D=lambda day:f'2026-12-{day:02d}'
G={}
def add(g,day,*items):
    G.setdefault(g,{'course':int(g[0]),'description':'Cessna-172S' if g[0] in '12' else 'Cessna-172S / Da-42','days':{}})
    G[g]['days'][D(day)]={'lessons':list(items)}

# 1st course: 101–105
# Group 101
add('101',14,
 lesson('101',D(14),1,'Основы экономики','Ребенок','32','subject-economics-fundamentals','teacher-rebenok'),
 lesson('101',D(14),2,'НРТС','Чижов','30',None,'teacher-chizhov'),
 split('101',D(14),3,[('Иностранный язык','Батагралиева','33','subject-foreign-language','teacher-batagralieva'),('Иностранный язык','Салтыкова','31','subject-foreign-language','teacher-saltykova')]),
 lesson('101',D(14),4,'Самоподготовка',kind='self_study'))
add('101',15,
 lesson('101',D(15),1,'НРТС','Чижов','30',None,'teacher-chizhov'),
 lesson('101',D(15),2,'Приборное оборудование однодвигательного воздушного судна','Пшеничников','35','subject-singleengine-aircraft-instruments','teacher-pshenichnikov'),
 split('101',D(15),3,[('Информатика','Жданова','37','subject-informatika','teacher-zhdanova'),('Физическая подготовка','Сотников','с/з','subject-physical-training','teacher-sotnikov')]),
 lesson('101',D(15),4,'Самоподготовка',kind='self_study'))
add('101',16,
 lesson('101',D(16),1,'Воздушная навигация','Володько','42','subject-air-navigation','teacher-volodko'),
 lesson('101',D(16),2,'Техническая механика','Чижов','30','subject-technical-mechanics','teacher-chizhov'),
 split('101',D(16),3,[('Физическая подготовка','Сотников','с/з','subject-physical-training','teacher-sotnikov'),('Информатика','Жданова','37','subject-informatika','teacher-zhdanova')]),
 lesson('101',D(16),4,'Самоподготовка',kind='self_study'))
add('101',17,
 lesson('101',D(17),1,'Приборное оборудование однодвигательного воздушного судна','Пшеничников','35','subject-singleengine-aircraft-instruments','teacher-pshenichnikov'),
 split('101',D(17),2,[('Инженерная графика','Бражникова','24','subject-engineering-drawing','teacher-brazhnikova'),('Информатика','Жданова','37','subject-informatika','teacher-zhdanova')]),
 lesson('101',D(17),3,'Основы экономики','Ребенок','32','subject-economics-fundamentals','teacher-rebenok'),
 lesson('101',D(17),4,'Самоподготовка',kind='self_study'))
add('101',18,
 lesson('101',D(18),1,'Однодвигательный самолёт и его системы','Пелешко','22','subject-singleengine-aircraft-systems','teacher-peleshko'),
 split('101',D(18),2,[('Информатика','Жданова','37','subject-informatika','teacher-zhdanova'),('Инженерная графика','Бражникова','24','subject-engineering-drawing','teacher-brazhnikova')]),
 lesson('101',D(18),3,'Воздушная навигация','Володько','42','subject-air-navigation','teacher-volodko'),
 lesson('101',D(18),4,'Самоподготовка',kind='self_study'))
add('101',19,
 lesson('101',D(19),1,'Двигатель самолёта Cessna-172S','Широцкий','21','subject-cessna-172s-engine','teacher-shirotskiy'),
 lesson('101',D(19),2,'Планирование полётов по ПВП','Володько','42','subject-flight-planning-vfr','teacher-volodko'),
 lesson('101',D(19),3,'Аэродинамика и динамика полёта','Лифарь','23','subject-aerodynamics-flight-dynamics','teacher-lifar'))

# Group 102
add('102',14,
 split('102',D(14),1,[('Информатика','Жданова','37','subject-informatika','teacher-zhdanova'),('Физическая подготовка','Сотников','с/з','subject-physical-training','teacher-sotnikov')]),
 lesson('102',D(14),2,'Основы экономики','Ребенок','32','subject-economics-fundamentals','teacher-rebenok'),
 lesson('102',D(14),3,'Аэродинамика и динамика полёта','Лифарь','23','subject-aerodynamics-flight-dynamics','teacher-lifar'),
 lesson('102',D(14),4,'Самоподготовка',kind='self_study'))
add('102',15,
 split('102',D(15),1,[('Иностранный язык','Батагралиева','33','subject-foreign-language','teacher-batagralieva'),('Иностранный язык','Салтыкова','31','subject-foreign-language','teacher-saltykova')]),
 lesson('102',D(15),2,'Однодвигательный самолёт и его системы','Пелешко','22','subject-singleengine-aircraft-systems','teacher-peleshko'),
 lesson('102',D(15),3,'Приборное оборудование однодвигательного воздушного судна','Пшеничников','35','subject-singleengine-aircraft-instruments','teacher-pshenichnikov'),
 lesson('102',D(15),4,'Самоподготовка',kind='self_study'))
add('102',16,
 split('102',D(16),1,[('Физическая подготовка','Сотников','с/з','subject-physical-training','teacher-sotnikov'),('Информатика','Жданова','37','subject-informatika','teacher-zhdanova')]),
 lesson('102',D(16),2,'Воздушная навигация','Володько','42','subject-air-navigation','teacher-volodko'),
 lesson('102',D(16),3,'Техническая механика','Чижов','30','subject-technical-mechanics','teacher-chizhov'),
 lesson('102',D(16),4,'Самоподготовка',kind='self_study'))
add('102',17,
 lesson('102',D(17),1,'Основы экономики','Ребенок','32','subject-economics-fundamentals','teacher-rebenok'),
 lesson('102',D(17),2,'Приборное оборудование однодвигательного воздушного судна','Пшеничников','35','subject-singleengine-aircraft-instruments','teacher-pshenichnikov'),
 split('102',D(17),3,[('Инженерная графика','Бражникова','24','subject-engineering-drawing','teacher-brazhnikova'),('Информатика','Жданова','37','subject-informatika','teacher-zhdanova')]),
 lesson('102',D(17),4,'Самоподготовка',kind='self_study'))
add('102',18,
 lesson('102',D(18),1,'Воздушная навигация','Володько','42','subject-air-navigation','teacher-volodko'),
 lesson('102',D(18),2,'Двигатель самолёта Cessna-172S','Широцкий','21','subject-cessna-172s-engine','teacher-shirotskiy'),
 split('102',D(18),3,[('Информатика','Жданова','37','subject-informatika','teacher-zhdanova'),('Инженерная графика','Бражникова','24','subject-engineering-drawing','teacher-brazhnikova')]),
 lesson('102',D(18),4,'Самоподготовка',kind='self_study'))
add('102',19,all_day('102',D(19),'Подготовка к экзамену по с-ту; двигателю и АнРЭО однодвигательного ВС'))

# Group 103
add('103',14,
 lesson('103',D(14),1,'НРТС','Чижов','30',None,'teacher-chizhov'),
 split('103',D(14),2,[('Иностранный язык','Батагралиева','33','subject-foreign-language','teacher-batagralieva'),('Иностранный язык','Салтыкова','31','subject-foreign-language','teacher-saltykova')]),
 lesson('103',D(14),3,'Основы экономики','Ребенок','32','subject-economics-fundamentals','teacher-rebenok'),
 lesson('103',D(14),4,'Самоподготовка',kind='self_study'))
add('103',15,
 lesson('103',D(15),1,'Приборное оборудование однодвигательного воздушного судна','Пшеничников','35','subject-singleengine-aircraft-instruments','teacher-pshenichnikov'),
 split('103',D(15),2,[('Информатика','Жданова','37','subject-informatika','teacher-zhdanova'),('Физическая подготовка','Сотников','с/з','subject-physical-training','teacher-sotnikov')]),
 lesson('103',D(15),3,'Однодвигательный самолёт и его системы','Пелешко','22','subject-singleengine-aircraft-systems','teacher-peleshko'),
 lesson('103',D(15),4,'Самоподготовка',kind='self_study'))
add('103',16,
 lesson('103',D(16),1,'Техническая механика','Чижов','30','subject-technical-mechanics','teacher-chizhov'),
 split('103',D(16),2,[('Физическая подготовка','Сотников','с/з','subject-physical-training','teacher-sotnikov'),('Информатика','Жданова','37','subject-informatika','teacher-zhdanova')]),
 lesson('103',D(16),3,'Воздушная навигация','Володько','42','subject-air-navigation','teacher-volodko'),
 lesson('103',D(16),4,'Самоподготовка',kind='self_study'))
add('103',17,
 split('103',D(17),1,[('Инженерная графика','Бражникова','24','subject-engineering-drawing','teacher-brazhnikova'),('Информатика','Жданова','37','subject-informatika','teacher-zhdanova')]),
 lesson('103',D(17),2,'Основы экономики','Ребенок','32','subject-economics-fundamentals','teacher-rebenok'),
 lesson('103',D(17),3,'Приборное оборудование однодвигательного воздушного судна','Пшеничников','35','subject-singleengine-aircraft-instruments','teacher-pshenichnikov'),
 lesson('103',D(17),4,'Самоподготовка',kind='self_study'))
add('103',18,
 split('103',D(18),1,[('Информатика','Жданова','37','subject-informatika','teacher-zhdanova'),('Инженерная графика','Бражникова','24','subject-engineering-drawing','teacher-brazhnikova')]),
 lesson('103',D(18),2,'Воздушная навигация','Володько','42','subject-air-navigation','teacher-volodko'),
 lesson('103',D(18),3,'Двигатель самолёта Cessna-172S','Широцкий','21','subject-cessna-172s-engine','teacher-shirotskiy'),
 lesson('103',D(18),4,'Самоподготовка',kind='self_study'))
add('103',19,
 lesson('103',D(19),1,'Аэродинамика и динамика полёта','Лифарь','23','subject-aerodynamics-flight-dynamics','teacher-lifar'),
 lesson('103',D(19),2,'НРТС','Чижов','30',None,'teacher-chizhov'),
 lesson('103',D(19),3,'Планирование полётов по ПВП','Володько','42','subject-flight-planning-vfr','teacher-volodko'))

# Groups 104 and 105
add('104',14,
 lesson('104',D(14),1,'Воздушная навигация','Якунин','41','subject-air-navigation','teacher-yakunin'),
 lesson('104',D(14),2,'Аэродинамика и динамика полёта','Лифарь','23','subject-aerodynamics-flight-dynamics','teacher-lifar'),
 split('104',D(14),3,[('Физическая подготовка','Сотников','с/з','subject-physical-training','teacher-sotnikov'),('Инженерная графика','Бражникова','24','subject-engineering-drawing','teacher-brazhnikova')]),
 lesson('104',D(14),4,'Самоподготовка',kind='self_study'))
add('104',15,
 lesson('104',D(15),1,'Информатика','Жданова','37','subject-informatika','teacher-zhdanova'),
 lesson('104',D(15),2,'Техническая механика','Чижов','30','subject-technical-mechanics','teacher-chizhov'),
 lesson('104',D(15),3,'Приборное оборудование однодвигательного воздушного судна','Капустян','40','subject-singleengine-aircraft-instruments','teacher-kapustyan'),
 lesson('104',D(15),4,'Самоподготовка',kind='self_study'))
add('104',16,
 lesson('104',D(16),1,'Безопасность полётов','Понкрашёв','38','subject-flight-safety','teacher-ponkrashyov'),
 lesson('104',D(16),2,'Двигатель самолёта Cessna-172S','Широцкий','21','subject-cessna-172s-engine','teacher-shirotskiy'),
 lesson('104',D(16),3,'Основы экономики','Ребенок','32','subject-economics-fundamentals','teacher-rebenok'),
 lesson('104',D(16),4,'Самоподготовка',kind='self_study'))
add('104',17,
 lesson('104',D(17),1,'Воздушная навигация','Якунин','41','subject-air-navigation','teacher-yakunin'),
 split('104',D(17),2,[('Иностранный язык','Батагралиева','33','subject-foreign-language','teacher-batagralieva'),('Иностранный язык','Салтыкова','31','subject-foreign-language','teacher-saltykova')]),
 lesson('104',D(17),3,'НРТС','Чижов','30',None,'teacher-chizhov'),
 lesson('104',D(17),4,'Самоподготовка',kind='self_study'))
add('104',18,
 lesson('104',D(18),1,'Электротехника и электроника','Капустян','40','subject-electrical-engineering-electronics','teacher-kapustyan'),
 lesson('104',D(18),2,'Аэродинамика и динамика полёта','Лифарь','23','subject-aerodynamics-flight-dynamics','teacher-lifar'),
 lesson('104',D(18),3,'Однодвигательный самолёт и его системы','Пелешко','22','subject-singleengine-aircraft-systems','teacher-peleshko'),
 lesson('104',D(18),4,'Самоподготовка',kind='self_study'))
add('104',19,
 split('104',D(19),1,[('Инженерная графика','Бражникова','24','subject-engineering-drawing','teacher-brazhnikova'),('Физическая подготовка','Сотников','с/з','subject-physical-training','teacher-sotnikov')]),
 lesson('104',D(19),2,'Информатика','Жданова','37','subject-informatika','teacher-zhdanova'),
 lesson('104',D(19),3,'Приборное оборудование однодвигательного воздушного судна','Капустян','40','subject-singleengine-aircraft-instruments','teacher-kapustyan'),
 lesson('104',D(19),4,'Самоподготовка',kind='self_study'))

add('105',14,
 lesson('105',D(14),1,'Аэродинамика и динамика полёта','Лифарь','23','subject-aerodynamics-flight-dynamics','teacher-lifar'),
 split('105',D(14),2,[('Физическая подготовка','Сотников','с/з','subject-physical-training','teacher-sotnikov'),('Инженерная графика','Бражникова','24','subject-engineering-drawing','teacher-brazhnikova')]),
 lesson('105',D(14),3,'Информатика','Жданова','37','subject-informatika','teacher-zhdanova'),
 lesson('105',D(14),4,'Самоподготовка',kind='self_study'))
add('105',15,
 lesson('105',D(15),1,'Приборное оборудование однодвигательного воздушного судна','Капустян','40','subject-singleengine-aircraft-instruments','teacher-kapustyan'),
 lesson('105',D(15),2,'Воздушная навигация','Якунин','41','subject-air-navigation','teacher-yakunin'),
 lesson('105',D(15),3,'Техническая механика','Чижов','30','subject-technical-mechanics','teacher-chizhov'),
 lesson('105',D(15),4,'Самоподготовка',kind='self_study'))
add('105',16,
 lesson('105',D(16),1,'Двигатель самолёта Cessna-172S','Широцкий','21','subject-cessna-172s-engine','teacher-shirotskiy'),
 lesson('105',D(16),2,'Основы экономики','Ребенок','32','subject-economics-fundamentals','teacher-rebenok'),
 lesson('105',D(16),3,'Безопасность полётов','Понкрашёв','38','subject-flight-safety','teacher-ponkrashyov'),
 lesson('105',D(16),4,'Самоподготовка',kind='self_study'))
add('105',17,
 split('105',D(17),1,[('Иностранный язык','Батагралиева','33','subject-foreign-language','teacher-batagralieva'),('Иностранный язык','Салтыкова','31','subject-foreign-language','teacher-saltykova')]),
 lesson('105',D(17),2,'НРТС','Чижов','30',None,'teacher-chizhov'),
 lesson('105',D(17),3,'Воздушная навигация','Якунин','41','subject-air-navigation','teacher-yakunin'),
 lesson('105',D(17),4,'Самоподготовка',kind='self_study'))
add('105',18,
 lesson('105',D(18),1,'Аэродинамика и динамика полёта','Лифарь','23','subject-aerodynamics-flight-dynamics','teacher-lifar'),
 lesson('105',D(18),2,'Однодвигательный самолёт и его системы','Пелешко','22','subject-singleengine-aircraft-systems','teacher-peleshko'),
 lesson('105',D(18),3,'Электротехника и электроника','Капустян','40','subject-electrical-engineering-electronics','teacher-kapustyan'),
 lesson('105',D(18),4,'Самоподготовка',kind='self_study'))
add('105',19,
 lesson('105',D(19),1,'Приборное оборудование однодвигательного воздушного судна','Капустян','40','subject-singleengine-aircraft-instruments','teacher-kapustyan'),
 split('105',D(19),2,[('Инженерная графика','Бражникова','24','subject-engineering-drawing','teacher-brazhnikova'),('Физическая подготовка','Сотников','с/з','subject-physical-training','teacher-sotnikov')]),
 lesson('105',D(19),3,'Информатика','Жданова','37','subject-informatika','teacher-zhdanova'),
 lesson('105',D(19),4,'Самоподготовка',kind='self_study'))

# 2nd course: the assessment timetable is represented as one all-day item per date.
prep=lambda g,day,consult=False: all_day(g,D(day),'Подготовка · консультация' if consult else 'Подготовка')
exam=lambda g,day,subject,room,sid=None: all_day(g,D(day),'Экзамен: '+subject,room,sid)
for g,events in {
 '201':[(14,'p',False),(15,'p',True),(16,'e','Воздушное право','49','subject-aviation-law'),(17,'p',False),(18,'p',True),(19,'e','Подготовка авиа/персонала в области ЧФ','48',None)],
 '202':[(14,'p',False),(15,'p',True),(16,'e','Подготовка авиа/персонала в области ЧФ','48',None),(17,'p',False),(18,'p',True),(19,'e','Воздушное право','49','subject-aviation-law')],
 '203':[(14,'p',True),(15,'e','Воздушное право','49','subject-aviation-law'),(16,'p',False),(17,'p',True),(18,'e','Подготовка авиа/персонала в области ЧФ','48',None),(19,'p',True)],
 '204':[(14,'p',True),(15,'e','Подготовка авиа/персонала в области ЧФ','48',None),(16,'p',False),(17,'p',True),(18,'e','Аварийно-спасательная подготовка','38','subject-emergency-rescue-training'),(19,'p',True)],
 '205':[(14,'p',True),(15,'e','Аварийно-спасательная подготовка','38','subject-emergency-rescue-training'),(16,'p',False),(17,'p',True),(18,'e','Воздушное право','49','subject-aviation-law'),(19,'p',True)],
}.items():
    for item in events:
        day,typ,*rest=item
        if typ=='p':add(g,day,prep(g,day,rest[0]))
        else:add(g,day,exam(g,day,rest[0],rest[1],rest[2]))

# 3rd course: exams and preparation for 301/302, normal classes for 303/304.
exam301='с-ту; с/у и АиРЭО м/д ВС'
exam302='а/д, м/ц; ЛЭ; АСО м/д ВС'
add('301',14,all_day('301',D(14),'Экзамен: Самолёт; С/установка; АиРЭО м/д ВС','22; 21; 40'))
G['301']['days'][D(14)]['lessons'][0]['reviewNote']='В недельном расписании указаны классы 22; 21; 40, а в отдельном листе аттестации — 22; 21; 35. Оставлено значение из недельного расписания; требуется сверка.'
add('301',15,all_day('301',D(15),'Подготовка'))
add('301',16,all_day('301',D(16),'Подготовка · консультация'))
add('301',17,all_day('301',D(17),'Экзамен: А/динамика, м/ц; ЛЭ; АСО м/д ВС','42; 38'))
add('301',18,
 lesson('301',D(18),1,'Иностранный язык в профессиональной деятельности','Салтыкова','31','subject-professional-foreign-language','teacher-saltykova'),
 lesson('301',D(18),2,'Общий курс беспилотных транспортных систем','Чижов','30','subject-unmanned-aircraft-systems','teacher-chizhov'),
 lesson('301',D(18),3,'Безопасность жизнедеятельности','Ребенок','32','subject-life-safety','teacher-rebenok'))
add('301',19,
 lesson('301',D(19),1,'Правовое обеспечение профессиональной деятельности','Ребенок','32','subject-professional-legal-support','teacher-rebenok'),
 lesson('301',D(19),2,'Иностранный язык в профессиональной деятельности','Салтыкова','31','subject-professional-foreign-language','teacher-saltykova'),
 lesson('301',D(19),3,'Общий курс беспилотных транспортных систем','Чижов','30','subject-unmanned-aircraft-systems','teacher-chizhov'))
add('302',14,all_day('302',D(14),'Экзамен: А/динамика, м/ц; ЛЭ; АСО м/д ВС','42; 38'))
add('302',15,all_day('302',D(15),'Подготовка'))
add('302',16,all_day('302',D(16),'Подготовка · консультация'))
add('302',17,all_day('302',D(17),'Экзамен: Самолёт; С/установка; АиРЭО м/д ВС','22; 21; 40'))
G['302']['days'][D(17)]['lessons'][0]['reviewNote']='В недельном расписании указаны классы 22; 21; 40, а в отдельном листе аттестации — 22; 21; 35. Оставлено значение из недельного расписания; требуется сверка.'
add('302',18,
 lesson('302',D(18),1,'Безопасность жизнедеятельности','Ребенок','32','subject-life-safety','teacher-rebenok'),
 lesson('302',D(18),2,'Иностранный язык в профессиональной деятельности','Салтыкова','31','subject-professional-foreign-language','teacher-saltykova'),
 lesson('302',D(18),3,'Общий курс беспилотных транспортных систем','Чижов','30','subject-unmanned-aircraft-systems','teacher-chizhov'))
add('302',19,
 lesson('302',D(19),1,'Общий курс беспилотных транспортных систем','Чижов','30','subject-unmanned-aircraft-systems','teacher-chizhov'),
 lesson('302',D(19),2,'Правовое обеспечение профессиональной деятельности','Ребенок','32','subject-professional-legal-support','teacher-rebenok'),
 lesson('302',D(19),3,'Иностранный язык в профессиональной деятельности','Салтыкова','31','subject-professional-foreign-language','teacher-saltykova'))

add('303',14,
 lesson('303',D(14),1,'Метрология, стандартизация и сертификация','Бражникова','24','subject-metrology-standardization-certification','teacher-brazhnikova'),
 lesson('303',D(14),2,'Воздушная навигация','Якунин','41','subject-air-navigation','teacher-yakunin'),
 lesson('303',D(14),3,'Общий курс беспилотных транспортных систем','Чижов','30','subject-unmanned-aircraft-systems','teacher-chizhov'))
add('303',15,
 lesson('303',D(15),1,'Правовое обеспечение профессиональной деятельности','Ребенок','32','subject-professional-legal-support','teacher-rebenok'),
 lesson('303',D(15),2,'Безопасность жизнедеятельности','Ребенок','32','subject-life-safety','teacher-rebenok'),
 lesson('303',D(15),3,'Иностранный язык в профессиональной деятельности','Салтыкова','31','subject-professional-foreign-language','teacher-saltykova'),
 lesson('303',D(15),4,'Самоподготовка',kind='self_study'))
add('303',16,
 lesson('303',D(16),1,'Иностранный язык в профессиональной деятельности','Салтыкова','31','subject-professional-foreign-language','teacher-saltykova'),
 lesson('303',D(16),2,'Иностранный язык в профессиональной деятельности','Салтыкова','31','subject-professional-foreign-language','teacher-saltykova'),
 lesson('303',D(16),3,'Приборное оборудование многодвигательного воздушного судна','Капустян','40','subject-multiengine-aircraft-instruments','teacher-kapustyan'),
 lesson('303',D(16),4,'Самоподготовка',kind='self_study'))
add('303',17,
 lesson('303',D(17),1,'Общий курс беспилотных транспортных систем','Чижов','30','subject-unmanned-aircraft-systems','teacher-chizhov'),
 lesson('303',D(17),2,'Воздушная навигация','Якунин','41','subject-air-navigation','teacher-yakunin'),
 lesson('303',D(17),3,'Физическая подготовка','Сотников','с/з','subject-physical-training','teacher-sotnikov'),
 lesson('303',D(17),4,'Самоподготовка',kind='self_study'))
add('303',18,
 lesson('303',D(18),1,'Силовые установки многодвигательного воздушного судна','Широцкий','21','subject-multiengine-aircraft-powerplants','teacher-shirotskiy'),
 lesson('303',D(18),2,'Приборное оборудование многодвигательного воздушного судна','Капустян','40','subject-multiengine-aircraft-instruments','teacher-kapustyan'),
 lesson('303',D(18),3,'Иностранный язык в профессиональной деятельности','Салтыкова','31','subject-professional-foreign-language','teacher-saltykova'),
 lesson('303',D(18),4,'Самоподготовка',kind='self_study'))
add('303',19,
 lesson('303',D(19),1,'Практическая аэродинамика многодвигательного воздушного судна','Володько','42','subject-multiengine-practical-aerodynamics','teacher-volodko'),
 lesson('303',D(19),2,'Многодвигательный самолёт и его системы','Пелешко','22','subject-multiengine-aircraft-systems','teacher-peleshko'),
 lesson('303',D(19),3,'Безопасность жизнедеятельности','Ребенок','32','subject-life-safety','teacher-rebenok'),
 lesson('303',D(19),4,'Самоподготовка',kind='self_study'))

# Group 304: the self-study row on Monday appears before the final legal-support class in the source.
add('304',14,
 lesson('304',D(14),1,'Иностранный язык в профессиональной деятельности','Салтыкова','31','subject-professional-foreign-language','teacher-saltykova'),
 lesson('304',D(14),2,'Лётная эксплуатация многодвигательного воздушного судна','Киселёв','49','subject-multiengine-aircraft-operation','teacher-kiselyov'),
 lesson('304',D(14),3,'Самоподготовка',kind='self_study'),
 lesson('304',D(14),4,'Правовое обеспечение профессиональной деятельности','Ребенок','32','subject-professional-legal-support','teacher-rebenok'))
add('304',15,
 lesson('304',D(15),1,'Практическая аэродинамика многодвигательного воздушного судна','Володько','42','subject-multiengine-practical-aerodynamics','teacher-volodko'),
 lesson('304',D(15),2,'Иностранный язык в профессиональной деятельности','Салтыкова','31','subject-professional-foreign-language','teacher-saltykova'),
 lesson('304',D(15),3,'Безопасность жизнедеятельности','Ребенок','32','subject-life-safety','teacher-rebenok'),
 lesson('304',D(15),4,'Самоподготовка',kind='self_study'))
add('304',16,
 lesson('304',D(16),1,'Правовое обеспечение профессиональной деятельности','Ребенок','32','subject-professional-legal-support','teacher-rebenok'),
 lesson('304',D(16),2,'Приборное оборудование многодвигательного воздушного судна','Капустян','40','subject-multiengine-aircraft-instruments','teacher-kapustyan'),
 lesson('304',D(16),3,'Иностранный язык в профессиональной деятельности','Салтыкова','31','subject-professional-foreign-language','teacher-saltykova'),
 lesson('304',D(16),4,'Самоподготовка',kind='self_study'))
add('304',17,
 lesson('304',D(17),1,'Лётная эксплуатация многодвигательного воздушного судна','Киселёв','49','subject-multiengine-aircraft-operation','teacher-kiselyov'),
 lesson('304',D(17),2,'Физическая подготовка','Сотников','с/з','subject-physical-training','teacher-sotnikov'),
 lesson('304',D(17),3,'Иностранный язык в профессиональной деятельности','Салтыкова','31','subject-professional-foreign-language','teacher-saltykova'),
 lesson('304',D(17),4,'Самоподготовка',kind='self_study'))
add('304',18,
 lesson('304',D(18),1,'Общий курс беспилотных транспортных систем','Чижов','30','subject-unmanned-aircraft-systems','teacher-chizhov'),
 lesson('304',D(18),2,'Безопасность жизнедеятельности','Ребенок','32','subject-life-safety','teacher-rebenok'),
 lesson('304',D(18),3,'Воздушная навигация','Якунин','41','subject-air-navigation','teacher-yakunin'),
 lesson('304',D(18),4,'Самоподготовка',kind='self_study'))
add('304',19,
 lesson('304',D(19),1,'Иностранный язык в профессиональной деятельности','Салтыкова','31','subject-professional-foreign-language','teacher-saltykova'),
 lesson('304',D(19),2,'Приборное оборудование многодвигательного воздушного судна','Капустян','40','subject-multiengine-aircraft-instruments','teacher-kapustyan'),
 lesson('304',D(19),3,'Многодвигательный самолёт и его системы','Пелешко','22','subject-multiengine-aircraft-systems','teacher-peleshko'))

# Week 16
week16={'schemaVersion':2,'weekStart':'2026-12-14','weekEnd':'2026-12-19','academicWeek':16,'specialty':'25.02.04',
 'source':{'kind':'photo','originalWeekText':'с 14 по 19 декабря 2026 года','description':'Фотографии расписания 2846–2852: группы 101–105 и 301–304; промежуточная аттестация 201–205 и 301–302.','photos':['2846.jpg','2847.jpg','2848.jpg','2849.jpg','2850.jpg','2851.jpg','2852.jpg'],
 'reviewNotes':['Группа 305 на листах не заполнена.','Сокращение «НРТС» сохранено без расшифровки по просьбе пользователя.','Экзамены и подготовка к ним для 201–205 и 301–302 внесены как отдельные события на весь день.','В группе 303 на 16 декабря дважды напечатана запись по иностранному языку; обе строки сохранены.','Для экзамена 301 14.12 и 302 17.12 недельное расписание указывает класс 40, отдельный лист аттестации — 35; сохранено значение 40 из недельного расписания и добавлено предупреждение.','В группе 102 на 19 декабря указана подготовка к экзамену по с-ту, двигателю и АнРЭО однодвигательного ВС; сохранена как событие на весь день.']},
 'missingGroups':['305'],'groups':G}

# Week 17 contains only the remaining assessment dates shown on the 201–205 sheet.
G17={}
def add17(g,day,entry):
    G17.setdefault(g,{'course':2,'description':'Cessna-172S','days':{}})
    G17[g]['days'][f'2026-12-{day:02d}']={'lessons':[entry]}
for g,events in {
 '201':[(21,'Подготовка',None),(22,'Подготовка · консультация',None),(23,'Экзамен: Аварийно-спасательная подготовка','49')],
 '202':[(21,'Подготовка · консультация',None),(22,'Экзамен: Аварийно-спасательная подготовка','49')],
 '203':[(21,'Экзамен: Аварийно-спасательная подготовка','38')],
 '204':[(21,'Экзамен: Воздушное право','49')],
 '205':[(21,'Экзамен: Подготовка авиа/персонала в области ЧФ','48')],
}.items():
    for day,subject,room in events:
        entry=lesson(g,f'2026-12-{day:02d}',1,subject,None,room,'subject-emergency-rescue-training' if 'Аварийно' in subject else ('subject-aviation-law' if 'Воздушное право' in subject else None),None,'all_day')
        add17(g,day,entry)
week17={'schemaVersion':2,'weekStart':'2026-12-21','weekEnd':'2026-12-26','academicWeek':17,'specialty':'25.02.04',
 'source':{'kind':'photo','originalWeekText':'расписание промежуточной аттестации по 23 декабря 2026 года','description':'Остаток расписания промежуточной аттестации для групп 201–205. Другие группы на этом листе не указаны.','photos':['2852.jpg'],
 'reviewNotes':['В эту неделю внесены только события 201–205, указанные на листе аттестации до 23 декабря. Данные для остальных групп отсутствуют.']},
 'missingGroups':[g for g in [f'{c}{n:02d}' for c in range(1,4) for n in range(1,6)] if g not in G17], 'groups':G17}

for name,data in [('2026-12-14',week16),('2026-12-21',week17)]:
    (ROOT/'data'/'weeks'/f'{name}.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n','utf-8')
manifest_path=ROOT/'data/weeks/manifest.json'
manifest=json.loads(manifest_path.read_text('utf-8'))
manifest=[m for m in manifest if m['weekStart'] not in ('2026-12-14','2026-12-21')]
manifest.extend([
 {'weekStart':'2026-12-14','weekEnd':'2026-12-19','academicWeek':16,'file':'data/weeks/2026-12-14.json'},
 {'weekStart':'2026-12-21','weekEnd':'2026-12-26','academicWeek':17,'file':'data/weeks/2026-12-21.json'}
])
manifest.sort(key=lambda x:x['weekStart'])
manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n','utf-8')

# Register one subject visible on the 101–103 Saturday timetable.
sp=ROOT/'data/subjects.json'; subjects=json.loads(sp.read_text('utf-8'))
items=subjects['subjects']
if not any(x['id']=='subject-flight-planning-vfr' for x in items):
    items.append({'id':'subject-flight-planning-vfr','name':'Планирование полётов по ПВП','aliases':[],'teachers':[{'teacherId':'teacher-volodko','lessonCount':1}]})
    items.sort(key=lambda x:x['name'].lower())
sp.write_text(json.dumps(subjects,ensure_ascii=False,indent=2)+'\n','utf-8')
print('Created week 16 with',len(week16['groups']),'groups and week 17 with',len(week17['groups']),'groups')
