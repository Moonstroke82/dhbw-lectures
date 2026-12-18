---
course: Projektmanagement
session: 7
title: Machbarkeit, Wirtschaftlichkeit und Risiken
subtitle: Übungen zu Wirtschaftlichkeitsrechnung, Nutzwertanalyse und Risikomanagement
program: DHBW · Wirtschaftsinformatik · W4WI_202
lang: de
---

Dieses Arbeitsblatt vertieft Termin 7. Sie brauchen einen Taschenrechner. Grundlage sind Wöhe et al. (2023), Bea et al. (2020) und ISO 31000 (2018).

## Wirtschaftlichkeit eines Dokumentenmanagementsystems

Investition 150.000 €, Nutzungsdauer 5 Jahre, kein Restwert, jährlicher Rückfluss (Einsparungen abzüglich Betriebskosten) 40.000 €, Kalkulationszins 6 %. Abzinsungsfaktoren bei 6 %: Jahr 1: 0,943 · Jahr 2: 0,890 · Jahr 3: 0,840 · Jahr 4: 0,792 · Jahr 5: 0,747.

1. Berechnen Sie die Amortisationszeit.
2. Berechnen Sie die Rentabilität (Gewinn nach linearer Abschreibung ÷ durchschnittlich gebundenes Kapital).
3. Berechnen Sie den Kapitalwert. Ist die Investition vorteilhaft?

::: answer lines=8
:::

::: solution
1. 150.000 ÷ 40.000 = **3,75 Jahre**.
2. Abschreibung 30.000 €/Jahr → Gewinn 10.000 €; durchschnittliches Kapital 75.000 € → **13,3 %**.
3. Summe der Faktoren 4,212 → Barwert 40.000 × 4,212 = 168.480 € → Kapitalwert = 168.480 − 150.000 = **18.480 €** > 0 → vorteilhaft.
:::

## Nutzwertanalyse

Ein Team wählt ein Projektmanagement-Werkzeug. Kriterien und Gewichte: Kosten 30 %, Funktionsumfang 30 %, Bedienbarkeit 25 %, Integration 15 %. Bewertungen (1–5): Tool A: 2, 5, 3, 5 · Tool B: 4, 3, 5, 2 · Tool C: 5, 2, 4, 3. Berechnen Sie die Nutzwerte und geben Sie eine Empfehlung. Nennen Sie eine Schwäche der Methode.

::: answer lines=6
:::

::: solution
A: 0,6 + 1,5 + 0,75 + 0,75 = **3,60** · B: 1,2 + 0,9 + 1,25 + 0,3 = **3,65** · C: 1,5 + 0,6 + 1,0 + 0,45 = **3,55**. Empfehlung knapp **Tool B** – bei so geringen Unterschieden Sensitivität prüfen (andere Gewichte) und K.-o.-Kriterien ergänzen. Schwächen: Gewichte und Punkte sind subjektiv, Scheingenauigkeit, Kriterien können sich überschneiden.
:::

## Risiken formulieren und bewerten

Für das Projekt „Einführung einer HR-Software“ sind folgende Stichworte gesammelt: *Datenmigration · Key User Urlaub · Anbieter insolvent · Betriebsrat · Schnittstelle Lohnabrechnung*.

1. Formulieren Sie zu drei Stichworten ein Risiko nach dem Muster Ursache – Ereignis – Auswirkung.
2. Bewerten Sie Ihre drei Risiken (Wahrscheinlichkeit und Schaden je 1–5) und ordnen Sie sie nach Risikowert.
3. Nennen Sie je eine Maßnahme und die Strategie (vermeiden, vermindern, übertragen, akzeptieren).

::: answer lines=10
:::

::: solution
Beispiele:
- *Weil die Altdaten uneinheitlich gepflegt sind, könnte die Datenmigration fehlerhafte Personalstammsätze erzeugen, was falsche Gehaltszahlungen verursacht.* W 4 × S 5 = 20 → Testmigrationen und Datenbereinigung vorab (vermindern).
- *Weil der Betriebsrat noch nicht eingebunden ist, könnte die Einführung nicht mitbestimmt werden, was den Go-live verschiebt.* W 3 × S 5 = 15 → frühe Information, Betriebsvereinbarung (vermindern/vermeiden).
- *Weil der Anbieter ein Startup ist, könnte er insolvent werden, was einen Wechsel der Software erzwingt.* W 1 × S 5 = 5 → Software-Hinterlegung (Escrow) vertraglich vereinbaren (übertragen) bzw. akzeptieren und beobachten.
:::

## Problem oder Risiko?

Ordnen Sie zu und begründen Sie: (a) Der Server ist ausgefallen. (b) Der Server könnte bei Lastspitzen ausfallen. (c) Ein Förderprogramm könnte das Budget erhöhen. (d) Die Lizenzkosten sind gestiegen.

::: answer lines=4
:::

::: solution
(a) Problem (eingetreten) · (b) Risiko (Bedrohung, möglich) · (c) Risiko (Chance, positives Risiko) · (d) Problem (eingetreten; ggf. Folgerisiko für das Budget).
:::

## Klausurübung: Risikomanagement

(a) Beschreiben Sie den Risikomanagement-Prozess in vier Schritten. (b) Ein Risiko hat eine Eintrittswahrscheinlichkeit von 20 % und einen Schaden von 50.000 €. Eine Maßnahme für 6.000 € senkt die Wahrscheinlichkeit auf 5 %. Lohnt sich die Maßnahme? (c) Erklären Sie den Unterschied zwischen statischen und dynamischen Verfahren der Wirtschaftlichkeitsrechnung.

::: answer lines=10
:::

::: solution
(a) Identifizieren → bewerten (Wahrscheinlichkeit × Schaden) → Maßnahmen planen (vermeiden, vermindern, übertragen, akzeptieren) → überwachen und Register aktualisieren (laufend).
(b) Erwarteter Schaden vorher 10.000 €, nachher 2.500 € → Reduktion 7.500 € > Kosten 6.000 € → **lohnt sich** (Nettovorteil 1.500 €; nicht monetäre Folgen sprechen ggf. zusätzlich dafür).
(c) Statische Verfahren (Kosten-, Gewinnvergleich, Rentabilität, Amortisation) rechnen mit Durchschnittswerten einer Periode und ignorieren den Zeitpunkt der Zahlungen. Dynamische Verfahren (z. B. Kapitalwert) zinsen Zahlungen auf einen Zeitpunkt ab und berücksichtigen so den Zeitwert des Geldes.
:::

## Literatur {.references}

- Bea, F. X., Scheurer, S., & Hesselmann, S. (2020). *Projektmanagement* (3. Aufl.). UVK Verlag.
- ISO 31000. (2018). *Risk management – Guidelines*. ISO.
- Wöhe, G., Döring, U., & Brösel, G. (2023). *Einführung in die Allgemeine Betriebswirtschaftslehre* (28. Aufl.). Vahlen.
