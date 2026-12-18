---
course: Projektmanagement
session: 3
title: Anforderungen erheben und dokumentieren
subtitle: Anforderungsarten · Erhebungstechniken · Lastenheft und Pflichtenheft · Persona und User Story · Priorisierung
program: DHBW · Wirtschaftsinformatik · W4WI_202
lang: de
---

# Anforderungen erheben und dokumentieren {.title}

::: notes
Zeitplan heute (225 min): Rückblick 10 min · Anforderungsarten 25 min · Übung Klassifizieren 10 min · Erhebungstechniken 20 min · Pause 15 min · Lastenheft/Pflichtenheft 20 min · Persona, User Story, Akzeptanzkriterien 30 min · Pause 15 min · Priorisierung (MoSCoW, Kano) 20 min · Gruppenübung Backlog 50 min · Takeaways 5 min · Puffer 5 min.
:::

---

# Rückblick: Ist das SMART? {.exercise}

Prüfen Sie die Ziele und verbessern Sie sie:

1. „Das neue CRM soll benutzerfreundlich sein.“
2. „Bis 31.03. ist das Ticketsystem für alle 400 Mitarbeitenden freigeschaltet.“
3. „Wir wollen die Kundenzufriedenheit deutlich steigern.“

::: notes
2 ist SMART (spezifisch, messbar, terminiert; Realismus und Akzeptanz vorausgesetzt). 1 und 3 sind nicht messbar und nicht terminiert. Überleitung: „benutzerfreundlich“ ist eine typische unscharfe Anforderung – heute lernen wir, sie messbar zu machen.
:::

---

# Warum Anforderungen über Erfolg entscheiden

- Anforderungen beschreiben, **was** das Ergebnis leisten muss – sie sind die Brücke vom Ziel zur Lösung
- Fehler in Anforderungen werden **spät entdeckt** und sind dann **teuer** zu beheben
- Unklare und sich ständig ändernde Anforderungen gehören zu den häufigsten Gründen für das Scheitern von IT-Projekten

::: callout
**Requirements Engineering** ist das systematische Ermitteln, Dokumentieren, Prüfen und Verwalten von Anforderungen.
:::

::: source
In Anlehnung an Pohl und Rupp (2021).
:::

::: notes
Bekannte Faustregel (Boehm, 1981): Ein Anforderungsfehler, der erst im Betrieb entdeckt wird, kostet ein Vielfaches dessen, was seine Korrektur in der Analyse gekostet hätte. Genaue Faktoren variieren je nach Studie – die Richtung ist unstrittig.
:::

---

# Anforderungsarten

::: cards
### Funktionale Anforderungen
**Was** soll das System tun? Funktionen, Daten, Verhalten.
*Die App erfasst die Unterschrift des Empfängers.*
### Qualitätsanforderungen
**Wie gut** soll es das tun? Leistung, Benutzbarkeit, Sicherheit, Zuverlässigkeit.
*Der Nachweis ist in 95 % der Fälle nach 15 min im TMS.*
### Randbedingungen
**Welche Vorgaben** gelten? Technik, Recht, Organisation, Budget.
*Die App läuft auf den vorhandenen Android-Geräten; DSGVO.*
:::

::: callout
Qualitätsanforderungen und Randbedingungen werden oft als **nicht-funktionale** Anforderungen zusammengefasst.
:::

::: source
In Anlehnung an Pohl und Rupp (2021).
:::

---

# Qualitätsmerkmale nach ISO/IEC 25010 {.optional}

| Merkmal | Beispiel LieferApp |
|---|---|
| Funktionale Eignung | Alle Pflichtfelder eines Abliefernachweises werden erfasst |
| Leistungseffizienz | Speichern dauert unter 2 Sekunden |
| Kompatibilität | Schnittstelle zum vorhandenen TMS |
| Benutzbarkeit / Interaktionsfähigkeit | Bedienung mit Handschuhen, große Schaltflächen |
| Zuverlässigkeit | Offline-Erfassung bei Funkloch, spätere Übertragung |
| Sicherheit | Anmeldung pro Fahrer, verschlüsselte Übertragung |
| Wartbarkeit, Flexibilität | Neue Kunden-Pflichtfelder ohne Neuentwicklung |

::: source
In Anlehnung an ISO/IEC 25010 (2023).
:::

::: notes
Die Norm dient als Checkliste, um keine Qualitätsanforderung zu vergessen. In der Version 2023 kam u. a. „Safety“ als Merkmal hinzu; einige Bezeichnungen wurden geändert (z. B. Usability → Interaction Capability).
:::

---

# Übung: Welche Anforderungsart? {.exercise}

Funktional, Qualität oder Randbedingung?

1. Der Disponent sieht den Lieferstatus jeder Sendung.
2. Die App muss bis 30.06. eingeführt sein.
3. Fotos werden nach 90 Tagen automatisch gelöscht.
4. Die App startet in weniger als 3 Sekunden.
5. Der Fahrer kann eine Lieferung als „Annahme verweigert“ markieren.
6. Die Entwicklung erfolgt mit dem vorhandenen Cloud-Anbieter des Unternehmens.

::: notes
Lösung: 1 funktional, 2 Randbedingung (Termin, eigentlich Projektziel), 3 Randbedingung (rechtlich, Löschkonzept) bzw. funktional (Löschfunktion) – Diskussion lohnt sich, 4 Qualität (Leistung), 5 funktional, 6 Randbedingung (technisch/organisatorisch).
:::

---

# Anforderungen erheben

| Technik | Geeignet für | Grenzen |
|---|---|---|
| Interview | Wissen und Erwartungen einzelner Personen | aufwendig, subjektiv |
| Workshop | Abstimmung mehrerer Gruppen, Konflikte klären | Moderation nötig |
| Beobachtung / Mitfahrt | implizites Wissen, echte Abläufe | zeitaufwendig |
| Fragebogen | viele Betroffene, Meinungsbild | wenig Tiefe |
| Dokumentenanalyse | bestehende Prozesse, Formulare, Systeme | veraltete Dokumente |
| Prototyp | Feedback auf Konkretes („So?“) | Gefahr, ihn als fertig anzusehen |

::: source
In Anlehnung an Pohl und Rupp (2021).
:::

::: notes
LieferApp: Mitfahrten bei zwei Fahrern (Beobachtung) zeigen Dinge, die im Interview niemand sagt – z. B. dass Empfänger oft nicht anwesend sind und Ware beim Nachbarn abgegeben wird. Kombination mehrerer Techniken ist der Normalfall.
:::

---

# Lastenheft und Pflichtenheft

::: columns
**Lastenheft**

- vom **Auftraggeber** erstellt
- beschreibt **was** und **wofür**
- Gesamtheit der Forderungen an Lieferungen und Leistungen
- Grundlage für Ausschreibung und Angebot
|||
**Pflichtenheft**

- vom **Auftragnehmer** erstellt
- beschreibt **wie** und **womit** die Anforderungen umgesetzt werden
- Grundlage für Vertrag, Umsetzung und Abnahme
- wird vom Auftraggeber freigegeben
:::

::: callout
Merksatz: Lastenheft = **Was?** (Kunde) · Pflichtenheft = **Wie und womit?** (Lieferant)
:::

::: source
In Anlehnung an DIN 69901-5 (2009).
:::

::: notes
Das Pflichtenheft ist in Kundenprojekten oft Vertragsbestandteil und damit rechtlich bindend; Abweichungen werden über Änderungsanträge (Change Requests, Termin 8) geregelt. In agilen Projekten tritt an die Stelle der Hefte meist ein Product Backlog, ggf. ergänzt um ein schlankes Rahmendokument.
:::

---

# Gliederung eines Lastenhefts (Beispiel)

1. Ausgangssituation und Zielsetzung
2. Produkteinsatz: Anwendungsbereich, Zielgruppen, Betriebsbedingungen
3. Ist-Zustand und Soll-Prozess
4. Funktionale Anforderungen
5. Qualitätsanforderungen
6. Randbedingungen (technisch, rechtlich, organisatorisch)
7. Schnittstellen
8. Lieferumfang, Abnahmekriterien

::: source
In Anlehnung an Pohl und Rupp (2021) und Kuster et al. (2022).
:::

---

# Klassisch vs. agil dokumentiert

| | Klassisch | Agil |
|---|---|---|
| Dokument | Lastenheft, Pflichtenheft | Product Backlog |
| Zeitpunkt | vorab vollständig | fortlaufend, „just in time“ verfeinert |
| Einheit | nummerierte Anforderung („Das System muss …“) | Epic, User Story mit Akzeptanzkriterien |
| Änderung | über formalen Änderungsprozess | erwünscht, durch Neupriorisierung |
| Verantwortung | Auftraggeber bzw. Auftragnehmer | Product Owner |

::: notes
Gute Praxis in beiden Welten: Anforderungen sind eindeutig, prüfbar, priorisiert und nachvollziehbar (Quelle bekannt).
:::

---

# Persona: für wen entwickeln wir?

::: columns
**Persona „Markus, 52, Fahrer“**

- seit 20 Jahren im Nahverkehr, fährt 25 Stopps am Tag
- nutzt privat WhatsApp, sonst wenig Apps
- Bedienung oft mit Handschuhen, unter Zeitdruck
|||
**Ziele und Probleme**

- will pünktlich Feierabend machen
- ärgert sich über Papierstapel und Rückfragen
- befürchtet, dass die App ihn kontrolliert
:::

::: callout
Eine **Persona** ist eine fiktive, aber auf Daten gestützte Beschreibung einer typischen Nutzerin oder eines Nutzers. Sie hilft, Anforderungen aus deren Sicht zu formulieren.
:::

::: source
In Anlehnung an Cooper (1999).
:::

---

# Epic, User Story, Task

::: layers
- Epic: großes Thema, mehrere Sprints – *Abliefernachweis digital erfassen*
- User Story: Nutzen für eine Rolle, in einem Sprint umsetzbar – *Unterschrift erfassen*
- Task: technische Arbeitsschritte – *Unterschriftenfeld bauen, API-Endpunkt, Test*
:::

::: callout
**Schablone:** Als *[Rolle]* möchte ich *[Funktion]*, damit *[Nutzen]*.
:::

- *Als Fahrer möchte ich die Unterschrift des Empfängers auf dem Smartphone erfassen, damit ich keine Papierbelege mehr abgeben muss.*

::: source
In Anlehnung an Cohn (2004).
:::

---

# Akzeptanzkriterien und INVEST

::: columns
**Akzeptanzkriterien** (Beispiel)

- Unterschrift mit Finger auf dem Bildschirm möglich
- Name des Empfängers ist Pflichtfeld
- Nachweis wird ohne Netz gespeichert und später übertragen
- Gegeben: kein Netz · Wenn: Fahrer speichert · Dann: Status „wartet auf Übertragung“
|||
**INVEST** – gute User Stories sind

- **I**ndependent – unabhängig
- **N**egotiable – verhandelbar
- **V**aluable – wertvoll
- **E**stimable – schätzbar
- **S**mall – klein
- **T**estable – testbar
:::

::: source
In Anlehnung an Cohn (2004) und Wake (2003).
:::

::: notes
Akzeptanzkriterien machen die Story prüfbar und sind Grundlage der Abnahme im Sprint Review. Das Format Gegeben–Wenn–Dann (Given–When–Then) stammt aus dem Behaviour-Driven Development.
:::

---

# Priorisieren mit MoSCoW

| Kategorie | Bedeutung | Beispiel LieferApp |
|---|---|---|
| **M**ust have | unverzichtbar, ohne sie kein Go-live | Unterschrift, TMS-Übertragung |
| **S**hould have | wichtig, aber notfalls später | Foto bei Schäden |
| **C**ould have | wünschenswert, wenn Zeit bleibt | Push-Nachricht an Kunden |
| **W**on't have (this time) | bewusst nicht in diesem Projekt | Kundenportal |

::: callout
Wenn alles „Must“ ist, ist nichts priorisiert. Faustregel: höchstens etwa 60 % des Aufwands für Must-haves einplanen.
:::

::: source
In Anlehnung an Clegg und Barker (1994).
:::

---

# Kano-Modell: was begeistert?

::: columns
![Kano-Modell mit Basis-, Leistungs- und Begeisterungsmerkmalen](img/pm-kano.png){width=100%}
|||
- **Basismerkmal:** wird erwartet; fehlt es, sind Nutzer unzufrieden (*Daten gehen nicht verloren*)
- **Leistungsmerkmal:** je mehr, desto besser (*schnellere Erfassung*)
- **Begeisterungsmerkmal:** unerwartet, begeistert (*automatische Kundeninfo mit Foto*)
:::

::: source
Eigene Darstellung in Anlehnung an Kano et al. (1984).
:::

::: notes
Begeisterungsmerkmale werden mit der Zeit zu Basismerkmalen (Beispiel Sendungsverfolgung bei Paketdiensten). Basismerkmale werden in Interviews oft nicht genannt, weil sie selbstverständlich erscheinen – deshalb Beobachtung nutzen.
:::

---

# Übung: Anforderungen für Ihr Projekt {.exercise}

1. Beschreiben Sie **eine Persona** für die wichtigste Nutzergruppe
2. Schreiben Sie **ein Epic** und mindestens **acht User Stories** mit je zwei bis drei Akzeptanzkriterien
3. Ergänzen Sie mindestens **drei Qualitätsanforderungen** und **zwei Randbedingungen**
4. Priorisieren Sie alles mit **MoSCoW**
5. Legen Sie das Ergebnis in Ihrem PM-Werkzeug an (z. B. Jira, Trello, Planner)

::: notes
50 min. Herumgehen, Stories mit INVEST prüfen. Häufige Fehler: Rolle „Nutzer“ zu allgemein, technische Stories ohne Nutzen („Als Entwickler möchte ich eine Datenbank“), fehlende Akzeptanzkriterien. Ergebnis ist ein Baustein des Projektberichts.
:::

---

# Das Wichtigste in Kürze

- Anforderungen sind **funktional**, **Qualitätsanforderungen** oder **Randbedingungen**
- Erhebung mit mehreren Techniken: Interview, Workshop, Beobachtung, Fragebogen, Dokumente, Prototyp
- **Lastenheft** (Auftraggeber, Was) vs. **Pflichtenheft** (Auftragnehmer, Wie und womit)
- Agil: **Persona**, **Epic**, **User Story** mit **Akzeptanzkriterien**, geprüft mit **INVEST**
- Priorisieren mit **MoSCoW**; das **Kano-Modell** unterscheidet Basis-, Leistungs- und Begeisterungsmerkmale

::: notes
Ausblick Termin 4: Projektorganisation und Team.
:::

---

# Literatur {.references}

- Boehm, B. W. (1981). *Software engineering economics*. Prentice Hall.
- Clegg, D., & Barker, R. (1994). *Case method fast-track: A RAD approach*. Addison-Wesley.
- Cohn, M. (2004). *User stories applied: For agile software development*. Addison-Wesley.
- Cooper, A. (1999). *The inmates are running the asylum*. Sams.
- DIN 69901-5. (2009). *Projektmanagement – Projektmanagementsysteme – Teil 5: Begriffe*. Beuth.
- ISO/IEC 25010. (2023). *Systems and software engineering – Systems and software Quality Requirements and Evaluation (SQuaRE) – Product quality model*. ISO.
- Kano, N., Seraku, N., Takahashi, F., & Tsuji, S. (1984). Attractive quality and must-be quality. *Journal of the Japanese Society for Quality Control, 14*(2), 39–48.
- Kuster, J., Bachmann, C., Huber, E., Hubmann, M., Lippmann, R., Schneider, E., Schneider, P., Witschi, U., & Wüst, R. (2022). *Handbuch Projektmanagement: Agil – Klassisch – Hybrid* (5. Aufl.). Springer Gabler.
- Pohl, K., & Rupp, C. (2021). *Basiswissen Requirements Engineering* (5. Aufl.). dpunkt.verlag.
- Wake, B. (2003). *INVEST in good stories, and SMART tasks*. XP123. https://xp123.com/articles/invest-in-good-stories-and-smart-tasks/
