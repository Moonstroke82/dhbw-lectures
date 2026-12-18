---
course: Projektmanagement
session: 6
title: Projektplanung: Struktur, Aufwand, Termine
subtitle: Übungen zu Projektstrukturplan, Aufwandsschätzung, Netzplantechnik und Kostenplanung
program: DHBW · Wirtschaftsinformatik · W4WI_202
lang: de
---

Dieses Arbeitsblatt vertieft Termin 6. Die Netzplanberechnung ist klausurrelevant. Konvention: Projektstart ist Zeitpunkt 0, FEZ = FAZ + D, SAZ = SEZ − D, GP = SAZ − FAZ, FP = kleinster FAZ der Nachfolger − FEZ. Grundlage: DIN 69900 (2009), Kuster et al. (2022).

## Projektstrukturplan

Erstellen Sie einen PSP mit drei Ebenen für das Projekt „Umzug der IT eines Büros mit 50 Arbeitsplätzen an einen neuen Standort“. Markieren Sie die Arbeitspakete. Ist Ihr PSP objekt-, funktions- oder phasenorientiert?

::: answer lines=10
:::

::: solution
Beispiel (phasenorientiert auf Ebene 2): 1 IT-Umzug · 1.1 Projektmanagement (Planung, Steuerung, Abschluss) · 1.2 Vorbereitung (Bestandsaufnahme Hardware, Netzwerkplanung neuer Standort, Bestellung Netzwerkkomponenten) · 1.3 Infrastruktur neuer Standort (Verkabelung, Netzwerk und WLAN, Drucker) · 1.4 Umzug (Abbau, Transport, Aufbau Arbeitsplätze, Server/Router) · 1.5 Test und Übergabe (Funktionstest, Nutzerinformation, Support erste Woche, Dokumentation). Arbeitspakete = unterste Ebene. Prüfung mit 100-%-Regel; PM als eigener Zweig.
:::

## Drei-Punkt-Schätzung

Für das Arbeitspaket „Datenmigration“ schätzt das Team: optimistisch 4 PT, wahrscheinlich 6 PT, pessimistisch 14 PT. Berechnen Sie Erwartungswert und Standardabweichung. Warum liegt der Erwartungswert über der wahrscheinlichsten Schätzung?

::: answer lines=4
:::

::: solution
E = (4 + 4 · 6 + 14) / 6 = 42 / 6 = **7 PT**; σ = (14 − 4) / 6 ≈ **1,67 PT**. Die Verteilung ist rechtsschief: Der pessimistische Wert liegt weiter vom wahrscheinlichsten entfernt als der optimistische – es kann mehr schiefgehen als glatt laufen.
:::

## Netzplan berechnen

| Vorgang | Dauer (Tage) | Vorgänger |
|---|---|---|
| A | 3 | – |
| B | 5 | A |
| C | 2 | A |
| D | 4 | B |
| E | 6 | B, C |
| F | 3 | D, E |
| G | 2 | C |

1. Zeichnen Sie den Netzplan (Vorgangsknotennetz).
2. Berechnen Sie FAZ, FEZ, SAZ, SEZ, GP und FP aller Vorgänge.
3. Bestimmen Sie Projektdauer und kritischen Pfad.
4. Vorgang D verlängert sich um 3 Tage. Was passiert?

::: answer lines=14
:::

::: solution
| Vorgang | FAZ | FEZ | SAZ | SEZ | GP | FP |
|---|---|---|---|---|---|---|
| A | 0 | 3 | 0 | 3 | 0 | 0 |
| B | 3 | 8 | 3 | 8 | 0 | 0 |
| C | 3 | 5 | 6 | 8 | 3 | 0 |
| D | 8 | 12 | 10 | 14 | 2 | 2 |
| E | 8 | 14 | 8 | 14 | 0 | 0 |
| F | 14 | 17 | 14 | 17 | 0 | 0 |
| G | 5 | 7 | 15 | 17 | 10 | 10 |

Projektdauer **17 Tage**, kritischer Pfad **A → B → E → F**. C hat GP 3, aber FP 0 (eine Verschiebung von C verschiebt sofort G, gefährdet das Projektende aber erst ab mehr als 3 Tagen). G endet ohne Nachfolger, FP bezogen auf das Projektende = 17 − 7 = 10.
4. D hat GP 2: Bei +3 Tagen endet D bei 15, F beginnt bei 15 und endet bei 18 → Projektende **18 Tage** (+1), neuer kritischer Pfad A → B → D → F.
:::

## Kosten planen

Ein Projekt besteht aus drei Arbeitspaketen: AP1 20 PT intern, AP2 35 PT intern, AP3 15 PT extern. Interner Tagessatz 600 €, externer Tagessatz 1.100 €. Lizenzkosten 12.000 €. Planen Sie 10 % Risikoreserve auf die Summe ein. Wie hoch ist das Budget?

::: answer lines=4
:::

::: solution
Intern: 55 PT × 600 € = 33.000 €; extern: 15 PT × 1.100 € = 16.500 €; Lizenzen 12.000 € → Summe 61.500 €; Reserve 6.150 € → **Budget 67.650 €**.
:::

## Klausurübung: Planning Poker und Velocity

(a) Beschreiben Sie den Ablauf von Planning Poker und erklären Sie, warum Story Points relativ geschätzt werden. (b) Ein Team hat in den letzten drei Sprints 28, 32 und 30 Story Points erledigt. Im Backlog bis zum Release liegen noch 150 Punkte. Wie viele Sprints sind noch nötig? Welche Annahmen stecken in der Prognose?

::: answer lines=10
:::

::: solution
(a) PO stellt Story vor, Fragen klären; alle wählen verdeckt eine Karte (1, 2, 3, 5, 8, 13 …); gleichzeitig aufdecken; Extremwerte begründen; erneut schätzen bis zur Annäherung. Relativ, weil Menschen Größen besser vergleichen als absolut in Stunden schätzen; die Skala bildet wachsende Unsicherheit ab; das Team kalibriert über die Velocity.
(b) Durchschnittliche Velocity 30 → 150 / 30 = **5 Sprints**. Annahmen: gleiche Teamgröße und Verfügbarkeit, stabile Schätzmaßstäbe, keine neuen Backlog-Einträge, keine großen Störungen.
:::

## Literatur {.references}

- DIN 69900. (2009). *Projektmanagement – Netzplantechnik; Beschreibungen und Begriffe*. Beuth.
- Kuster, J., Bachmann, C., Huber, E., Hubmann, M., Lippmann, R., Schneider, E., Schneider, P., Witschi, U., & Wüst, R. (2022). *Handbuch Projektmanagement: Agil – Klassisch – Hybrid* (5. Aufl.). Springer Gabler.
