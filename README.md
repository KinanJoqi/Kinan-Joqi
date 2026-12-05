# Kinan Joqi · Projektwerkstatt

Vier eigenständige Werkzeuge für Fragen, die beim Betrieb von Systemen auftreten. Jedes Projekt hat ein lauffähiges Beispiel, eine Beschreibung des Datenmodells und automatisierte Tests. Die Tabelle führt zu den einzelnen Projekt-Repositories. Im Ordner [projects](projects) liegt der gemeinsame Beispielstand, mit dem sich alle vier Werkzeuge in einem Checkout ausprobieren lassen.

| Projekt | Eine Frage zum Ausprobieren | Technik |
| --- | --- | --- |
| [SignalLedger](https://github.com/KinanJoqi/SignalLedger) | Welche drei Ereignisse haben einen Hinweis auf gehäufte Fehlanmeldungen ausgelöst? | Python, SQLite, gleitendes Zeitfenster |
| [FileBaseline](https://github.com/KinanJoqi/FileBaseline) | Welche Konfigurationsdateien wurden geändert, entfernt oder möglicherweise verschoben? | Python, SHA-256, JSON |
| [BuildPath](https://github.com/KinanJoqi/BuildPath) | Wie stark verzögert ein langsamerer Job das Ende einer Pipeline? | JavaScript, gerichtete Graphen, kritischer Pfad |
| [MeterWindow](https://github.com/KinanJoqi/MeterWindow) | Wie viel Strom wurde zwischen unregelmäßigen Messwerten bezogen oder eingespeist? | Python, Zeitreihen, numerische Integration |

## Release-Probe über vier Projekte

Die Projektwerkstatt verbindet die vier lokalen Referenzwerkzeuge in einem reproduzierbaren Experiment. Ein Release startet kurz vor Mitternacht. Der Build-Plan bestimmt, wann die simulierten Verbraucher Strom aufnehmen. Eine zweite Berechnung kontrolliert das Integral des Energieberichts. Zum Abschluss werden die Anmeldeereignisse ausgewertet und die Ergebnisdateien in einem Manifest festgehalten.

```bash
python3 -m workshop run scenarios/release-night.json release-probe
python3 -m workshop verify release-probe
```

Im Beispiel dauert der Build **75 Sekunden**. Ändere die Dauer eines Jobs oder seine Leistungsaufnahme und vergleiche zwei Ergebnisordner. Die über dieses Repository gepflegten Integrationsfälle stehen unter [tests](tests). Die eingebetteten CLI-Beispiele liefern die feste Referenz für diesen Versuch. Die separaten Repositories enthalten die aktuellen projektspezifischen Erweiterungen. [Versuchsaufbau und Auswertung](docs/release-rehearsal.md)

## Einstieg mit BuildPath

```bash
git clone https://github.com/KinanJoqi/Kinan-Joqi.git
cd Kinan-Joqi/projects/BuildPath
node cli.mjs examples/pipeline.json --delay lint 60
```

Im Beispiel hat der Linter 55 Sekunden Puffer. Wird er um eine Minute langsamer, dauert die Pipeline insgesamt fünf Sekunden länger. Unter `projected.tasks` stehen die neuen Startzeiten der einzelnen Jobs.

Mit Python 3.10+ und Node.js 18+ führt `python3 verify.py` aus dem Stammverzeichnis die Tests aller vier Projekte aus.

Die weiteren Repositories für Netzwerksicherheit, Linux und Nahverkehr stehen auf [meinem GitHub-Profil](https://github.com/KinanJoqi).
