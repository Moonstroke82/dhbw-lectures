---
course: Projektmanagement
session: 3
title: Anforderungen erheben und dokumentieren
subtitle: Übungen zu Anforderungsarten, Lastenheft und Pflichtenheft, User Stories und Priorisierung
program: DHBW · Wirtschaftsinformatik · W4WI_202
lang: de
---

Dieses Arbeitsblatt vertieft Termin 3. Grundlage sind Pohl und Rupp (2021) und Cohn (2004).

## Anforderungsarten

Ordnen Sie zu (funktional, Qualitätsanforderung, Randbedingung) und machen Sie unscharfe Anforderungen prüfbar.

1. „Das Ticketsystem soll benutzerfreundlich sein.“
2. „Mitarbeitende können ein Ticket mit Anhang erstellen.“
3. „Das System muss im Rechenzentrum des Konzerns betrieben werden.“
4. „Die Suche soll schnell sein.“
5. „Der Service Desk kann Tickets an eine andere Gruppe weiterleiten.“

::: answer lines=7
:::

::: solution
1. Qualität (Benutzbarkeit) – prüfbar: „90 % der Testpersonen erstellen ohne Schulung in unter 2 Minuten ein Ticket.“
2. Funktional.
3. Randbedingung (technisch/organisatorisch).
4. Qualität (Leistung) – prüfbar: „Suchergebnisse erscheinen bei 100.000 Tickets in unter 1 Sekunde.“
5. Funktional.
:::

## Lastenheft oder Pflichtenheft?

Ordnen Sie die Aussagen dem Lastenheft oder dem Pflichtenheft zu.

(a) Wird vom Auftragnehmer erstellt. · (b) „Der Kunde braucht eine Übersicht aller offenen Lieferungen.“ · (c) „Die Übersicht wird als React-Webanwendung mit REST-Schnittstelle zum TMS umgesetzt.“ · (d) Grundlage für die Ausschreibung. · (e) Beschreibt, wie und womit die Anforderungen umgesetzt werden.

::: answer lines=3
:::

::: solution
Lastenheft: b, d · Pflichtenheft: a, c, e.
:::

## User Stories verbessern

Prüfen Sie die Stories mit INVEST und verbessern Sie sie (inkl. zwei Akzeptanzkriterien).

1. „Als Benutzer will ich mich einloggen.“
2. „Als Product Owner möchte ich, dass die Datenbank auf PostgreSQL migriert wird.“
3. „Als Kunde möchte ich bestellen, bezahlen, Rechnungen herunterladen und Retouren anmelden.“

::: answer lines=10
:::

::: solution
1. Rolle zu allgemein, Nutzen fehlt. Besser: „Als Außendienstmitarbeiterin möchte ich mich mit meinem Firmenkonto anmelden, damit ich kein weiteres Passwort brauche.“ Akzeptanzkriterien: Anmeldung über Single Sign-on; nach 8 h Inaktivität erneute Anmeldung.
2. Technische Aufgabe ohne Nutzen für Nutzer, eher Task oder technisches Backlog-Item; ggf. Nutzen herausarbeiten („… damit Berichte in unter 2 s laden“).
3. Nicht *small*: in vier Stories zerlegen (bestellen, bezahlen, Rechnung herunterladen, Retoure anmelden), jeweils mit Nutzen und Kriterien.
:::

## Priorisieren mit MoSCoW und Kano

Für eine Fitnessstudio-App liegen vor: (a) Login, (b) Kurs buchen, (c) Trainingsplan mit KI-Empfehlungen, (d) Check-in per QR-Code, (e) Dark Mode, (f) Anbindung an Smartwatches, (g) Kündigung online (gesetzlich vorgeschrieben).

1. Priorisieren Sie mit MoSCoW für ein erstes Release in 3 Monaten.
2. Welche Merkmale sind nach Kano eher Basis-, Leistungs- oder Begeisterungsmerkmale?

::: answer lines=8
:::

::: solution
1. Must: a, b, d, g (rechtliche Pflicht) · Should: f · Could: e · Won't (dieses Release): c. Abweichungen mit Begründung möglich.
2. Basis: Login, Kurs buchen, Check-in, Online-Kündigung (wird erwartet, Fehlen ärgert). Leistung: Smartwatch-Anbindung (je besser integriert, desto zufriedener). Begeisterung: KI-Trainingsplan; Dark Mode wird zunehmend zum Basismerkmal.
:::

## Klausurübung: Requirements Engineering

(a) Erklären Sie den Unterschied zwischen Lastenheft und Pflichtenheft. (b) Nennen Sie drei Erhebungstechniken mit je einem Vor- und Nachteil. (c) Schreiben Sie für die LieferApp eine User Story der Rolle „Disponent“ mit drei Akzeptanzkriterien.

::: answer lines=12
:::

::: solution
(a) Lastenheft: vom Auftraggeber, beschreibt *was* und *wofür* (Forderungen). Pflichtenheft: vom Auftragnehmer, beschreibt *wie* und *womit* die Forderungen umgesetzt werden; Grundlage für Vertrag und Abnahme.
(b) Interview (+ Tiefe, – aufwendig, subjektiv), Workshop (+ Abstimmung vieler, – Moderation nötig), Beobachtung (+ implizites Wissen, – zeitaufwendig), Fragebogen (+ viele erreichen, – wenig Tiefe), Prototyp (+ konkretes Feedback, – wird als fertig missverstanden).
(c) „Als Disponent möchte ich in Echtzeit sehen, welche Sendungen zugestellt wurden, damit ich Kundenanfragen sofort beantworten kann.“ Kriterien: Status erscheint spätestens 15 min nach Zustellung; Filter nach Tour und Kunde; Abliefernachweis (Unterschrift, Foto) per Klick einsehbar.
:::

## Literatur {.references}

- Cohn, M. (2004). *User stories applied: For agile software development*. Addison-Wesley.
- Pohl, K., & Rupp, C. (2021). *Basiswissen Requirements Engineering* (5. Aufl.). dpunkt.verlag.
