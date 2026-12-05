# Eine Release-Probe über vier Werkzeuge

```bash
python3 -m workshop run scenarios/release-night.json release-probe
python3 -m workshop verify release-probe
python3 -m unittest discover -s tests
```

Der Ablauf benutzt die im Repository vorhandenen Werkzeuge über dieselben CLI-Einstiege wie ein Anwender. Python 3.10+ und Node.js 18+ reichen. Der Ergebnisordner muss neu sein. Bei einem Fehler bleiben vorhandene Ergebnisse erhalten.

1. BuildPath plant die Jobs und ihre Abhängigkeiten. Die zeitliche Überlappung der Jobs bestimmt das Lastprofil.
2. Jeder laufende Job trägt eine eigene fiktive Leistung bei. Die Flanke am Anfang und Ende dauert jeweils eine Sekunde. Hinzu kommt die konstante Grundlast. MeterWindow integriert diese Messkurve über UTC-Stunden und über Mitternacht hinweg.
3. Ein unabhängiger Rechenweg summiert für jeden Job Leistung × (Dauer − 1 Sekunde) und addiert die Grundlast. Beide Energieergebnisse müssen bis auf die ausgewiesene Rundung übereinstimmen.
4. SignalLedger wertet die separat mitgelieferten, pseudonymen Anmeldeereignisse aus. Ein Bezug zu einem Job muss anhand zusätzlicher Belege geprüft werden.
5. FileBaseline erfasst die Ergebnisdateien und prüft das erzeugte Manifest. Eine spätere Änderung unter `results/` erscheint beim erneuten Prüfen. Das Manifest enthält keine Signatur.

Zum Experimentieren die Leistung von `compile` ändern und mit einem neuen Ausgabeordner starten. Die Pipeline-Dauer bleibt dabei gleich. Eine Verlängerung des Jobs verändert hingegen sowohl den terminlichen als auch den energetischen Vergleich.
