---
course: Projektmanagement
session: 8
title: Steuerung, Qualität, Kommunikation und Abschluss
subtitle: Übungen zu Earned Value, Meilensteintrendanalyse, Änderungsmanagement, Kommunikation und Projektabschluss
program: DHBW · Wirtschaftsinformatik · W4WI_202
lang: de
---

Dieses Arbeitsblatt vertieft Termin 8. Grundlage sind Project Management Institute (2021), Kuster et al. (2022) und Schulz von Thun (1981).

## Earned Value

Budget (BAC) 300.000 €. Am Stichtag: PV = 150.000 €, EV = 120.000 €, AC = 130.000 €.

1. Berechnen Sie SV, CV, SPI, CPI, EAC (= BAC ÷ CPI) und ETC (= EAC − AC).
2. Welcher Fertigstellungsgrad ist erreicht?
3. Formulieren Sie die Lage für den Statusbericht in zwei Sätzen und vergeben Sie eine Ampelfarbe.

::: answer lines=8
:::

::: solution
1. SV = −30.000 €; CV = −10.000 €; SPI = 0,80; CPI ≈ 0,923; EAC ≈ 325.000 €; ETC ≈ 195.000 €.
2. EV ÷ BAC = 40 %.
3. „Das Projekt liegt 20 % hinter dem Zeitplan und arbeitet leicht unwirtschaftlich; bei gleichbleibender Effizienz überschreitet es das Budget um rund 25.000 €. Zur Einhaltung des Go-live schlagen wir vor, …“ → **gelb** (bei fehlender Budgetreserve oder festem Termin **rot**, Entscheidung des Auftraggebers).
:::

## Meilensteintrendanalyse deuten

In einer MTA steigen die Linien aller drei Meilensteine seit vier Berichten gleichmäßig um je eine Woche pro Bericht. Was sagt das aus, und wie reagieren Sie?

::: answer lines=5
:::

::: solution
Systematische Verzögerung: Jede Prognose ist zu optimistisch, die Termine rutschen kontinuierlich – vermutlich ein grundlegendes Problem (Unterschätzung, fehlende Ressourcen, Abhängigkeit). Reaktion: Ursachen analysieren, realistisch neu planen statt Woche für Woche zu verschieben, Maßnahmen (Umfang reduzieren, Ressourcen) im Lenkungsausschuss entscheiden lassen, Statusampel ehrlich setzen.
:::

## Änderungsantrag bewerten

Kurz vor Go-live wünscht der Vertrieb in der LieferApp eine zusätzliche Funktion „Kundenbewertung des Fahrers“. Beschreiben Sie das Vorgehen nach klassischem Änderungsmanagement und nennen Sie mindestens drei Aspekte, die Sie bewerten. Wie liefe es in Scrum?

::: answer lines=8
:::

::: solution
Klassisch: Änderungsantrag schriftlich aufnehmen (Was, Warum, Wer) → Auswirkungen bewerten: Aufwand und Kosten, Termin (kritischer Pfad?), Qualität/Testaufwand, **Risiken** (Betriebsrat – Leistungskontrolle der Fahrer, Datenschutz), Nutzen → Entscheidung durch Auftraggeber/Lenkungsausschuss (umsetzen, verschieben in Folgeprojekt, ablehnen) → Pläne und Projektauftrag anpassen, kommunizieren. Scrum: als neues Item ins Product Backlog; der Product Owner priorisiert es; laufender Sprint bleibt unberührt, frühestens im nächsten Sprint.
:::

## Kommunikation: vier Seiten

Die Projektleiterin sagt im Meeting zum Entwickler: „Der Test ist ja immer noch nicht fertig.“ Analysieren Sie die Aussage mit dem Vier-Seiten-Modell. Formulieren Sie sie als Ich-Botschaft um.

::: answer lines=6
:::

::: solution
Sachinhalt: Der Test ist nicht abgeschlossen. Selbstkundgabe: Ich bin besorgt/verärgert. Beziehung: Du arbeitest nicht zuverlässig (kann so gehört werden). Appell: Mach den Test fertig. Ich-Botschaft: „Ich mache mir Sorgen um den Termin für M2, weil der Test noch offen ist. Was brauchst du, damit wir ihn bis Donnerstag abschließen können?“
:::

## Klausurübung: Projektabschluss

(a) Nennen Sie fünf Aktivitäten des Projektabschlusses. (b) Warum sind Abnahmekriterien bereits im Projektauftrag sinnvoll? (c) Was unterscheidet einen Lessons-Learned-Workshop von einer Sprint Retrospective?

::: answer lines=10
:::

::: solution
(a) Abnahme mit Protokoll, Übergabe an Linie/Betrieb (Dokumentation, Schulung, Support), Abschlussbericht mit Soll-Ist-Vergleich, Lessons Learned sichern, Team auflösen und würdigen, Verträge und Kostenstellen schließen, später Nutzen messen.
(b) Sie machen Erfolg und Fertigstellung von Anfang an messbar, vermeiden Streit bei der Abnahme und lenken die Umsetzung auf das Wesentliche.
(c) Lessons Learned: am Projektende (oder an Meilensteinen), Blick auf das ganze Projekt, Ziel: Wissen für **künftige** Projekte der Organisation. Retrospektive: nach jedem Sprint, Blick auf den letzten Sprint, Ziel: Zusammenarbeit des **eigenen** Teams sofort verbessern.
:::

## Literatur {.references}

- Kuster, J., Bachmann, C., Huber, E., Hubmann, M., Lippmann, R., Schneider, E., Schneider, P., Witschi, U., & Wüst, R. (2022). *Handbuch Projektmanagement: Agil – Klassisch – Hybrid* (5. Aufl.). Springer Gabler.
- Project Management Institute. (2021). *A guide to the project management body of knowledge (PMBOK guide)* (7th ed.). Project Management Institute.
- Schulz von Thun, F. (1981). *Miteinander reden 1: Störungen und Klärungen*. Rowohlt.
