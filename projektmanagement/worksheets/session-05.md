---
course: Projektmanagement
session: 5
title: Vorgehensmodelle – klassisch, agil, hybrid
subtitle: Übungen zu Wasserfall und V-Modell, Scrum, Kanban und zur Wahl des Vorgehens
program: DHBW · Wirtschaftsinformatik · W4WI_202
lang: de
---

Dieses Arbeitsblatt vertieft Termin 5. Grundlage sind Kuster et al. (2022), der Scrum Guide (Schwaber & Sutherland, 2020) und das Agile Manifest (Beck et al., 2001).

## Scrum-Begriffe

Ordnen Sie zu: Verantwortlichkeit, Event oder Artefakt – und wer ist hauptsächlich zuständig?

(a) Sprint Review · (b) Product Backlog · (c) Daily Scrum · (d) Product Owner · (e) Increment · (f) Sprint Retrospective · (g) Sprint Backlog · (h) Scrum Master

::: answer lines=5
:::

::: solution
Verantwortlichkeiten: d, h. Events: a (Scrum Team mit Stakeholdern), c (Developers), f (Scrum Team). Artefakte: b (Product Owner verantwortet), e (Developers erstellen; Commitment: Definition of Done), g (Developers; Commitment: Sprintziel). Product Backlog → Commitment Produktziel.
:::

## Richtig oder falsch?

Korrigieren Sie falsche Aussagen.

1. In Scrum verteilt der Scrum Master die Aufgaben an die Developers.
2. Agile Projekte brauchen keine Dokumentation.
3. Im V-Modell werden die Tests erst nach der Implementierung geplant.
4. Ein Sprint darf höchstens einen Monat dauern.
5. Kanban schreibt feste Iterationen von zwei Wochen vor.
6. Ein hybrides Vorgehen kann klassische Meilensteine mit agiler Entwicklung kombinieren.

::: answer lines=7
:::

::: solution
1. Falsch – die Developers organisieren sich selbst; der Scrum Master sorgt für Wirksamkeit und beseitigt Hindernisse.
2. Falsch – das Manifest stellt funktionierende Software *höher*, Dokumentation bleibt wichtig.
3. Falsch – jede Testebene wird zusammen mit der zugehörigen Spezifikationsebene geplant.
4. Richtig.
5. Falsch – Kanban hat keine festen Iterationen; Kern sind Visualisierung, WIP-Limits, Fluss.
6. Richtig.
:::

## Vorgehen wählen

Empfehlen Sie für jedes Projekt ein Vorgehen und begründen Sie mit der Stacey-Matrix und mindestens einem weiteren Kriterium.

1. Ein Startup entwickelt eine neue App für Pflegekräfte; was Nutzer wirklich brauchen, ist unklar.
2. Ein Rechenzentrum tauscht 200 Server nach einem bewährten Verfahren gegen neue Modelle.
3. Eine Bank führt eine regulatorisch vorgeschriebene Meldesoftware ein; Termin und Pflichtfunktionen stehen fest, die Oberfläche soll mit den Fachbereichen entstehen.

::: answer lines=8
:::

::: solution
1. **Agil (Scrum):** Anforderungen unklar (komplex); früher Nutzerkontakt und schnelles Feedback wichtig; Startup flexibel.
2. **Klassisch:** Anforderungen und Lösung bekannt (einfach); Planbarkeit, Wiederholbarkeit, Wartungsfenster.
3. **Hybrid:** fester Termin und Pflichtumfang (klassischer Rahmen, Meilensteine, Nachweise für die Aufsicht), Oberfläche iterativ mit Fachbereichen (Sprints, Reviews).
:::

## Kanban-Board analysieren

Ein Support-Team hat die Spalten *Neu (25) · In Arbeit (9, WIP-Limit 4) · Test (1, WIP-Limit 3) · Erledigt*. Die Durchlaufzeiten steigen. Was ist das Problem, und was schlagen Sie vor?

::: answer lines=5
:::

::: solution
In Arbeit überschreitet das WIP-Limit deutlich (9 statt 4): Es wird zu viel gleichzeitig begonnen, Kontextwechsel verlangsamen alles. Vorschlag: WIP-Limit einhalten (nichts Neues beginnen, bis Kapazität frei ist – Pull-Prinzip), zuerst angefangene Tickets fertigstellen („Stop starting, start finishing“), Engpass analysieren (warum bleibt Arbeit liegen – Rückfragen, Abhängigkeiten?), Durchlaufzeit messen.
:::

## Klausurübung: klassisch vs. agil

(a) Nennen Sie die vier Wertepaare des Agilen Manifests. (b) Vergleichen Sie Wasserfallmodell und Scrum anhand von vier Kriterien. (c) Beschreiben Sie den Ablauf eines Sprints mit allen Events.

::: answer lines=12
:::

::: solution
(a) Individuen und Interaktionen > Prozesse und Werkzeuge; funktionierende Software > umfassende Dokumentation; Zusammenarbeit mit dem Kunden > Vertragsverhandlung; Reagieren auf Veränderung > Befolgen eines Plans.
(b) Anforderungen (vorab fix vs. fortlaufend verfeinert), Ergebnis (am Ende vs. inkrementell je Sprint), Kundeneinbindung (Anfang/Abnahme vs. laufend in Reviews), Änderungen (teuer, Änderungsprozess vs. erwünscht, Backlog), Planung (vollständig vorab vs. rollierend), Rollen (Projektleitung vs. PO/SM/Developers).
(c) Sprint Planning (Sprintziel, Auswahl aus dem Product Backlog, Plan → Sprint Backlog) → täglich Daily Scrum (15 min, Fortschritt zum Sprintziel) → Sprint Review (Inkrement mit Stakeholdern prüfen, Backlog anpassen) → Sprint Retrospective (Zusammenarbeit verbessern) → nächster Sprint. Laufend: Backlog Refinement.
:::

## Literatur {.references}

- Beck, K., Beedle, M., van Bennekum, A., Cockburn, A., Cunningham, W., Fowler, M., Grenning, J., Highsmith, J., Hunt, A., Jeffries, R., Kern, J., Marick, B., Martin, R. C., Mellor, S., Schwaber, K., Sutherland, J., & Thomas, D. (2001). *Manifest für Agile Softwareentwicklung*. https://agilemanifesto.org/iso/de/manifesto.html
- Kuster, J., Bachmann, C., Huber, E., Hubmann, M., Lippmann, R., Schneider, E., Schneider, P., Witschi, U., & Wüst, R. (2022). *Handbuch Projektmanagement: Agil – Klassisch – Hybrid* (5. Aufl.). Springer Gabler.
- Schwaber, K., & Sutherland, J. (2020). *The Scrum Guide*. https://scrumguides.org
