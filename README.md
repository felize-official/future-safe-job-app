# Future Safe Job – Quellcode für das monatliche Update

Berufe-Check von felize.com. Live: https://www.felize.com/future-safe-job (Webflow Cloud, mit anonymer Zählung), eingebettet im Artikel https://www.felize.com/story/klaut-ki-meinen-job. Diese GitHub-Pages-Seite ist nur die Reserve ohne Zählung.

## Dateien
- `jobs.txt` – 505 Berufe, eine Zeile je Beruf: `Name|Kategorie|Weg|ki nach konk wirt demo ein|Aliase`. Werte 0–100, höher = zukunftssicherer. Weg: A Ausbildung, S Studium, D Duales Studium, W Weiterbildung, H Helfer, Q Quereinstieg.
- `kat.py` – 28 Kategorien mit Tags, Chancen, Risiken, Tipps.
- `build_data.py` – Score (Gewichte ki .30, nach .22, konk .15, wirt .10, demo .10, ein .13), prüft Duplikate, Ampel ab 67 grün, ab 40 orange.
- `build.py` – Datenstand (`STAND`), Lagebild (`LAGE`, 12 Punkte), Quellen (`QUELLEN`); setzt alles in `template.html` ein.
- `template.html` – die App (Schrift: MrBanks nur Überschriften, Zahlen/Berufsnamen Manrope).
- `make.sh` – baut alles nach `out/`.

## Ablauf
1. `bash make.sh` – Ausgabe muss „ok 505 Berufe“ (bzw. aktuelle Zahl) zeigen, keine DUP/ALIASDUP-Zeilen.
2. `out/app.html` und `out/names.json` ins private Repo `felize-official/future-safe-job` unter `src/lib/` hochladen (löst Webflow-Cloud-Deploy aus).
3. `out/index.html` und geänderte Quelldateien in dieses Repo hochladen.
