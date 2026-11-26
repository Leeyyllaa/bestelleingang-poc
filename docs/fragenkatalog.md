# Fragenkatalog – Automatisierter Bestelleingangsprozess (Handels GmbH)

Diese Fragen würde ich mit dem Kunden klären, bevor ich mit der Umsetzung beginne.

## 0. Aktueller Ablauf

1. Wie läuft der Bestelleingang heute genau ab? Wer macht welche Schritte, und wie lange dauert das pro Bestellung?
2. Wo gibt es heute die meisten Probleme oder Fehler?
3. Was wäre für Sie ein gutes Ergebnis? Woran merken Sie, dass die Automatisierung erfolgreich ist?

## 1. E-Mail-Eingang & Dokumentformate

1. Kommen an diese Adresse auch andere E-Mails als Bestellungen (z. B. Anfragen, Reklamationen, Rechnungen)? Was soll mit diesen E-Mails passieren?
2. In welchen Formaten kommen die Bestellungen? Nur als PDF oder im E-Mail-Text – oder auch als Excel, Word, Scan oder Foto?
3. Sind die PDFs digital erstellt (z. B. aus einem Programm exportiert) oder eingescannt bzw. fotografiert?
   *Warum wichtig:* Bei einem digitalen PDF kann man den Text direkt auslesen. Ein Scan ist nur ein Bild – da braucht man OCR (Optical Character Recognition), und es gibt mehr Fehler.
4. Wie viele Bestellungen kann eine E-Mail enthalten?
5. Gibt es Zeiten mit deutlich mehr Bestellungen (z. B. Monatsende, Saison, Aktionen)? Wie viele Bestellungen sind es dann maximal?

## 2. Bestelldaten & Validierung

1. Welche Informationen müssen aus einer Bestellung mindestens extrahiert werden (z. B. Kundennummer, Artikelnummer, Menge, Lieferadresse, Lieferdatum)?
2. Was soll passieren, wenn Pflichtangaben fehlen oder die extrahierten Daten unklar sind? Soll die Bestellung automatisch abgelehnt oder zur manuellen Prüfung weitergeleitet werden?
3. Wie soll das System reagieren, wenn eine Artikelnummer nicht im ERP gefunden wird oder die bestellte Menge ungültig ist?

## 3. Kunden, Duplikate & Änderungen

1. Kommt es vor, dass Kunden dieselbe Bestellung mehrmals schicken? Und schicken Kunden auch Änderungen oder Stornierungen per E-Mail?
2. Hat jede Bestellung eine eindeutige Bestellnummer vom Kunden? Woran erkennen Sie heute, ob eine Bestellung doppelt ist?
3. Kommen die Bestellungen immer von bekannten Absender-Adressen? Was passiert, wenn eine Bestellung von einer unbekannten Adresse kommt?
4. Sind alle Kunden schon im ERP angelegt? Was soll passieren, wenn ein neuer Kunde bestellt?

## 4. ERP-Integration & Fehlerbehandlung

1. Welches ERP-System wird aktuell verwendet und welche Schnittstellen stehen zur Verfügung (z. B. REST-API, SOAP, Dateiimport)?
2. Sollen die Bestellungen automatisch ins ERP übertragen werden oder muss ein Mitarbeiter sie vorher freigeben?
3. Was soll passieren, wenn die Übertragung ins ERP fehlschlägt oder das ERP vorübergehend nicht erreichbar ist?
4. Wie schnell muss eine Bestellung im ERP sein? Reicht es, wenn das System z. B. alle 15 Minuten neue E-Mails abholt, oder muss es sofort passieren?

## 5. Dashboard, Benutzerrollen & Monitoring

1. Wer ist für die Prüfung und Korrektur fehlerhafter Bestellungen zuständig?
2. Sollen Mitarbeiter die extrahierten Bestelldaten im Dashboard korrigieren und anschließend erneut zur Übertragung freigeben können?
3. Welche Informationen und Kennzahlen sind für die Mitarbeiter im Dashboard besonders wichtig (z. B. offene Bestellungen, Fehlerquote, Durchlaufzeit)?
4. Welche Mitarbeiter dürfen Bestellungen einsehen, bearbeiten oder freigeben? Gibt es unterschiedliche Benutzerrollen?

## 6. Sicherheit, Datenschutz & Nachvollziehbarkeit

1. Gibt es besondere Anforderungen an den Datenschutz und die Aufbewahrung von Bestellungen und E-Mails?
2. Soll nachvollziehbar sein, wann eine Bestellung eingegangen ist, welchen Status sie hat und wer Änderungen vorgenommen hat?
3. Über welches Postfach kommen die Bestellungen, und wer hat heute Zugriff darauf? Nutzen Sie Microsoft 365 / Exchange Online?
4. Wo dürfen die Daten gespeichert und verarbeitet werden? Ist eine Cloud-Lösung in Ordnung, und muss alles in der EU bleiben – auch bei der KI-Verarbeitung?
5. Wie melden sich Ihre Mitarbeiter heute an den Systemen an? Nutzen Sie bereits Microsoft Entra ID?
