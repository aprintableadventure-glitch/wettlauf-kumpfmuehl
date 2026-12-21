# Wettlauf Kumpfmühl

Kleine Web-App für Freunde: gelaufene, gejoggte und geruderte Kilometer eintragen, Rangliste, Wochen-Challenge, virtuelle Reise nach Rom, Shop mit Avatar und Haustieren.

- Eine einzige Datei `index.html`, kein Build-Schritt. Läuft über GitHub Pages.
- Daten liegen in Firebase Firestore (Projekt `wettlauf-kumpfmuehl`) unter `groups/<Gruppen-Code>/entries|profiles|settings`.
- Den Gruppen-Code gibt es nur im Einladungslink (`…/#<code>`), nicht im Code. Wer den Link mit `!admin` am Ende öffnet, darf die Punkte-Faktoren ändern und alle Einträge löschen.
- Neue Shop-Teile: im Array `ITEMS` ergänzen (Option `neu:'YYYY-MM-DD'` zeigt 14 Tage lang „Neu“). Zeichnungen stehen in `av()`. Bestehende IDs nie ändern, sonst gehen Käufe verloren.

## Spiel-Funktionen

- **Level & Erfahrung:** XP aus Punkten (+30 je Wochensieg, +15 je größter Steigerung, +5 je Tag der längsten Serie, +20 je Abzeichen, +50 je besiegtem Boss). Ab Level 5/10/15/20/30 gibt es Ringe um den Avatar.
- **Boss des Monats:** 70 Lebenspunkte pro aktiver Person (Einträge in diesem oder im Vormonat), mindestens 150. Wird er besiegt, bekommt jeder mit Punkten im Monat 100 Münzen und das exklusive Teil des Monats (`req:{boss:'YYYY-MM'}` im Array `ITEMS`). Alles wird aus den Einträgen berechnet.
- **Sammelalbum:** Karten für Orte entlang der Strecke (`CARDS`), freigeschaltet über die eigenen Punkte-km.
- **Wochen-Rückblick, Statistik pro Person:** nur aus den Einträgen berechnet.
- **Glücksrad** (Sammlung `spins`) und **Duelle** (Sammlung `bets`) brauchen die Regeln aus `firestore.rules`. Diese Datei in der Firebase-Konsole unter Firestore → Regeln einfügen und veröffentlichen.
