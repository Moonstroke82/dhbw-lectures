---
course: Projektmanagement
session: 5
title: Vorgehensmodelle: klassisch, agil, hybrid
subtitle: Phasenmodelle · Wasserfall und V-Modell · PM-Standards · Agiles Manifest · Scrum · Kanban · hybride Modelle · Auswahl
program: DHBW · Wirtschaftsinformatik · W4WI_202
lang: de
---

# Vorgehensmodelle: klassisch, agil, hybrid {.title}

::: notes
Zeitplan heute (225 min): Rückblick 10 min · klassische Modelle und Standards 35 min · Pause 15 min · Agiles Manifest, Scrum 45 min · Scrum-Simulation (Ball Point Game oder Lego) 25 min · Pause 15 min · Kanban, Skalierung 15 min · hybride Modelle, Auswahl mit Stacey 20 min · Gruppenübung Vorgehen wählen 35 min · Takeaways 5 min · Puffer 5 min.
:::

---

# Rückblick: Wer ist A? {.exercise}

Wer ist in Ihrem Gruppenprojekt **Accountable** für …

1. … die Freigabe des Projektauftrags?
2. … die Priorisierung der Anforderungen?
3. … die Abnahme des Endergebnisses?

Und welche **Organisationsform** haben Sie gewählt – warum?

::: notes
Zwei bis drei Gruppen kurz berichten lassen. Typische Antwort zu 2: im klassischen Projekt Auftraggeber bzw. Projektleitung, in Scrum der Product Owner – Überleitung zum heutigen Thema.
:::

---

# Was ist ein Vorgehensmodell?

::: callout
Ein **Vorgehensmodell** beschreibt, in welchen **Schritten** (Phasen, Iterationen), mit welchen **Rollen** und **Ergebnissen** ein Projekt durchgeführt wird.
:::

- Macht Projekte **planbar und vergleichbar**
- Schafft eine **gemeinsame Sprache** im Team und mit dem Auftraggeber
- Ersetzt nicht das Denken: Modelle werden an das Projekt **angepasst** (*Tailoring*)

::: source
In Anlehnung an Kuster et al. (2022).
:::

---

# Klassische Modelle {.section}

Phasen, Meilensteine, Planbarkeit

---

# Das Wasserfallmodell

![Wasserfallmodell mit sechs aufeinanderfolgenden Phasen](img/pm-wasserfall.png){width=60%}

- Phasen laufen **nacheinander**; eine Phase beginnt, wenn die vorige abgeschlossen ist
- **Meilensteine** mit Prüfung (Quality Gate) am Phasenende
- Stärken: Planbarkeit, klare Dokumentation · Schwächen: späte Ergebnisse, Änderungen teuer

::: source
Eigene Darstellung in Anlehnung an Royce (1970) und Kuster et al. (2022).
:::

::: notes
Royce (1970) hat das reine Nacheinander selbst als riskant beschrieben und Rückkopplungen empfohlen – das „Wasserfallmodell“ als starres Modell ist eher eine spätere Vereinfachung. Gut geeignet bei klaren Anforderungen, festen Vorgaben (z. B. Regulierung, Bau, Hardware).
:::

---

# Das V-Modell

![V-Modell: Spezifikation links, Testebenen rechts](img/pm-vmodell.png){width=62%}

- Jeder Spezifikationsebene steht eine **Testebene** gegenüber
- Tests werden **zusammen mit** der Spezifikation geplant
- In Deutschland für öffentliche IT-Projekte verbreitet: **V-Modell XT**

::: source
Eigene Darstellung in Anlehnung an Kuster et al. (2022).
:::

::: notes
Verifikation: Bauen wir das Produkt richtig (gegen die Spezifikation)? Validierung: Bauen wir das richtige Produkt (für den Nutzer)? Das V-Modell XT ist der Entwicklungsstandard für IT-Systeme des Bundes und erlaubt auch inkrementelle Varianten.
:::

---

# PM-Standards im Überblick

| Standard | Herkunft | Kern |
|---|---|---|
| PMBOK Guide | Project Management Institute, USA | Prinzipien und Leistungsbereiche des PM; weltweit verbreitet |
| PRINCE2 | Großbritannien (AXELOS/PeopleCert) | prozessorientierte Methode mit Prinzipien, Themen, Prozessen; „Management by Exception“ |
| IPMA ICB | International Project Management Association (in D: GPM) | Kompetenzen von Projektmanagern; Zertifizierung Level D–A |
| ISO 21502 | internationale Norm | Leitfaden für Projektmanagement |
| DIN 69901 | deutsche Norm | Begriffe, Prozesse, Daten des PM |

::: source
In Anlehnung an Project Management Institute (2021), AXELOS (2023), International Project Management Association (2015) und ISO 21502 (2020).
:::

::: notes
Diese Standards sind keine Vorgehensmodelle im engeren Sinn, sondern Rahmenwerke für das Projektmanagement; sie lassen sich mit klassischen und agilen Entwicklungsmodellen kombinieren. ITIL (IT-Service-Management) und Six Sigma (Prozessverbesserung, DMAIC) werden oft genannt, sind aber keine PM-Standards.
:::

---

# Agile Modelle {.section}

Iterativ, inkrementell, kundenorientiert

---

# Das Agile Manifest (2001)

::: columns
**Wir schätzen …**

- **Individuen und Interaktionen** mehr als Prozesse und Werkzeuge
- **Funktionierende Software** mehr als umfassende Dokumentation
- **Zusammenarbeit mit dem Kunden** mehr als Vertragsverhandlung
- **Reagieren auf Veränderung** mehr als das Befolgen eines Plans
|||
**… und weiter**

„Das heißt, obwohl wir die Werte auf der rechten Seite wichtig finden, schätzen wir die Werte auf der linken Seite höher ein.“

Dazu: **12 Prinzipien**, z. B. frühe und kontinuierliche Auslieferung, selbstorganisierte Teams, regelmäßige Reflexion
:::

::: source
Beck et al. (2001).
:::

::: notes
Häufiges Missverständnis: Agil heißt nicht „keine Dokumentation, kein Plan“. Die rechten Werte bleiben wichtig – nur nicht wichtiger als die linken.
:::

---

# Iterativ und inkrementell

::: columns
**Klassisch**

- Analyse aller Anforderungen, dann Entwurf, Umsetzung, Test
- Nutzbares Ergebnis erst **am Ende**
- Feedback spät, Kurswechsel teuer
|||
**Agil**

- In kurzen **Iterationen** (z. B. 2 Wochen) jeweils ein nutzbares **Inkrement**
- Nach jeder Iteration **Feedback** und Neuplanung
- Risiko sinkt früh, Wert entsteht früh
:::

::: callout
LieferApp agil: Nach Sprint 1 können Pilotfahrer schon eine Unterschrift erfassen – ihr Feedback fließt in Sprint 2.
:::

---

# Scrum im Überblick

![Scrum-Ablauf: Product Backlog, Sprint Planning, Sprint Backlog, Sprint mit Daily Scrum, Increment, Review, Retrospektive](img/pm-scrum.png){width=82%}

::: source
Eigene Darstellung in Anlehnung an Schwaber und Sutherland (2020).
:::

::: notes
Scrum ist bewusst ein leichtgewichtiges Rahmenwerk: Es legt Verantwortlichkeiten, Events, Artefakte und Regeln fest, aber nicht die technischen Praktiken.
:::

---

# Scrum: Verantwortlichkeiten, Events, Artefakte

| Verantwortlichkeiten | Events | Artefakte (mit Commitment) |
|---|---|---|
| **Product Owner:** Wert, Product Backlog | **Sprint:** fester Zeitraum, max. 1 Monat | **Product Backlog** → Produktziel |
| **Scrum Master:** Wirksamkeit von Team und Scrum | **Sprint Planning:** Was und wie? Sprintziel | **Sprint Backlog** → Sprintziel |
| **Developers:** nutzbares Inkrement | **Daily Scrum:** 15 min, Fortschritt zum Sprintziel | **Increment** → Definition of Done |
| | **Sprint Review:** Ergebnis prüfen, Backlog anpassen | |
| | **Sprint Retrospective:** Zusammenarbeit verbessern | |

::: source
In Anlehnung an Schwaber und Sutherland (2020).
:::

::: notes
Prüfungsrelevant: die drei Verantwortlichkeiten, fünf Events und drei Artefakte mit ihren Commitments. Ein Scrum Team hat typischerweise 10 oder weniger Personen.
:::

---

# Scrum-Werte und empirische Säulen

::: columns
**Drei Säulen der Empirie**

- **Transparenz:** Arbeit und Fortschritt sind sichtbar
- **Überprüfung:** regelmäßig prüfen (Events)
- **Anpassung:** bei Abweichung sofort reagieren
|||
**Fünf Werte**

- **Commitment** – sich verpflichten
- **Fokus** – auf das Sprintziel
- **Offenheit** – über Arbeit und Probleme
- **Respekt** – voreinander
- **Mut** – das Richtige zu tun
:::

::: source
In Anlehnung an Schwaber und Sutherland (2020).
:::

---

# Simulation: Scrum in 25 Minuten {.exercise}

**Ball Point Game:** Das Team bringt Bälle durch alle Hände – jeder Ball muss jede Person berühren.

- Vor jeder Runde: **Schätzung**, wie viele Bälle Sie schaffen (Planning)
- Runde spielen (Sprint)
- Ergebnis zählen (Review) und **Verbesserung** vereinbaren (Retrospektive)
- Mehrere Runden wiederholen

::: notes
5 Runden à 2 min + je 1 min Planung/Retro. Regeln: Ball muss Luftzeit haben, keine Übergabe an direkte Nachbarn, Startpunkt = Endpunkt. Reflexion: Wie haben sich Schätzung und Ergebnis entwickelt? Was haben die Retrospektiven gebracht? Alternative: Lego-Scrum-Spiel (Stadt bauen nach User Stories).
:::

---

# Kanban

::: columns
![Kanban-Board mit WIP-Limits](img/pm-kanban.png){width=100%}
|||
- Arbeit **visualisieren** auf einem Board
- **WIP-Limits:** begrenzen, wie viel gleichzeitig in Arbeit ist
- Fluss **messen und verbessern** (Durchlaufzeit)
- **Pull** statt Push: neue Arbeit erst, wenn Kapazität frei
- Keine festen Iterationen und Rollen
:::

::: source
Eigene Darstellung in Anlehnung an Anderson (2010).
:::

::: notes
Kanban eignet sich besonders für kontinuierliche Arbeit (Support, Wartung, Betrieb) und lässt sich mit Scrum kombinieren (Scrumban). Im Bild ist die Spalte Entwicklung am WIP-Limit: Wer dort fertig ist, hilft im Test, statt Neues zu beginnen.
:::

---

# Weitere agile Ansätze und Skalierung {.optional}

| Ansatz | Kern |
|---|---|
| Extreme Programming (XP) | technische Praktiken: Pair Programming, testgetriebene Entwicklung, kontinuierliche Integration |
| Design Thinking | nutzerzentrierte Ideenfindung vor der Umsetzung |
| SAFe, LeSS, Nexus | Skalierung von Scrum auf viele Teams: gemeinsame Planung, Abstimmung der Abhängigkeiten |
| Herstellermodelle | z. B. Einführungsmethoden von Softwareanbietern: Phasen mit agilen Sprints innerhalb |

::: source
In Anlehnung an Kuster et al. (2022).
:::

---

# Hybride Modelle und Auswahl {.section}

Das Beste aus beiden Welten

---

# Hybrides Vorgehen

- **Klassischer Rahmen:** Projektauftrag, Phasen, Meilensteine, Budget, Lenkungsausschuss
- **Agile Umsetzung:** Entwicklung in Sprints mit Backlog, Review und Retrospektive
- Typisch für Unternehmen: Budget und Termin müssen vorab genehmigt werden, das Produkt soll iterativ entstehen

::: callout
LieferApp hybrid: Phasen Initialisierung → Konzept → **Entwicklung in 4 Sprints** → Pilot → Rollout. Meilensteine und Budget klassisch, App-Funktionen agil nach Backlog.
:::

::: source
In Anlehnung an Kuster et al. (2022).
:::

---

# Auswahl mit der Stacey-Matrix

::: columns
![Stacey-Matrix: Anforderungen und Technologie, Bereiche einfach bis chaotisch](img/pm-stacey.png){width=100%}
|||
- **Einfach:** Anforderungen und Lösung klar → klassisch
- **Kompliziert:** Expertenanalyse nötig → klassisch oder hybrid
- **Komplex:** vieles unklar, Lösung entsteht im Tun → agil
- **Chaotisch:** zuerst handeln und stabilisieren
:::

::: source
Eigene Darstellung in Anlehnung an Stacey (1996).
:::

::: notes
Weitere Kriterien: Kundenverfügbarkeit, Vertragsform (Festpreis vs. Aufwand), regulatorische Vorgaben, Teamerfahrung, Unternehmenskultur. Die Stacey-Matrix ist eine Heuristik, keine exakte Messung.
:::

---

# Klassisch, agil, hybrid im Vergleich

| Kriterium | Klassisch | Agil | Hybrid |
|---|---|---|---|
| Anforderungen | stabil, vorab bekannt | unklar, ändern sich | teils bekannt |
| Planung | vollständig vorab | rollierend je Sprint | Rahmenplan + Sprints |
| Kundeneinbindung | Anfang und Abnahme | laufend | an Meilensteinen und Reviews |
| Ergebnis | am Ende | inkrementell | inkrementell im Rahmen |
| Steuerung | Plan-Ist-Vergleich | Velocity, Burndown, Review | beides |

::: source
In Anlehnung an Kuster et al. (2022).
:::

---

# Übung: Vorgehen für Ihr Projekt wählen {.exercise}

1. Ordnen Sie Ihr Projekt in die **Stacey-Matrix** ein – wie klar sind Anforderungen und Lösungsweg?
2. Wählen Sie ein Vorgehen (klassisch, agil oder hybrid) und **begründen** Sie es mit mindestens drei Kriterien
3. Skizzieren Sie den Ablauf: **Phasen und Meilensteine** bzw. **Sprints** (Länge, Anzahl, Events)
4. Ergänzen Sie den Abschnitt *Vorgehen* in Ihrem Projektauftrag

::: notes
35 min, danach drei Gruppen mit unterschiedlichem Vorgehen kurz vorstellen lassen. Ergebnis ist Baustein für den Projektbericht.
:::

---

# Das Wichtigste in Kürze

- **Klassische** Modelle (Wasserfall, V-Modell) arbeiten in aufeinanderfolgenden Phasen mit Meilensteinen
- Standards wie **PMBOK, PRINCE2, IPMA** beschreiben das Projektmanagement unabhängig vom Entwicklungsmodell
- **Agil** heißt iterativ und inkrementell; Grundlage ist das **Agile Manifest**
- **Scrum:** drei Verantwortlichkeiten, fünf Events, drei Artefakte; **Kanban:** Visualisierung, WIP-Limits, Fluss
- **Hybride** Modelle kombinieren beides; die **Stacey-Matrix** hilft bei der Wahl

::: notes
Ausblick Termin 6: Projektplanung – Struktur, Aufwand, Termine.
:::

---

# Literatur {.references}

- Anderson, D. J. (2010). *Kanban: Successful evolutionary change for your technology business*. Blue Hole Press.
- AXELOS. (2023). *Managing successful projects with PRINCE2* (7th ed.). TSO.
- Beck, K., Beedle, M., van Bennekum, A., Cockburn, A., Cunningham, W., Fowler, M., Grenning, J., Highsmith, J., Hunt, A., Jeffries, R., Kern, J., Marick, B., Martin, R. C., Mellor, S., Schwaber, K., Sutherland, J., & Thomas, D. (2001). *Manifest für Agile Softwareentwicklung*. https://agilemanifesto.org/iso/de/manifesto.html
- International Project Management Association. (2015). *Individual competence baseline for project, programme and portfolio management* (Version 4.0). IPMA.
- ISO 21502. (2020). *Project, programme and portfolio management – Guidance on project management*. ISO.
- Kuster, J., Bachmann, C., Huber, E., Hubmann, M., Lippmann, R., Schneider, E., Schneider, P., Witschi, U., & Wüst, R. (2022). *Handbuch Projektmanagement: Agil – Klassisch – Hybrid* (5. Aufl.). Springer Gabler.
- Project Management Institute. (2021). *A guide to the project management body of knowledge (PMBOK guide)* (7th ed.). Project Management Institute.
- Royce, W. W. (1970). Managing the development of large software systems. *Proceedings of IEEE WESCON*, 1–9.
- Schwaber, K., & Sutherland, J. (2020). *The Scrum Guide*. https://scrumguides.org
- Stacey, R. D. (1996). *Complexity and creativity in organizations*. Berrett-Koehler.
