# somi-tool

Zwei Offline-Tools im Browser für die Erfassung der sonstigen Mitarbeit:

- `SoMi_Klasse5.html` für Klasse 5 (Noten 1 bis 6)
- `SoMi_Q2_LK.html` für den Q2-Leistungskurs (Punkte 0 bis 15)

Das Repository enthält nur den Programmcode. Schülerdaten werden im Browser des Geräts gespeichert und als Sicherungsdatei (optional AES-verschlüsselt) in der Schul-Nextcloud abgelegt. Sie gelangen nie in dieses Repository.

Quellcode: `src/template.html` und `src/build.py`. Nach Änderungen mit `python3 src/build.py` neu erzeugen.
