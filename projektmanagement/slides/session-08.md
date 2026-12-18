---
course: Projektmanagement
session: 8
title: Steuerung, Qualität, Kommunikation und Abschluss
subtitle: Kick-off · Controlling-Regelkreis · Statusbericht, MTA, Earned Value, Burndown · Änderungen · Qualität · Kommunikation und Konflikte · Projektabschluss
program: DHBW · Wirtschaftsinformatik · W4WI_202
lang: de
---

# Steuerung, Qualität, Kommunikation und Abschluss {.title}

::: notes
Zeitplan heute (225 min): Rückblick 5 min · Kick-off, Regelkreis 15 min · Steuerungsinstrumente (Status, MTA, EVA, Burndown) 40 min · Übung EVA 15 min · Pause 15 min · Änderungs- und Qualitätsmanagement 20 min · Kommunikation und Konflikte 30 min · Pause 15 min · Projektabschluss 20 min · Gruppenübung Steuerungs-, Kommunikations- und Abschlusskonzept 40 min · Takeaways 5 min · Puffer 5 min.
:::

---

# Rückblick: Risiko richtig formuliert? {.exercise}

Verbessern Sie die Risikobeschreibungen:

1. „Technik“
2. „Der Entwickler ist krank.“
3. „Weil die Testdaten erst spät verfügbar sind, könnten Fehler erst im Pilot auffallen, was Nacharbeit von zwei Wochen verursacht.“

::: notes
1 zu unkonkret. 2 ist ein Problem (eingetreten), kein Risiko – Risiko wäre: „Weil nur ein Entwickler die Schnittstelle kennt, könnte bei Ausfall …“. 3 ist gut formuliert (Ursache – Ereignis – Auswirkung).
:::

---

# Projektdurchführung und Steuerung {.section}

Plan und Wirklichkeit zusammenbringen

---

# Der Kick-off

Der **Kick-off** markiert den offiziellen Start der Umsetzung.

- **Ziele:** gemeinsames Verständnis, Motivation, Commitment, Teamgefühl
- **Inhalte:** Ausgangslage und Ziele, Scope, Vorgehen und Plan, Rollen, Spielregeln, Kommunikation, nächste Schritte
- **Teilnehmende:** Auftraggeber, Projektteam, wichtige Stakeholder
- Der Auftraggeber **eröffnet** – das zeigt die Bedeutung des Projekts

::: source
In Anlehnung an Kuster et al. (2022).
:::

---

# Der Controlling-Regelkreis

![Regelkreis: Planen, Erfassen, Vergleichen, Steuern](img/pm-regelkreis.png){width=78%}

- Gesteuert werden **Leistung, Termine, Kosten, Qualität, Risiken**
- Steuerungsmaßnahmen: Ressourcen umverteilen, Umfang reduzieren, Termin oder Budget anpassen (über den Auftraggeber)

::: source
Eigene Darstellung in Anlehnung an DIN 69901-2 (2009).
:::

::: notes
Controlling heißt steuern, nicht nur kontrollieren. Ohne Maßnahmen ist ein Soll-Ist-Vergleich wertlos.
:::

---

# Der Statusbericht

| Bereich | Status | Kommentar |
|---|---|---|
| Gesamt | gelb | Integration verzögert, Go-live noch haltbar |
| Leistung | grün | 18 von 24 Must-have-Stories fertig |
| Termine | gelb | M2 App-Beta 1 Woche später (KW 15) |
| Kosten | grün | 94.000 € von 200.000 € verbraucht, im Plan |
| Risiken | rot | R2 Schnittstelle: Lieferung TMS-Anbieter offen |
| Entscheidungsbedarf | | Freigabe von 2 zusätzlichen externen PT |

::: callout
Ampel: **grün** im Plan · **gelb** Abweichung, im Projekt lösbar · **rot** Ziel gefährdet, Entscheidung des Auftraggebers nötig
:::

::: notes
Gute Statusberichte sind kurz (eine Seite), ehrlich (keine „Wassermelonen“: außen grün, innen rot) und enden mit konkretem Entscheidungsbedarf. Ergänzend: Protokolle der Statusmeetings mit Entscheidungen und Aufgaben (Wer, Was, Bis wann).
:::

---

# Meilensteintrendanalyse (MTA)

::: columns
![Meilensteintrendanalyse mit drei Meilensteinen](img/pm-mta.png){width=100%}
|||
- Zu jedem Berichtszeitpunkt wird der **prognostizierte Termin** jedes Meilensteins eingetragen
- **waagerecht:** Termin stabil
- **steigend:** Verzögerung
- **fallend:** früher fertig
- Linie trifft die **Diagonale**: Meilenstein erreicht
:::

::: source
Eigene Darstellung in Anlehnung an Kuster et al. (2022).
:::

::: notes
Im Beispiel: M1 pünktlich erreicht; M2 und M3 rutschen seit Woche 4 – der Trend ist wichtiger als der Einzelwert. Die MTA zeigt früh, ob Prognosen systematisch zu optimistisch sind.
:::

---

# Earned-Value-Analyse

::: columns
![Earned-Value-Kurven PV, EV und AC am Stichtag](img/pm-eva.png){width=100%}
|||
- **PV** (Planned Value): geplante Kosten der bis jetzt geplanten Arbeit
- **EV** (Earned Value): geplante Kosten der tatsächlich erledigten Arbeit
- **AC** (Actual Cost): tatsächliche Kosten
- **BAC:** Gesamtbudget
:::

::: source
Eigene Darstellung in Anlehnung an Project Management Institute (2021).
:::

::: notes
Der Kern: EV verbindet Leistung und Kosten. Ohne EV sieht man nur „100 T€ geplant, 95 T€ ausgegeben – alles gut“, obwohl erst Arbeit im Wert von 80 T€ erledigt ist.
:::

---

# Earned Value: Kennzahlen

| Kennzahl | Formel | LieferApp (Monat 5) | Bedeutung |
|---|---|---|---|
| Planabweichung SV | EV − PV | 80 − 100 = **−20 T€** | hinter dem Plan |
| Kostenabweichung CV | EV − AC | 80 − 95 = **−15 T€** | teurer als geplant |
| Terminindex SPI | EV ÷ PV | **0,80** | 80 % des geplanten Fortschritts |
| Kostenindex CPI | EV ÷ AC | **0,84** | je 1 € Kosten 0,84 € Leistung |
| Prognose EAC | BAC ÷ CPI | 200 ÷ 0,84 ≈ **238 T€** | erwartete Gesamtkosten |

::: callout
SPI und CPI **< 1** sind schlecht, **> 1** gut. Die EAC-Formel unterstellt, dass die bisherige Kosteneffizienz anhält.
:::

::: source
In Anlehnung an Project Management Institute (2021).
:::

::: notes
Exakt: CPI = 0,842; EAC = 237,5 T€. Weitere Formel: ETC = EAC − AC (Restkosten) ≈ 142,5 T€. Fertigstellungsgrad = EV ÷ BAC = 40 %.
:::

---

# Übung: Earned Value {.exercise}

Ein Projekt hat ein Budget (BAC) von **500.000 €**. Am Stichtag gilt:

- geplant waren Arbeiten im Wert von **240.000 €** (PV)
- erledigt sind Arbeiten im Wert von **200.000 €** (EV)
- ausgegeben wurden **250.000 €** (AC)

Berechnen Sie SV, CV, SPI, CPI und EAC und beurteilen Sie die Lage in zwei Sätzen.

::: notes
SV = −40.000 €, CV = −50.000 €, SPI = 0,83, CPI = 0,80, EAC = 500.000 ÷ 0,8 = 625.000 €. Das Projekt ist hinter dem Plan und teurer als geplant; bei gleichbleibender Effizienz überschreitet es das Budget um 125.000 € → Statusampel rot, Entscheidung des Auftraggebers (Umfang reduzieren, Budget erhöhen, Effizienz steigern).
:::

---

# Steuerung in agilen Projekten

::: columns
![Sprint-Burndown-Chart mit idealer und tatsächlicher Linie](img/pm-burndown.png){width=100%}
|||
- **Burndown:** verbleibende Arbeit im Sprint
- **Velocity:** erledigte Story Points pro Sprint → Prognose für das Release
- **Sprint Review:** Inkrement mit Stakeholdern prüfen
- **Transparenz** über Board und Daily Scrum
:::

::: source
Eigene Darstellung in Anlehnung an Cohn (2005).
:::

::: notes
Im Beispiel liegt das Team über der idealen Linie: Das Sprintziel ist gefährdet. Gegenmaßnahme im Team (Daily Scrum): Fokus auf wenige Stories, gemeinsam fertigstellen; gegebenenfalls mit dem Product Owner Umfang neu verhandeln.
:::

---

# Änderungsmanagement

- Änderungen sind normal – **unkontrollierte** Änderungen gefährden das Projekt (*Scope Creep*)
- Klassisch: formaler **Änderungsantrag** (*Change Request*)

::: layers
- 1 Beantragen: Was soll sich ändern, warum?
- 2 Bewerten: Auswirkung auf Leistung, Termine, Kosten, Risiken
- 3 Entscheiden: Auftraggeber bzw. Lenkungsausschuss
- 4 Umsetzen und dokumentieren: Pläne und Projektauftrag anpassen
:::

- Agil: neue Anforderungen kommen ins **Product Backlog** und werden vom Product Owner priorisiert

::: source
In Anlehnung an Kuster et al. (2022).
:::

---

# Qualitätsmanagement im Projekt

::: columns
**Qualität planen**

- Qualitätsziele aus Anforderungen ableiten
- Qualitätsplan: Prüfungen, Kriterien, Verantwortliche
- *Definition of Done* im agilen Projekt
|||
**Qualität sichern und prüfen**

- Reviews, Tests (Unit, Integration, Abnahme)
- Abnahme an Meilensteinen (Quality Gates)
- Lessons Learned und Retrospektiven: Prozess verbessern
:::

::: callout
Qualität bedeutet, die **Anforderungen** zu erfüllen – nicht „so gut wie möglich“. Zu viel Qualität („Gold Plating“) kostet Zeit und Geld ohne Nutzen.
:::

::: source
In Anlehnung an ISO 9001 (2015) und Kuster et al. (2022).
:::

::: notes
Bezug zum PDCA-Zyklus (Plan–Do–Check–Act) der kontinuierlichen Verbesserung. Beispiel Definition of Done LieferApp: Code reviewt, Unit-Tests grün, auf Testgerät mit Handschuhen geprüft, Akzeptanzkriterien erfüllt, Doku aktualisiert.
:::

---

# Kommunikation und Konflikte {.section}

Der menschliche Teil der Steuerung

---

# Der Kommunikationsplan

| Was | Wer → an wen | Wie | Wann |
|---|---|---|---|
| Statusbericht | Projektleitung → Lenkungsausschuss | Bericht, Meeting | alle 2 Wochen |
| Daily Stand-up | Team | Board, 15 min | täglich |
| Sprint Review | Team → Fahrer, Disposition | Demo | alle 2 Wochen |
| Projekt-Newsletter | Projektleitung → alle Mitarbeitenden | Intranet | monatlich |
| Info Betriebsrat | Projektleitung → Betriebsrat | Gespräch | vor jedem Meilenstein |

::: callout
Der Kommunikationsplan folgt aus der **Stakeholderanalyse**: Wer braucht welche Information, wie oft, in welcher Form?
:::

---

# Kommunikation: vier Seiten einer Nachricht

::: cards
### Sachinhalt
Worüber informiere ich?
*„Die Schnittstelle ist noch nicht fertig.“*
### Selbstkundgabe
Was gebe ich von mir preis?
*„Ich mache mir Sorgen.“*
### Beziehung
Was halte ich von dir?
*„Du hast es nicht im Griff.“*
### Appell
Wozu will ich dich bewegen?
*„Kümmere dich darum!“*
:::

- Missverständnisse entstehen, wenn Sender und Empfänger **verschiedene Seiten** betonen

::: source
In Anlehnung an Schulz von Thun (1981).
:::

::: notes
Praktische Regeln für Projektkommunikation: Ich-Botschaften, aktiv zuhören, Fakten von Bewertungen trennen, Entscheidungen schriftlich festhalten, schlechte Nachrichten früh überbringen.
:::

---

# Konflikte im Projekt

::: columns
**Typische Ursachen**

- Ziele: Linie vs. Projekt, Termin vs. Qualität
- Ressourcen: wer bekommt die Entwickler?
- Rollen: unklare Verantwortung
- Beziehung: Persönlichkeit, Kommunikation
|||
**Umgang**

- früh ansprechen, Interessen statt Positionen klären
- Sachebene und Beziehungsebene trennen
- Eskalation über Lenkungsausschuss, wenn das Team nicht weiterkommt
- bei verhärteten Konflikten: Moderation, Mediation
:::

::: callout
Glasl: Konflikte eskalieren in **neun Stufen** – von Verhärtung bis „gemeinsam in den Abgrund“. Je früher eingegriffen wird, desto eher sind Win-Win-Lösungen möglich.
:::

::: source
In Anlehnung an Glasl (2020).
:::

---

# Projektabschluss {.section}

Sauber beenden statt „Never Ending Story“

---

# Aktivitäten beim Projektabschluss

::: cards
### Abnahme
Ergebnis gegen Abnahmekriterien prüfen, Abnahmeprotokoll unterschreiben lassen.
### Übergabe
An Linie bzw. Betrieb: Dokumentation, Schulung, Support, Verantwortung.
### Abschlussbericht
Ziele erreicht? Termine, Kosten, Qualität im Soll-Ist-Vergleich.
### Lessons Learned
Was lief gut, was nicht, was nehmen wir mit?
### Auflösung
Team würdigen, Ressourcen freigeben, Verträge und Kosten abschließen.
### Wirkung messen
Nach einigen Monaten: Wurden die Nutzenziele erreicht?
:::

::: source
In Anlehnung an DIN 69901-2 (2009) und Kuster et al. (2022).
:::

::: notes
Ohne formalen Abschluss laufen Projekte weiter („Kannst du noch schnell …?“), Kosten werden weiter gebucht und Erfahrungen gehen verloren.
:::

---

# Abnahme und Lessons Learned

::: columns
**Abnahmekriterien LieferApp**

- alle Must-have-Stories erfüllt
- Pilot mit 10 Fahrern über 2 Wochen ohne kritische Fehler
- 95 % der Nachweise ≤ 15 min im TMS
- alle 60 Fahrer geschult
- Betriebshandbuch an IT-Betrieb übergeben
|||
**Lessons-Learned-Workshop**

- Was lief gut? → beibehalten
- Was lief schlecht? → Ursachen
- Was würden wir anders machen?
- Ergebnisse **ablegen**, damit andere Projekte davon lernen
:::

::: notes
Abnahmekriterien sollten bereits im Projektauftrag bzw. in den Akzeptanzkriterien stehen. Lessons Learned nicht erst am Ende, sondern auch an Meilensteinen bzw. in jeder Retrospektive.
:::

---

# Übung: Steuerung, Kommunikation und Abschluss {.exercise}

Für Ihr Gruppenprojekt:

1. **Steuerungskonzept:** Welche Kennzahlen und Instrumente nutzen Sie (Statusbericht, MTA, EVA, Burndown)? Erstellen Sie einen **Beispiel-Statusbericht** zu einem selbst gewählten Stichtag
2. **Kommunikationsplan** mit mindestens fünf Einträgen
3. **Abschlusskonzept:** Abnahmekriterien, Übergabe, Lessons Learned

::: notes
40 min. Damit liegen alle Bausteine des Projektberichts vor. Hinweis auf Termin 9: Projektwerkstatt mit Feedback zum Berichtsentwurf – Entwurf mitbringen.
:::

---

# Das Wichtigste in Kürze

- Steuerung ist ein **Regelkreis**: planen, erfassen, vergleichen, steuern
- Instrumente: **Statusbericht** (Ampel), **Meilensteintrendanalyse**, **Earned Value** (SV, CV, SPI, CPI, EAC), **Burndown** und Velocity
- Änderungen laufen über das **Änderungsmanagement** bzw. das Product Backlog
- Qualität heißt Anforderungen erfüllen; **Kommunikationsplan** folgt aus der Stakeholderanalyse; Konflikte früh ansprechen
- Abschluss: **Abnahme, Übergabe, Abschlussbericht, Lessons Learned, Auflösung**

::: notes
Ausblick Termin 9: Führung, Interkulturalität und Projektwerkstatt.
:::

---

# Literatur {.references}

- Cohn, M. (2005). *Agile estimating and planning*. Prentice Hall.
- DIN 69901-2. (2009). *Projektmanagement – Projektmanagementsysteme – Teil 2: Prozesse, Prozessmodell*. Beuth.
- Glasl, F. (2020). *Konfliktmanagement: Ein Handbuch für Führung, Beratung und Mediation* (12. Aufl.). Haupt; Freies Geistesleben.
- ISO 9001. (2015). *Quality management systems – Requirements*. ISO.
- Kuster, J., Bachmann, C., Huber, E., Hubmann, M., Lippmann, R., Schneider, E., Schneider, P., Witschi, U., & Wüst, R. (2022). *Handbuch Projektmanagement: Agil – Klassisch – Hybrid* (5. Aufl.). Springer Gabler.
- Project Management Institute. (2021). *A guide to the project management body of knowledge (PMBOK guide)* (7th ed.). Project Management Institute.
- Schulz von Thun, F. (1981). *Miteinander reden 1: Störungen und Klärungen*. Rowohlt.
