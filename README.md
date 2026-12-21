# Wettlauf Kumpfmühl

Kleine Web-App für Freunde: gelaufene, gejoggte und geruderte Kilometer eintragen, Rangliste, Wochen-Challenge, virtuelle Reise nach Rom, Shop mit Avatar und Haustieren.

- Eine einzige Datei `index.html`, kein Build-Schritt. Läuft über GitHub Pages.
- Daten liegen in Firebase Firestore (Projekt `wettlauf-kumpfmuehl`) unter `groups/<Gruppen-Code>/entries|profiles|settings`.
- Den Gruppen-Code gibt es nur im Einladungslink (`…/#<code>`), nicht im Code. Wer den Link mit `!admin` am Ende öffnet, darf die Punkte-Faktoren ändern und alle Einträge löschen.
- Neue Shop-Teile: im Array `ITEMS` ergänzen (Option `neu:'YYYY-MM-DD'` zeigt 14 Tage lang „Neu“). Zeichnungen stehen in `av()`. Bestehende IDs nie ändern, sonst gehen Käufe verloren.
