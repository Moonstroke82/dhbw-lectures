---
course: Projektmanagement
session: 4
title: Projektorganisation, Rollen und Team
subtitle: Organisationsformen · Rollen und Gremien · RACI · Teamentwicklung · Teamrollen · Selbstmanagement
program: DHBW · Wirtschaftsinformatik · W4WI_202
lang: de
---

# Projektorganisation, Rollen und Team {.title}

::: notes
Zeitplan heute (225 min): Rückblick 10 min · Organisationsformen 30 min · Rollen und Gremien 25 min · Pause 15 min · RACI + Übung 35 min · Teamentwicklung, Teamrollen 30 min · Pause 15 min · Teamübung (Turmbau o. Ä.) mit Reflexion 30 min · Gruppenübung Organigramm, RACI, Teamvereinbarung 30 min · Takeaways 5 min.
Material für die Teamübung: je Gruppe 20 Blatt Papier, 1 m Klebeband, 1 Schere (Papierturm) oder Marshmallow Challenge.
:::

---

# Rückblick: User Story prüfen {.exercise}

Was stimmt an diesen Stories nicht? Verbessern Sie sie.

1. „Als Nutzer möchte ich, dass die App gut ist.“
2. „Als Entwickler möchte ich eine PostgreSQL-Datenbank.“
3. „Als Disponent möchte ich Touren planen, Fahrer zuweisen, Rechnungen schreiben und Statistiken sehen.“

::: notes
1: Rolle zu allgemein, nicht testbar, kein Nutzen. 2: technische Aufgabe ohne Nutzen für eine Nutzerrolle (eher Task). 3: zu groß, nicht Small – in mehrere Stories zerlegen.
:::

---

# Projektorganisation {.section}

Wie ein Projekt in das Unternehmen eingebunden wird

---

# Aufbau- und Ablauforganisation

::: columns
**Aufbauorganisation**

- **Wer** ist beteiligt?
- Rollen, Befugnisse, Gremien, Berichtswege
- Ergebnis: Projektorganigramm, Rollenbeschreibungen, RACI
|||
**Ablauforganisation**

- **Wie** und **wann** wird gearbeitet?
- Phasen, Prozesse, Meetings, Entscheidungswege
- Ergebnis: Vorgehensmodell, Projektpläne, Kommunikationsplan
:::

::: callout
Projekte liegen **quer** zur Linienorganisation: Mitarbeitende kommen aus verschiedenen Abteilungen. Die Projektorganisation regelt, wer wem was zu sagen hat.
:::

::: source
In Anlehnung an Bea et al. (2020).
:::

---

# Drei Grundformen der Projektorganisation

![Einfluss-, Matrix- und reine Projektorganisation als Organigramme](img/pm-organisationsformen.png){width=95%}

- **Einfluss-/Stabs-PO:** Projektleitung koordiniert und berät, hat aber keine Weisungsbefugnis
- **Matrix-PO:** Team bleibt in der Linie; Projektleitung weist fachlich-projektbezogen an, Linie disziplinarisch
- **Reine PO:** Team wird für die Projektdauer aus der Linie herausgelöst und der Projektleitung unterstellt

::: source
Eigene Darstellung in Anlehnung an Bea et al. (2020) und Kuster et al. (2022).
:::

---

# Organisationsformen im Vergleich

| | Einfluss-PO | Matrix-PO | Reine PO |
|---|---|---|---|
| Befugnis Projektleitung | gering | geteilt | hoch |
| Bindung der Mitarbeitenden | Linie | Linie und Projekt | Projekt |
| Vorteile | einfach, flexibel, wenig Umbau | Ressourcen geteilt, Know-how bleibt in Linie | klare Verantwortung, schnelle Entscheidungen |
| Nachteile | langsame Entscheidungen, wenig Durchsetzung | Konflikte zwischen Linie und Projekt | Rückkehr in die Linie, Ressourcen gebunden |
| Geeignet für | kleine, wenig kritische Projekte | mittlere Projekte, häufigster Fall | große, kritische, lange Projekte |

::: source
In Anlehnung an Bea et al. (2020) und Kuster et al. (2022).
:::

::: notes
LieferApp: Matrix-PO – die Fahrer, Disponenten und IT-Mitarbeitenden arbeiten teilweise im Projekt, bleiben aber in ihren Abteilungen. Typischer Konflikt: Die Disposition braucht ihre Leute in der Hochsaison, das Projekt auch. Lösung: Ressourcen im Lenkungsausschuss verbindlich vereinbaren.
:::

---

# Rollen und Gremien

::: cards
### Auftraggeber / Sponsor
Erteilt den Auftrag, stellt Budget bereit, trifft Grundsatzentscheidungen, nimmt ab.
### Lenkungsausschuss
Steuerungsgremium aus Auftraggeber und Führungskräften: Meilensteine, Eskalationen, Prioritäten.
### Projektleitung
Plant, organisiert, steuert; verantwortet Ziele in Zeit, Budget und Qualität; führt das Team.
### Projektteam
Erarbeitet die Ergebnisse der Arbeitspakete; Teilprojektleitungen bei größeren Projekten.
### Fachexperten, Key User
Bringen Wissen aus Fachbereichen ein, testen, schulen Kollegen.
### PMO
Projektmanagement-Office: Standards, Methoden, Werkzeuge, Portfolio-Überblick.
:::

::: source
In Anlehnung an Kuster et al. (2022) und Project Management Institute (2021).
:::

---

# Rollen in agilen Projekten

| Scrum-Rolle | Verantwortung | Entspricht klassisch etwa |
|---|---|---|
| Product Owner | maximiert den Wert des Produkts, verantwortet das Product Backlog | fachliche Projektleitung, Auftraggebersicht |
| Scrum Master | verantwortet die Wirksamkeit des Teams und von Scrum, beseitigt Hindernisse | Coach, Teil der Projektleitung |
| Developers | erstellen in jedem Sprint ein nutzbares Inkrement, organisieren sich selbst | Projektteam |

::: callout
In Scrum gibt es **keine Projektleitung** im klassischen Sinn: Die Aufgaben verteilen sich auf die drei Verantwortlichkeiten. Details in Termin 5.
:::

::: source
In Anlehnung an Schwaber und Sutherland (2020).
:::

---

# Projektverantwortung: Kompetenzen der Projektleitung

- **Fachlich:** versteht Thema und Umfeld des Projekts
- **Methodisch:** plant, schätzt, steuert, managt Risiken
- **Sozial:** führt ohne disziplinarische Macht, kommuniziert, löst Konflikte
- **Persönlich:** entscheidet, bleibt belastbar, reflektiert sich selbst

::: callout
Das Kongruenzprinzip: **Aufgabe, Kompetenz (Befugnis) und Verantwortung** müssen zusammenpassen. Wer für das Budget verantwortlich ist, muss auch darüber verfügen dürfen.
:::

::: source
In Anlehnung an Bea et al. (2020) und International Project Management Association (2015).
:::

---

# RACI-Matrix

| Aufgabe | Auftraggeber | Projektleitung | Entwickler | Key User Fahrer | Betriebsrat |
|---|---|---|---|---|---|
| Projektauftrag freigeben | A | R | | | I |
| Anforderungen erheben | I | A | C | R | C |
| App entwickeln | | A | R | C | |
| Betriebsvereinbarung | A | R | | C | R |
| Abnahme Pilot | A | R | C | C | I |

::: callout
**R** Responsible – führt aus · **A** Accountable – trägt die Verantwortung, entscheidet (genau eine Person je Aufgabe) · **C** Consulted – wird vorher gefragt · **I** Informed – wird informiert
:::

::: source
In Anlehnung an Project Management Institute (2021).
:::

::: notes
Prüfregeln: jede Zeile genau ein A, mindestens ein R; Spalten mit sehr vielen R deuten auf Überlastung hin; Spalten ohne Eintrag stellen die Rolle infrage.
:::

---

# Übung: RACI prüfen {.exercise}

Finden Sie die Fehler in dieser Matrix:

| Aufgabe | Projektleitung | Entwicklerin | Tester | Auftraggeber |
|---|---|---|---|---|
| Testkonzept erstellen | A | | R | A |
| Schnittstelle bauen | | R | C | |
| Go-live entscheiden | R | I | I | |
| Schulung durchführen | A, R | | | I |

::: notes
Lösung: Zeile 1 hat zwei A (genau eines, i. d. R. Projektleitung). Zeile 2 hat kein A (z. B. Projektleitung A). Zeile 3 hat kein A – der Go-live wird vom Auftraggeber entschieden (A), die Projektleitung bereitet vor (R). Zeile 4: A und R bei einer Person ist zulässig; aber wer führt die Schulung tatsächlich durch? Key User als R wäre realistischer.
:::

---

# Das Projektteam {.section}

Vom Haufen zum Hochleistungsteam

---

# Warum Teams – und was sie ausmacht

::: columns
**Vorteile**

- unterschiedliches Wissen und Perspektiven
- bessere Lösungen bei komplexen Aufgaben
- gegenseitige Unterstützung und Motivation
|||
**Merkmale eines Teams**

- gemeinsames Ziel
- klare Rollen und Regeln
- gegenseitige Abhängigkeit
- Wir-Gefühl und Vertrauen
:::

- Bei der Auswahl berücksichtigen: Fachwissen, Verfügbarkeit, Persönlichkeit, Teamgröße (agil: etwa 10 oder weniger)

::: source
In Anlehnung an Kuster et al. (2022) und Schwaber und Sutherland (2020).
:::

---

# Teamentwicklung nach Tuckman

![Phasen Forming, Storming, Norming, Performing, Adjourning mit Leistungskurve](img/pm-tuckman.png){width=92%}

- Jede Phase ist **normal** – auch Konflikte im Storming
- Die Projektleitung unterstützt je nach Phase: Orientierung geben, Konflikte moderieren, Regeln vereinbaren, delegieren, würdigen

::: source
Eigene Darstellung in Anlehnung an Tuckman (1965) und Tuckman und Jensen (1977).
:::

::: notes
Wechselt ein Teammitglied oder ändert sich das Ziel, beginnt der Prozess teilweise neu. Frage an die Gruppen: In welcher Phase ist Ihre Projektgruppe gerade?
:::

---

# Teamrollen nach Belbin {.optional}

| Gruppe | Rollen | Beitrag |
|---|---|---|
| Handlungsorientiert | Macher, Umsetzer, Perfektionist | treiben an, setzen um, achten auf Qualität |
| Kommunikationsorientiert | Koordinator, Teamarbeiter, Wegbereiter | steuern, verbinden, bringen Kontakte |
| Wissensorientiert | Neuerer/Erfinder, Beobachter, Spezialist | Ideen, kritische Bewertung, Fachwissen |

- Jede Rolle hat Stärken und **zulässige Schwächen**
- Gute Teams decken möglichst viele Rollen ab

::: source
In Anlehnung an Belbin (2010).
:::

---

# Teambuilding: die Teamvereinbarung

Ein Team einigt sich früh auf Spielregeln:

- **Ziele:** Was wollen wir als Team erreichen (z. B. Note, Lernziel)?
- **Kommunikation:** Kanäle, Antwortzeiten, Ablage (z. B. Teams, Git, Wiki)
- **Meetings:** fester Termin, Agenda, Protokoll
- **Entscheidungen:** Konsens, Mehrheit oder Verantwortliche entscheiden
- **Verbindlichkeit:** Was passiert, wenn Aufgaben nicht erledigt werden?
- **Konflikte:** Wie sprechen wir Probleme an?

::: notes
Die Teamvereinbarung ist Teil des Projektberichts (Anhang) und wird bei der Reflexion am Ende wieder aufgegriffen: Was hat funktioniert?
:::

---

# Selbstmanagement im Projekt {.optional}

::: cards
### Prioritäten setzen
Eisenhower: wichtig vs. dringend – Wichtiges planen, nicht nur Dringendes erledigen.
### Zeit blocken
Feste Zeitblöcke für Projektarbeit, Ablenkungen bündeln.
### Kleine Schritte
Aufgaben so schneiden, dass sie in wenigen Stunden fertig sind.
### Nein sagen
Zusagen nur, wenn die Kapazität da ist – Überlastung früh melden.
:::

---

# Teamübung: Der Papierturm {.exercise}

- Bauen Sie in **15 Minuten** aus 20 Blatt Papier und 1 m Klebeband den **höchsten freistehenden Turm**
- Planung erlaubt, Material erst nach 5 Minuten Planung

**Reflexion:**

1. Wer hat welche Rolle übernommen (Belbin)?
2. Wie wurden Entscheidungen getroffen?
3. Was würden Sie beim nächsten Mal anders machen?

::: notes
30 min inkl. Reflexion. Die Zeitangabe steht hier ausnahmsweise auf der Folie, weil sie Teil der Spielregel ist. Alternativ Marshmallow Challenge (Spaghetti, Klebeband, Schnur, Marshmallow). Reflexion auf Tuckman und Belbin beziehen.
:::

---

# Übung: Organisation Ihres Projekts {.exercise}

1. Wählen Sie eine **Organisationsform** für Ihr Projekt und begründen Sie sie
2. Zeichnen Sie das **Projektorganigramm** mit Auftraggeber, Gremien, Projektleitung, Team
3. Erstellen Sie eine **RACI-Matrix** für mindestens acht Aufgaben
4. Schreiben Sie Ihre **Teamvereinbarung** für die Gruppenarbeit im Kurs

::: notes
30 min, Rest als Hausaufgabe. Unterscheiden: die Rollen im geplanten Projekt (fiktiv oder real) und die Rollen in der studentischen Gruppe (Teamvereinbarung).
:::

---

# Das Wichtigste in Kürze

- Die **Projektorganisation** regelt Rollen, Befugnisse und Berichtswege quer zur Linie
- **Einfluss-, Matrix- und reine Projektorganisation** unterscheiden sich in der Befugnis der Projektleitung
- Wichtige Rollen: **Auftraggeber, Lenkungsausschuss, Projektleitung, Team**; agil: **Product Owner, Scrum Master, Developers**
- Die **RACI-Matrix** klärt Verantwortung – genau ein A je Aufgabe
- Teams durchlaufen **Forming, Storming, Norming, Performing, Adjourning**; Spielregeln helfen

::: notes
Ausblick Termin 5: Vorgehensmodelle klassisch, agil, hybrid.
:::

---

# Literatur {.references}

- Bea, F. X., Scheurer, S., & Hesselmann, S. (2020). *Projektmanagement* (3. Aufl.). UVK Verlag.
- Belbin, R. M. (2010). *Team roles at work* (2nd ed.). Butterworth-Heinemann.
- International Project Management Association. (2015). *Individual competence baseline for project, programme and portfolio management* (Version 4.0). IPMA.
- Kuster, J., Bachmann, C., Huber, E., Hubmann, M., Lippmann, R., Schneider, E., Schneider, P., Witschi, U., & Wüst, R. (2022). *Handbuch Projektmanagement: Agil – Klassisch – Hybrid* (5. Aufl.). Springer Gabler.
- Project Management Institute. (2021). *A guide to the project management body of knowledge (PMBOK guide)* (7th ed.). Project Management Institute.
- Schwaber, K., & Sutherland, J. (2020). *The Scrum Guide*. https://scrumguides.org
- Tuckman, B. W. (1965). Developmental sequence in small groups. *Psychological Bulletin, 63*(6), 384–399.
- Tuckman, B. W., & Jensen, M. A. C. (1977). Stages of small-group development revisited. *Group & Organization Studies, 2*(4), 419–427.
