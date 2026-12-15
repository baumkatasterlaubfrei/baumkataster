# LAUBFREI Baumkataster

Offline-App zur Erfassung und Kontrolle von Bäumen (angelehnt an die FLL-Baumkontrollrichtlinie).

- App öffnen: https://baumkatasterlaubfrei.github.io/baumkataster/
- Auf dem Handy: Seite einmal mit Internet öffnen, dann „Zum Startbildschirm hinzufügen“ (iPhone: Teilen-Menü in Safari, Android: Chrome-Menü → „App installieren“). Danach läuft sie ohne Internet.
- Daten liegen nur auf dem Gerät (IndexedDB). Regelmäßig über „Export & Sicherung → Sicherung speichern“ sichern.

## Aufbau
- `index.html`, `sw.js`, `manifest.webmanifest`, Icons: die ausgelieferte App (Leaflet 1.9.4 BSD-2, SheetJS 0.18.5 Apache-2.0 eingebettet)
- `src/baumkataster.html`: Quelle (lädt Bibliotheken vom CDN)
- `build/build.py`: baut aus der Quelle die Offline-App
