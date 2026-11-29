import json,base64,sys
from kat import KAT
STAND="26.11.2026"
API=sys.argv[1] if len(sys.argv)>1 else "AUTO"
LAGE=[
"Arbeitsmarkt Deutschland, Oktober 2026: 2,955 Millionen Arbeitslose, Quote 6,3 Prozent, 44.000 mehr als ein Jahr zuvor. Die Zahl der Erwerbstätigen lag 211.000 unter dem Vorjahr. Die Bundesagentur sieht die wirtschaftlichen Rahmenbedingungen für eine Besserung noch nicht als ausreichend.",
"KI und Beschäftigung (IAB, Oktober 2026): Kein allgemeiner Einbruch in KI-nahen Berufen. Bei 20- bis 29-Jährigen schrumpfte die Beschäftigung in stark KI-exponierten Berufen aber stärker (minus 3,8 Prozent) als in den übrigen (minus 2,6 Prozent). Die Konjunkturschwäche wirkt laut IAB mehr als doppelt so stark wie KI. Ein Warnsignal zeigt sich im Verarbeitenden Gewerbe und in nicht akademischen Berufen.",
"Berufseinstieg (ifo, November 2026): Die Vollzeitbeschäftigung von 20- bis 24-Jährigen in Berufen, in denen KI viele Aufgaben übernehmen kann, fiel seit 2022 um 14 Prozent, von rund 279.000 auf 239.000.",
"Ersetzbarkeit (IAB): 38 Prozent der sozialversicherungspflichtig Beschäftigten arbeiten in Berufen, in denen mindestens 70 Prozent der Tätigkeiten schon technisch automatisierbar wären (2019 waren es 34 Prozent). Ob das tatsächlich passiert, hängt von Kosten, Recht und Akzeptanz ab.",
"KI-Einsatz in Betrieben: Jeder vierte Betrieb nutzte 2025 generative KI (IAB-Betriebspanel). Im Handwerk waren es laut Bitkom 4 Prozent, 84 Prozent der Handwerksbetriebe sehen KI noch nicht als Thema.",
"Roboter im Handwerk: Malerroboter streichen Wände und Decken bis 3,2 Meter Höhe selbstständig, Mauerroboter wie der WLTR schaffen bis zu 60 Quadratmeter Wand am Tag und starten 2026 in Deutschland in Pilotprojekte.",
"Neue Arbeit: Das Weltwirtschaftsforum erwartet bis 2030 weltweit 170 Millionen neue und 92 Millionen wegfallende Stellen, also 78 Millionen mehr. In Deutschland sind seit 2019 laut IAB rund 300 neue Berufe entstanden, etwa in 3D-Druck, Chatbot-Entwicklung und Solartechnik. KI-nahe Berufe wuchsen bei 30- bis 39-Jährigen sogar überdurchschnittlich.",
"Gut ausgebildete Arbeitslose: Die Arbeitslosenquote von Akademikern stieg 2025 auf 3,3 Prozent und damit erstmals seit 2007 über 3 Prozent. Ein Abschluss allein garantiert keinen Job.",
"Ausbildungsmarkt: Im Berichtsjahr 2025/26 wurden 469.000 Ausbildungsstellen gemeldet, 31.000 weniger als im Vorjahr.",
"Fachkräftemangel: 183 von 522 Berufsgruppen gelten 2026 als Engpassberufe, vor allem in Pflege, Erziehung, Therapie, Bau und Energie. Im 2. Quartal 2026 brach die Fachkräftenachfrage erstmals auch in IT und Ingenieurwesen ein.",
"Konjunktur und Weltlage: Die Gemeinschaftsdiagnose erwartet 1,3 Prozent Wachstum 2026 und 1,1 Prozent 2027. Treiber sind staatliche Investitionen in Infrastruktur und Verteidigung. US-Zölle und Konkurrenz aus China belasten Autoindustrie, Maschinenbau und Chemie.",
"Demografie: Die Babyboomer gehen in Rente. Das reißt Lücken in Handwerk, Pflege, Gesundheit, Bildung und öffentlichem Dienst. Ortsunabhängige Büro- und IT-Arbeit kann dagegen leichter ins Ausland verlagert werden."]
QUELLEN=[
["Bundesagentur für Arbeit: Arbeitsmarkt im Oktober 2026","https://www.arbeitsagentur.de/presse/2026-41-arbeitsmarkt-im-oktober-2026"],
["IAB-Forum: KI als Jobkiller für Berufseinsteiger? Entwarnung mit Vorbehalt (13.10.2026)","https://www.iab-forum.de/ki-als-jobkiller-fuer-berufseinsteiger-entwarnung-mit-vorbehalt"],
["ZDFheute: ifo-Analyse zu KI und Berufseinsteigern (9.11.2026)","https://www.zdfheute.de/wirtschaft/ki-arbeitsmarkt-ifo-analyse-berufseinsteiger-100.html"],
["IAB-Kurzbericht 5/2024: Substituierbarkeitspotenziale","https://doku.iab.de/kurzber/2024/kb2024-05.pdf"],
["IAB-Kurzbericht 8/2026: Jeder vierte Betrieb nutzt generative KI","https://doku.iab.de/kurzber/2026/kb2026-08.pdf"],
["Bitkom: Digitalisierung des Handwerks (Studienbericht 2025)","https://www.bitkom.org/sites/main/files/2026-01/bitkom-studienbericht-handwerk.pdf"],
["Handwerksblatt: Der Malerroboter von ConBotics","https://www.handwerksblatt.de/themen-specials/roboter-fuer-jedermann-themen-special/der-malerroboter-von-conbotics-als-dritter-arm-fuer-den-maler"],
["Deutsche Handwerks Zeitung: Mauerroboter WLTR","https://www.deutsche-handwerks-zeitung.de/?p=373832"],
["World Economic Forum: Future of Jobs Report 2025","https://www.weforum.org/press/2025/01/future-of-jobs-report-2025-78-million-new-job-opportunities-by-2030-but-urgent-upskilling-needed-to-prepare-workforces/"],
["Bundesagentur für Arbeit: Neue IAB-Daten zu neuen Berufen (2024)","https://www.arbeitsagentur.de/vor-ort/datei/substituierbarkeitspotenziale_ba199669.pdf"],
["Akademiker-Arbeitslosigkeit 2025","https://www.leinetal24.de/wirtschaft/berufseinstieg-335-000-akademiker-arbeitslos-ki-veraendert-den-zr-94489892.html"],
["Engpassberufe 2026","https://skill-sprinters.de/foerderungen/glossar/engpassberuf/"],
["Fachkräftenachfrage Q2 2026","https://www.boerse-express.com/news/articles/fachkraeftemangel-bricht-ein-it-und-ingenieurwesen-erstmals-betroffen-935440"],
["Gemeinschaftsdiagnose Herbst 2026 (DIW)","https://www.diw.de/de/diw_01.c.1020394.de/gemeinschaftsdiagnose_herbst_2026__aufschwung_mit_strukturproblemen_____finanzpolitik_auf_abwegen.html"],
["Börsen-Zeitung: Industrie, US-Zölle, Rüstung","https://www.boersen-zeitung.de/konjunktur-politik/deutsche-industrie-muss-weiter-darben"]]
jobs=json.load(open('jobs.json'))
raw=[[j['n'],j['k'],j['w'],j['v'],j['a'][:6]] for j in jobs]
kat={k:[v[0],v[1],v[2],v[3],v[4]] for k,v in KAT.items()}
def f64(w): return base64.b64encode(open(f'fontsrc/package/files/manrope-latin-{w}-normal.woff2','rb').read()).decode()
fonts="".join(f'@font-face{{font-family:Manrope;src:url(data:font/woff2;base64,{f64(w)}) format("woff2");font-weight:{r};font-display:swap}}' for w,r in [("400","400 500"),("700","600 700"),("800","800 900")])
t=open('template.html',encoding='utf-8').read()
t=t.replace('@font-face{font-family:Manrope;src:local("Manrope")}',fonts)
js=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
for k,v in {"__STAND__":STAND,"__API__":API,"__KAT__":js(kat),"__DATA__":js(raw),"__LAGE__":js(LAGE),"__QUELLEN__":js(QUELLEN)}.items():
    assert k in t,k; t=t.replace(k,v)
import os; os.makedirs('dist',exist_ok=True)
open('dist/index.html','w',encoding='utf-8').write(t)
print(len(t))
