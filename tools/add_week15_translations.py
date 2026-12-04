#!/usr/bin/env python3
"""Локализация новых дисциплин недели 15. Нерасшифрованные сокращения сохраняются."""
from pathlib import Path
import json
p=Path(__file__).resolve().parents[1]/'data/i18n.json'
d=json.loads(p.read_text('utf-8'))
# Язык: [Воздушное судно и его системы, Маркетинговая деятельность]
phrases={
'ru':['Воздушное судно и его системы','Маркетинговая деятельность'],
'en':['Aircraft and Its Systems','Marketing Activities'],
'bg':['Въздухоплавателно средство и неговите системи','Маркетингова дейност'],
'bxr':['Агаарта ниидэдэг онгосо ба тэрэнэй системэнүүд','Маркетингын ажал'],
'cy':['Yr awyren a’i systemau','Gweithgareddau marchnata'],
'hu':['Légi jármű és rendszerei','Marketingtevékenység'],
'el':['Αεροσκάφος και τα συστήματά του','Δραστηριότητες μάρκετινγκ'],
'da':['Luftfartøjet og dets systemer','Markedsføringsaktiviteter'],
'ru-pre':['Аэропланъ и его устройство','Торгово-сбытовая дѣятельность'],
'ru-old':['Лѣтучее судно и хитрости устроенїя его','Торговый промыслъ да купеческія хитрости'],
'ga':['Aerárthach agus a chórais','Gníomhaíochtaí margaíochta'],
'is':['Loftfar og kerfi þess','Markaðsstarfsemi'],
'es':['Aeronave y sus sistemas','Actividades de mercadotecnia'],
'it':['Aeromobile e i suoi sistemi','Attività di marketing'],
'tlh':['muD Duj patmey','ngevmeH Qu’'],
'ko-N':['항공기와 그 계통','판매선전활동'],
'ko-S':['항공기와 그 시스템','마케팅 활동'],
'la':['Aeronavis et systemata eius','Opera mercatoria'],
'lv':['Gaisa kuģis un tā sistēmas','Mārketinga darbība'],
'lt':['Orlaivis ir jo sistemos','Rinkodaros veikla'],
'mk':['Воздухоплов и неговите системи','Маркетинг активности'],
'mt':['Inġenju tal-ajru u s-sistemi tiegħu','Attivitajiet ta’ kummerċjalizzazzjoni'],
'isv':['Lětadlo i jego sistemy','Marketingova dějateljnost'],
'de':['Luftfahrzeug und seine Systeme','Marketingaktivitäten'],
'nl':['Luchtvaartuig en zijn systemen','Marketingactiviteiten'],
'ns84':['Воздсуд и его системы','Торгдел'],
'no':['Luftfartøyet og dets systemer','Markedsføringsaktiviteter'],
'pl':['Statek powietrzny i jego systemy','Działalność marketingowa'],
'pt':['Aeronave e os seus sistemas','Atividades de marketing'],
'ro':['Aeronava și sistemele sale','Activități de marketing'],
'sk':['Lietadlo a jeho systémy','Marketingové činnosti'],
'sl':['Zrakoplov in njegovi sistemi','Trženjske dejavnosti'],
'tok':['ilo tawa kon en ilo ona','pali pi esun sona'],
'fi':['Ilma-alus ja sen järjestelmät','Markkinointitoiminta'],
'fr':['Aéronef et ses systèmes','Activités de marketing'],
'hr':['Zrakoplov i njegovi sustavi','Marketinške aktivnosti'],
'cnr':['Vazduhoplov i njegovi sistemi','Marketinške aktivnosti'],
'cs':['Letadlo a jeho systémy','Marketingová činnost'],
'sv':['Luftfartyg och dess system','Marknadsföringsverksamhet'],
'gd':['Itealan agus na siostaman aige','Gnìomhan margaidheachd'],
'eo':['Aviadilo kaj ĝiaj sistemoj','Merkataj agadoj'],
'et':['Õhusõiduk ja selle süsteemid','Turundustegevus'],
'ja':['航空機とそのシステム','マーケティング活動'],
}
assert set(phrases)==set(d['translations']),(set(d['translations'])-set(phrases))
for loc,(aircraft,marketing) in phrases.items():
 s=d['translations'][loc]['subjects']
 s['subject-vozdushnoe-sudno-i-ego-sistemy']=aircraft
 s['subject-marketingovaya-deyatelnost']=marketing
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n','utf-8')
print('Updated 2 new subjects across',len(phrases),'locales')
