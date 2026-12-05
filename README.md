# Kinan Joqi · Projektwerkstatt

Vier eigenständige Werkzeuge für Fragen, die beim Betrieb von Systemen auftreten. Jedes Projekt hat ein lauffähiges Beispiel, eine Beschreibung des Datenmodells und automatisierte Tests. Für die Beispiele reichen Python oder Node.js und ein lokaler Projektordner.

| Projekt | Eine Frage zum Ausprobieren | Technik |
| --- | --- | --- |
| [SignalLedger](projects/SignalLedger) | Welche drei Ereignisse haben einen Hinweis auf gehäufte Fehlanmeldungen ausgelöst? | Python, SQLite, gleitendes Zeitfenster |
| [FileBaseline](projects/FileBaseline) | Welche Konfigurationsdateien wurden geändert, entfernt oder möglicherweise verschoben? | Python, SHA-256, JSON |
| [BuildPath](projects/BuildPath) | Wie stark verzögert ein langsamerer Job das Ende einer Pipeline? | JavaScript, gerichtete Graphen, kritischer Pfad |
| [MeterWindow](projects/MeterWindow) | Wie viel Strom wurde zwischen unregelmäßigen Messwerten bezogen oder eingespeist? | Python, Zeitreihen, numerische Integration |

## Einstieg mit BuildPath

```bash
git clone https://github.com/KinanJoqi/Kinan-Joqi.git
cd Kinan-Joqi/projects/BuildPath
node cli.mjs examples/pipeline.json --delay lint 60
```

Im Beispiel hat der Linter 55 Sekunden Puffer. Wird er um eine Minute langsamer, dauert die Pipeline insgesamt fünf Sekunden länger. Unter `projected.tasks` stehen die neuen Startzeiten der einzelnen Jobs.

Mit Python 3.10+ und Node.js 18+ führt `python3 verify.py` aus dem Stammverzeichnis die Tests aller vier Projekte aus.

Die weiteren Repositories für Netzwerksicherheit, Linux und Nahverkehr stehen auf [meinem GitHub-Profil](https://github.com/KinanJoqi).
