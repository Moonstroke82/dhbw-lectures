---
course: Projektmanagement
session: 6
title: Projektplanung: Struktur, Aufwand, Termine
subtitle: Projektstrukturplan · Aufwandsschätzung · Meilensteine · Netzplantechnik · Gantt · Ressourcen und Kosten · Werkzeuge
program: DHBW · Wirtschaftsinformatik · W4WI_202
lang: de
---

# Projektplanung: Struktur, Aufwand, Termine {.title}

::: notes
Zeitplan heute (225 min): Rückblick 5 min · Projektplan, PSP, Arbeitspakete 30 min · Übung PSP 20 min · Pause 15 min · Aufwandsschätzung inkl. Planning Poker 35 min · Netzplantechnik 30 min · Pause 15 min · Übung Netzplan 25 min · Gantt, Ressourcen, Kosten, Werkzeuge 20 min · Gruppenübung Planung 25 min · Takeaways 5 min.
Die Netzplanberechnung ist klausurrelevant; ausreichend Zeit für die Übung lassen, ggf. Kostenplanung kürzen.
:::

---

# Rückblick: Scrum-Quiz {.exercise}

1. Wer priorisiert das Product Backlog?
2. Welches Event dient der Verbesserung der Zusammenarbeit?
3. Was ist das Commitment des Increments?
4. Wie lange dauert ein Sprint höchstens?

::: notes
1 Product Owner · 2 Sprint Retrospective · 3 Definition of Done · 4 einen Monat.
:::

---

# Der Projektplan {.section}

Vom Ziel zum Arbeitspaket

---

# Planungsschritte im Überblick

::: layers
- Struktur: Was ist zu tun? → Projektstrukturplan, Arbeitspakete
- Aufwand: Wie viel Arbeit? → Schätzung in Personentagen oder Story Points
- Ablauf und Termine: In welcher Reihenfolge, bis wann? → Netzplan, Gantt, Meilensteine
- Ressourcen: Wer arbeitet wann woran? → Ressourcenplan, Auslastung
- Kosten: Was kostet es? → Kostenplan, Budget
:::

::: callout
Planung ist **iterativ**: Ergebnisse späterer Schritte (z. B. Ressourcenengpass) führen zu Änderungen an früheren.
:::

::: source
In Anlehnung an DIN 69901-2 (2009) und Kuster et al. (2022).
:::

---

# Projektstrukturplan (PSP)

![PSP der LieferApp mit Teilprojekten und Arbeitspaketen](img/pm-psp.png){width=84%}

- Zerlegt das Projekt **hierarchisch** in Teilaufgaben und **Arbeitspakete** (englisch: *Work Breakdown Structure*)
- Gliederung **objektorientiert** (nach Ergebnissen), **funktionsorientiert** (nach Tätigkeiten) oder **phasenorientiert**

::: source
Eigene Darstellung in Anlehnung an DIN 69901-5 (2009).
:::

::: notes
Der PSP ist die „Mutter aller Pläne“: Aus ihm leiten sich Termin-, Ressourcen- und Kostenplan ab. Er enthält keine Reihenfolge und keine Termine. Die 100-%-Regel: Die Summe der Kinder ergibt genau das Elternelement – nichts fehlt, nichts doppelt.
:::

---

# Arbeitspakete

Ein **Arbeitspaket** ist die kleinste Einheit im PSP, die eigenständig vergeben und kontrolliert werden kann.

| Feld | Beispiel 1.3.3 TMS-Anbindung |
|---|---|
| Ziel / Ergebnis | Abliefernachweise werden automatisch ins TMS übertragen |
| Tätigkeiten | Schnittstelle spezifizieren, implementieren, testen |
| Verantwortlich | Backend-Entwickler (mit TMS-Anbieter) |
| Aufwand / Dauer | 12 Personentage · 3 Wochen |
| Voraussetzungen | API-Dokumentation des TMS-Anbieters liegt vor |
| Abnahmekriterium | 50 Testnachweise fehlerfrei im TMS |

::: callout
Faustregel: Ein Arbeitspaket ist groß genug, um es sinnvoll zu verfolgen, und klein genug, um es zuverlässig zu schätzen (oft wenige Tage bis wenige Wochen).
:::

---

# Übung: PSP für Ihr Projekt {.exercise}

1. Erstellen Sie den **PSP** Ihres Projekts mit mindestens **drei Ebenen**
2. Vergeben Sie einen **PSP-Code** (1, 1.1, 1.1.1 …)
3. Prüfen Sie die **100-%-Regel**: Fehlt etwas? Ist etwas doppelt?
4. Beschreiben Sie **zwei Arbeitspakete** vollständig

::: notes
20 min. Häufig vergessen: Projektmanagement als eigener Zweig, Test, Schulung, Dokumentation, Datenmigration, Abnahme.
:::

---

# Aufwandsschätzung {.section}

Wie viel Arbeit steckt darin?

---

# Aufwand, Dauer und typische Fallen

::: columns
**Begriffe**

- **Aufwand:** Arbeitsmenge, z. B. 12 Personentage (PT)
- **Dauer:** Kalenderzeit, z. B. 3 Wochen
- Dauer hängt ab von Aufwand, Kapazität und Abhängigkeiten
|||
**Typische Fallen**

- **Optimismus:** Störungen und Nacharbeit vergessen
- **Parkinson:** Arbeit dehnt sich auf die verfügbare Zeit aus
- **Brooks:** Mehr Personen in einem verspäteten Projekt verspäten es weiter
:::

::: source
In Anlehnung an Parkinson (1955), Brooks (1975) und Kuster et al. (2022).
:::

::: notes
Beispiel: 12 PT Aufwand bei 50 % Verfügbarkeit des Entwicklers = mindestens 24 Arbeitstage Dauer. Schätzungen immer mit ihren Annahmen dokumentieren.
:::

---

# Schätzverfahren

| Verfahren | Vorgehen | Geeignet für |
|---|---|---|
| Analogie | Vergleich mit ähnlichen abgeschlossenen Projekten | frühe Phase, wenn Erfahrungsdaten vorliegen |
| Expertenschätzung | Fachleute schätzen die Arbeitspakete | einzelne Arbeitspakete |
| Delphi-Methode | mehrere Experten schätzen anonym in Runden, Ergebnisse werden zurückgespielt | kritische Schätzungen, Gruppendruck vermeiden |
| Drei-Punkt-Schätzung | optimistisch, wahrscheinlich, pessimistisch | Unsicherheit sichtbar machen |
| Parametrisch | Kennzahl × Menge, z. B. Function Points | Software mit Erfahrungsdatenbasis |
| Planning Poker | Team schätzt relativ in Story Points | agile Teams, User Stories |

::: source
In Anlehnung an Dalkey und Helmer (1963), Albrecht (1979), Cohn (2005) und Kuster et al. (2022).
:::

---

# Drei-Punkt-Schätzung (PERT)

::: callout
Erwartungswert **E = (O + 4 · M + P) / 6**   ·   Standardabweichung **σ ≈ (P − O) / 6**
:::

- **O** optimistisch, **M** am wahrscheinlichsten, **P** pessimistisch
- Beispiel TMS-Anbindung: O = 8 PT, M = 11 PT, P = 20 PT
- E = (8 + 44 + 20) / 6 = **12 PT**, σ = 12 / 6 = **2 PT**

::: callout
Die pessimistische Schätzung zieht den Erwartungswert nach oben – Risiken werden sichtbar statt verschwiegen.
:::

::: source
In Anlehnung an Project Management Institute (2021) und Kuster et al. (2022).
:::

---

# Planning Poker

1. Der Product Owner stellt eine **User Story** vor; das Team klärt Fragen
2. Alle wählen **verdeckt** eine Karte (Story Points): 1, 2, 3, 5, 8, 13, 20, 40, 100
3. Gleichzeitig aufdecken
4. Höchste und niedrigste Schätzung **begründen**
5. Erneut schätzen, bis sich das Team annähert

::: callout
Story Points schätzen **relativ** (Größe im Vergleich zu einer Referenz-Story), nicht in Stunden. Die **Velocity** (erledigte Punkte pro Sprint) macht daraus eine Prognose.
:::

::: source
In Anlehnung an Cohn (2005).
:::

::: notes
Kurz live mit zwei Stories der LieferApp spielen (Karten oder App). Die Fibonacci-ähnliche Skala drückt aus, dass große Stories unsicherer sind. Beispiel Prognose: 120 Punkte im Backlog, Velocity 30 → etwa 4 Sprints.
:::

---

# Termine und Abläufe {.section}

Meilensteine, Netzplan, Gantt

---

# Meilensteine

- **Meilensteine** sind Ereignisse von besonderer Bedeutung – sie haben **keine Dauer**
- Markieren meist das **Ende einer Phase** oder ein wichtiges Ergebnis
- Mit **prüfbarem Kriterium**: Was muss vorliegen?

| Meilenstein | Kriterium | Termin |
|---|---|---|
| M1 Konzept freigegeben | Backlog priorisiert, UX-Design abgenommen | KW 6 |
| M2 App-Beta | Must-have-Stories erfüllt, Integrationstest bestanden | KW 14 |
| M3 Go-live | Pilot erfolgreich, alle Fahrer geschult | KW 26 |

::: source
In Anlehnung an DIN 69901-5 (2009).
:::

---

# Netzplantechnik: Knoten und Regeln

::: columns
![Netzplanknoten mit FAZ, D, FEZ, SAZ, GP, SEZ](img/pm-netzplan-knoten.png){width=90%}
|||
- **FAZ/FEZ:** frühester Anfangs-/Endzeitpunkt
- **SAZ/SEZ:** spätester Anfangs-/Endzeitpunkt
- **D:** Dauer · **GP:** Gesamtpuffer
- Darstellung als **Vorgangsknotennetz**, Normalfolge (Ende–Anfang)
:::

::: callout
**Vorwärts:** FEZ = FAZ + D; FAZ = größter FEZ aller Vorgänger · **Rückwärts:** SAZ = SEZ − D; SEZ = kleinster SAZ aller Nachfolger · **GP** = SAZ − FAZ
:::

::: source
Eigene Darstellung in Anlehnung an DIN 69900 (2009).
:::

::: notes
Konvention in diesem Kurs: Zeitpunkte zählen ab 0 (Projektstart = Zeitpunkt 0); FEZ = FAZ + D. Manche Lehrbücher rechnen mit „Tagesbeginn/Tagesende“ (FEZ = FAZ + D − 1). In der Klausur wird die Konvention angegeben; beide sind richtig, wenn konsequent angewendet.
:::

---

# Beispiel: Netzplan LieferApp

| Vorgang | Dauer (Tage) | Vorgänger |
|---|---|---|
| A Anforderungen | 5 | – |
| B UX-Design | 4 | A |
| C Backend-API | 8 | A |
| D App entwickeln | 10 | B |
| E Integrationstest | 5 | C, D |
| F Schulung vorbereiten | 3 | B |
| G Pilotbetrieb | 5 | E, F |

::: notes
Zuerst die Tabelle zeigen und die Studierenden den Netzplan selbst zeichnen und vorwärts rechnen lassen (5 min), dann die Lösung auf der nächsten Folie.
:::

---

# Lösung: Netzplan LieferApp

![Berechneter Netzplan der LieferApp mit kritischem Pfad A–B–D–E–G](img/pm-netzplan.png){width=86%}

- Projektdauer: **29 Tage** · kritischer Pfad: **A → B → D → E → G** (Gesamtpuffer 0)
- C hat 6 Tage Puffer, F 12 Tage

::: source
Eigene Darstellung.
:::

::: notes
Vorwärts: A 0–5, B 5–9, C 5–13, D 9–19, F 9–12, E beginnt bei max(13, 19) = 19 und endet 24, G beginnt bei max(24, 12) = 24, Ende 29. Rückwärts: G 24–29, E 19–24, F: SEZ = 24, SAZ = 21 → GP 12; D 9–19; C: SEZ = 19, SAZ = 11 → GP 6; B: SEZ = min(9, 21) = 9; A 0–5. Freier Puffer (FP = FAZ Nachfolger − FEZ): C 19 − 13 = 6, F 24 − 12 = 12. Verzögert sich ein kritischer Vorgang, verschiebt sich das Projektende.
:::

---

# Gesamtpuffer, freier Puffer, kritischer Pfad

- **Gesamtpuffer (GP = SAZ − FAZ):** um so viel kann ein Vorgang verschoben werden, **ohne das Projektende** zu gefährden
- **Freier Puffer (FP = min. FAZ der Nachfolger − FEZ):** um so viel kann er verschoben werden, **ohne einen Nachfolger** zu verschieben
- **Kritischer Pfad:** Kette der Vorgänge mit GP = 0; bestimmt die Projektdauer

::: callout
Um ein Projekt zu **beschleunigen**, muss man den kritischen Pfad verkürzen – z. B. Vorgänge parallelisieren oder mehr Ressourcen einsetzen. Danach kann ein anderer Pfad kritisch werden.
:::

::: source
In Anlehnung an DIN 69900 (2009) und Kuster et al. (2022).
:::

---

# Übung: Netzplan berechnen {.exercise}

| Vorgang | Dauer | Vorgänger |
|---|---|---|
| A Kick-off | 1 | – |
| B Ist-Analyse | 4 | A |
| C Marktrecherche Tools | 3 | A |
| D Soll-Konzept | 5 | B |
| E Tool-Auswahl | 2 | C, D |
| F Pilot einrichten | 6 | E |
| G Schulungskonzept | 4 | D |
| H Abschlussbericht | 2 | F, G |

Zeichnen Sie den Netzplan, berechnen Sie alle Zeitpunkte und Puffer und markieren Sie den kritischen Pfad.

::: notes
25 min in Paaren. Lösung: A 0–1; B 1–5; C 1–4; D 5–10; E max(4,10)=10–12; G 10–14; F 12–18; H max(18,14)=18–20. Projektdauer 20. Rückwärts: H 18–20; F 12–18; G SEZ 18, SAZ 14, GP 4; E 10–12; D SEZ = min(SAZ E 10, SAZ G 14) = 10, SAZ 5; C SEZ 10, SAZ 7, GP 6; B 1–5; A 0–1. Kritischer Pfad A–B–D–E–F–H. Freie Puffer: C 10 − 4 = 6, G 18 − 14 = 4.
:::

---

# Gantt-Diagramm

![Gantt-Diagramm der LieferApp mit kritischem Pfad und Puffern](img/pm-gantt.png){width=84%}

- Zeitachse mit **Balken** je Vorgang, Abhängigkeiten und Meilensteinen
- Gut für Kommunikation; Netzplan gut für Berechnung

::: source
Eigene Darstellung.
:::

::: notes
In Werkzeugen wie MS Project, ProjectLibre oder GanttProject wird der Netzplan intern berechnet und als Gantt-Diagramm angezeigt. Agil: statt Gantt ein Release-Plan (welche Sprints liefern welche Epics) und Roadmap.
:::

---

# Ressourcen- und Kostenplanung

::: columns
**Ressourcen**

- Wer arbeitet wann an welchem Arbeitspaket?
- **Auslastung** prüfen: Engpässe, Urlaube, Linienaufgaben
- Bei Überlast: verschieben im Puffer, umverteilen, extern zukaufen
|||
**Kosten**

- **Personalkosten:** Aufwand × Tagessatz
- **Sachkosten:** Lizenzen, Hardware, Dienstleister
- **Reserve** für Risiken (z. B. 10–15 %)
- Kostenverlauf über die Zeit → Basis für Controlling
:::

::: callout
LieferApp: 140 PT × 650 € = 91.000 € intern · externer Entwickler 60.000 € · 60 Geräte-Halterungen und Lizenzen 25.000 € · Reserve 24.000 € → **200.000 €**
:::

::: notes
Der Kostenplan je Zeitraum (kumuliert) wird in Termin 8 zur Plankurve (PV) der Earned-Value-Analyse.
:::

---

# Werkzeuge für die Planung

| Zweck | Beispiele |
|---|---|
| Klassische Planung (Netzplan, Gantt, Ressourcen) | Microsoft Project, ProjectLibre, GanttProject, OpenProject |
| Agile Boards und Backlogs | Jira, Azure DevOps Boards, Trello, GitHub Projects |
| Einfache Aufgabenverwaltung | Microsoft Planner, Asana, monday.com |
| Zusammenarbeit und Dokumentation | Confluence, SharePoint, Wikis, Miro |

- Werkzeuge **unterstützen** – sie ersetzen weder klare Ziele noch Kommunikation
- Auswahlkriterien: Vorgehen, Teamgröße, Integration in vorhandene Systeme, Kosten, Datenschutz

::: notes
Die Gruppen sollen in ihrem Bericht und der Präsentation zeigen, welches Werkzeug sie genutzt haben. Kostenlose Optionen: ProjectLibre, GanttProject, OpenProject Community, Trello Free, GitHub Projects.
:::

---

# Übung: Planung Ihres Projekts {.exercise}

1. Schätzen Sie den **Aufwand** aller Arbeitspakete (mindestens drei mit Drei-Punkt-Schätzung) bzw. die Story Points Ihrer Stories
2. Legen Sie **Abhängigkeiten** fest und erstellen Sie **Netzplan und Gantt** – oder einen **Release-Plan** mit Sprints
3. Definieren Sie drei bis fünf **Meilensteine** mit Kriterium
4. Erstellen Sie einen groben **Kostenplan** inkl. Reserve

::: notes
25 min im Kurs, Rest als Gruppenarbeit. Hybrid-Gruppen kombinieren: Gantt für Phasen, Release-Plan für Sprints.
:::

---

# Das Wichtigste in Kürze

- Der **PSP** zerlegt das Projekt in Arbeitspakete (100-%-Regel); er ist Grundlage aller Pläne
- **Aufwand ≠ Dauer**; Schätzverfahren: Analogie, Experten, Delphi, Drei-Punkt, parametrisch, Planning Poker
- **Netzplan:** Vorwärts- und Rückwärtsrechnung ergeben Puffer und **kritischen Pfad**
- **Gantt** visualisiert Termine; **Meilensteine** haben keine Dauer und ein prüfbares Kriterium
- Ressourcen- und Kostenplan folgen aus PSP und Schätzung

::: notes
Ausblick Termin 7: Machbarkeit, Wirtschaftlichkeit und Risiken.
:::

---

# Literatur {.references}

- Albrecht, A. J. (1979). Measuring application development productivity. In *Proceedings of the Joint SHARE/GUIDE/IBM Application Development Symposium* (S. 83–92).
- Brooks, F. P. (1975). *The mythical man-month: Essays on software engineering*. Addison-Wesley.
- Cohn, M. (2005). *Agile estimating and planning*. Prentice Hall.
- Dalkey, N., & Helmer, O. (1963). An experimental application of the Delphi method to the use of experts. *Management Science, 9*(3), 458–467.
- DIN 69900. (2009). *Projektmanagement – Netzplantechnik; Beschreibungen und Begriffe*. Beuth.
- DIN 69901-2. (2009). *Projektmanagement – Projektmanagementsysteme – Teil 2: Prozesse, Prozessmodell*. Beuth.
- DIN 69901-5. (2009). *Projektmanagement – Projektmanagementsysteme – Teil 5: Begriffe*. Beuth.
- Kuster, J., Bachmann, C., Huber, E., Hubmann, M., Lippmann, R., Schneider, E., Schneider, P., Witschi, U., & Wüst, R. (2022). *Handbuch Projektmanagement: Agil – Klassisch – Hybrid* (5. Aufl.). Springer Gabler.
- Parkinson, C. N. (1955, 19. November). Parkinson's law. *The Economist*.
- Project Management Institute. (2021). *A guide to the project management body of knowledge (PMBOK guide)* (7th ed.). Project Management Institute.
