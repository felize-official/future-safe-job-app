#!/bin/bash
# Future Safe Job – Build fuer beide Ausspielwege
# Ergebnis: out/app.html  -> Repo felize-official/future-safe-job, Pfad src/lib/app.html (Webflow Cloud, felize.com/future-safe-job)
#           out/names.json -> Repo felize-official/future-safe-job, Pfad src/lib/names.json
#           out/index.html -> Repo felize-official/future-safe-job-app, Pfad index.html (GitHub Pages, Reserve)
set -e
cd "$(dirname "$0")"
if [ ! -d fontsrc/package ]; then
  mkdir -p fontsrc && (cd fontsrc && npm pack @fontsource/manrope@5 >/dev/null && tar xzf fontsource-manrope-*.tgz)
fi
python3 build_data.py
python3 build.py >/dev/null
mkdir -p out
cp dist/index.html out/app.html
python3 - <<'EOF'
import json
jobs=json.load(open('jobs.json',encoding='utf-8'))
json.dump([j['n'] for j in jobs],open('out/names.json','w',encoding='utf-8'),ensure_ascii=False)
t=open('dist/index.html',encoding='utf-8').read()
t=t.replace('const v="AUTO";','const v="";').replace('https://www.felize.com/future-safe-job?beruf=','https://www.felize.com/story/klaut-ki-meinen-job?beruf=')
js='<script>(function(){if(window.parent===window)return;var l=0;function s(){var h=document.documentElement.scrollHeight;if(h!==l){l=h;parent.postMessage({fsjHeight:h},"*")}}new ResizeObserver(s).observe(document.body);addEventListener("load",s);setInterval(s,800)})();</script>'
open('out/index.html','w',encoding='utf-8').write(t.replace('</body>',js+'</body>'))
print('ok',len(jobs),'Berufe')
EOF
