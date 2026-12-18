---
course: Projektmanagement
session: 7
title: Machbarkeit, Wirtschaftlichkeit und Risiken
subtitle: Machbarkeitsstudie und Proof of Concept · Wirtschaftlichkeitsrechnung · Nutzwertanalyse · Risikomanagement
program: DHBW · Wirtschaftsinformatik · W4WI_202
lang: de
---

# Machbarkeit, Wirtschaftlichkeit und Risiken {.title}

::: notes
Zeitplan heute (225 min): Rückblick Netzplan 10 min · Machbarkeit, PoC 20 min · Wirtschaftlichkeitsrechnung 40 min · Pause 15 min · Übung Wirtschaftlichkeit 20 min · Nutzwertanalyse + Übung 25 min · Pause 15 min · Risikomanagement 30 min · Gruppenübung Risikoregister und Wirtschaftlichkeit 40 min · Takeaways 5 min · Puffer 5 min.
Taschenrechner mitbringen lassen (klausurrelevante Rechnungen).
:::

---

# Rückblick: Was passiert, wenn …? {.exercise}

Im Netzplan der LieferApp (Projektdauer 29 Tage):

1. … die Backend-API (C) 4 Tage länger dauert?
2. … das UX-Design (B) 2 Tage länger dauert?
3. … die Schulungsvorbereitung (F) 10 Tage länger dauert?

::: notes
1: C hat GP 6 → kein Einfluss auf das Projektende. 2: B ist kritisch → Projektende 31 Tage. 3: F hat GP 12 → kein Einfluss; FP 12, also auch kein Nachfolger betroffen.
:::

---

# Machbarkeit {.section}

Kann das Projekt gelingen?

---

# Machbarkeitsstudie

Eine **Machbarkeitsstudie** prüft vor der Entscheidung, ob ein Vorhaben unter den gegebenen Bedingungen umsetzbar und sinnvoll ist.

| Dimension | Leitfrage | LieferApp |
|---|---|---|
| Technisch | Ist die Lösung mit verfügbarer Technik realisierbar? | Hat das TMS eine Schnittstelle? |
| Wirtschaftlich | Übersteigt der Nutzen die Kosten? | Amortisation in weniger als 3 Jahren? |
| Rechtlich | Sind Gesetze, Verträge, Mitbestimmung beachtet? | DSGVO, Betriebsvereinbarung |
| Organisatorisch | Passen Prozesse, Personal, Kultur? | Akzeptanz bei Fahrern |
| Zeitlich | Ist der Termin realistisch? | Go-live vor dem Weihnachtsgeschäft |

::: source
In Anlehnung an Kuster et al. (2022).
:::

::: notes
Aufbau einer Machbarkeitsstudie: Ausgangslage und Ziel, Anforderungen, Lösungsalternativen (inkl. „nichts tun“), Bewertung nach den Dimensionen, Risiken, Empfehlung. Die Empfehlung kann auch lauten: nicht durchführen.
:::

---

# Proof of Concept (PoC) und Prototyp

::: columns
**Proof of Concept**

- prüft **eine kritische Annahme** mit minimalem Aufwand
- Ergebnis: ja/nein, technisch machbar?
- wird danach meist verworfen
- *LieferApp: Lässt sich ein Abliefernachweis per API ins TMS schreiben?*
|||
**Prototyp und MVP**

- **Prototyp:** zeigt Aussehen und Bedienung, um Feedback zu holen
- **MVP** (Minimum Viable Product): kleinste nutzbare Version für echte Nutzer
- *LieferApp: Klick-Prototyp für die Fahrer, MVP mit Unterschrift für 5 Pilotfahrer*
:::

::: callout
Ein PoC reduziert Risiko **früh und günstig** – bevor das große Budget freigegeben wird.
:::

---

# Wirtschaftlichkeit {.section}

Lohnt sich das Projekt?

---

# Kosten und Nutzen erfassen

::: columns
**Kosten**

- **einmalig:** Entwicklung, Lizenzen, Hardware, Schulung, Projektmanagement
- **laufend:** Betrieb, Wartung, Support, Lizenzen pro Jahr
|||
**Nutzen**

- **monetär direkt:** eingesparte Arbeitszeit, Papier, Porto
- **monetär indirekt:** schnellere Rechnung (Zinseffekt), weniger Reklamationen
- **nicht monetär:** Kundenzufriedenheit, Image, Mitarbeiterzufriedenheit
:::

::: callout
LieferApp: Investition **120.000 €** (ohne interne Personalkosten). Jährliche Ersparnis netto **50.000 €** (Erfassung, Papier, verlorene Belege, abzgl. Betriebskosten).
:::

::: source
In Anlehnung an Bea et al. (2020).
:::

::: notes
Nicht monetäre Nutzen werden mit der Nutzwertanalyse bewertet. Die Zahlen hier sind vereinfacht und dienen der Berechnung; in der Praxis werden Annahmen offen dokumentiert und mit Szenarien (best/worst case) geprüft.
:::

---

# Statische Verfahren

| Verfahren | Frage | Formel |
|---|---|---|
| Kostenvergleich | Welche Alternative ist am günstigsten? | Kosten pro Periode (fix + variabel + Abschreibung + kalk. Zinsen) |
| Gewinnvergleich | Welche Alternative bringt den höchsten Gewinn? | Erlöse − Kosten pro Periode |
| Rentabilität | Wie verzinst sich das eingesetzte Kapital? | Gewinn ÷ durchschnittl. Kapitaleinsatz × 100 % |
| Amortisation | Wann ist die Investition zurückgeflossen? | Investition ÷ jährlicher Rückfluss |

::: callout
Statische Verfahren sind **einfach**, rechnen mit Durchschnittswerten und ignorieren, **wann** Zahlungen anfallen.
:::

::: source
In Anlehnung an Wöhe et al. (2023).
:::

::: notes
Durchschnittlich gebundenes Kapital bei linearer Abschreibung ohne Restwert: Investition ÷ 2. Beispiel Rentabilität LieferApp: Gewinn pro Jahr = 50.000 − Abschreibung 30.000 (120.000 über 4 Jahre) = 20.000 €; Kapital 60.000 € → 33 %.
:::

---

# Amortisationsrechnung

::: columns
![Kumulierter Rückfluss der LieferApp über vier Jahre](img/pm-amortisation.png){width=100%}
|||
- Amortisationszeit = **Investition ÷ jährlicher Rückfluss**
- LieferApp: 120.000 € ÷ 50.000 €/Jahr = **2,4 Jahre**
- Entscheidungsregel: Projekt durchführen, wenn die Amortisationszeit unter der **Vorgabe** liegt (z. B. 3 Jahre)
:::

::: source
Eigene Darstellung in Anlehnung an Wöhe et al. (2023).
:::

::: notes
Die Amortisationsrechnung ist ein Risikomaß (wie schnell ist das Geld zurück?), kein Rentabilitätsmaß: Was nach der Amortisation passiert, bleibt unberücksichtigt.
:::

---

# Kapitalwertmethode (dynamisch)

::: callout
**Kapitalwert C₀ = −I₀ + Σ Rₜ ÷ (1 + i)ᵗ**   ·   Projekt ist vorteilhaft, wenn **C₀ > 0**
:::

| Jahr | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Zahlung (€) | −120.000 | 50.000 | 50.000 | 50.000 | 50.000 |
| Abzinsungsfaktor bei 8 % | 1,000 | 0,926 | 0,857 | 0,794 | 0,735 |
| Barwert (€) | −120.000 | 46.300 | 42.850 | 39.700 | 36.750 |

- Kapitalwert = **45.600 €** > 0 → die LieferApp ist bei 8 % Kalkulationszins vorteilhaft

::: source
In Anlehnung an Wöhe et al. (2023).
:::

::: notes
Die Kapitalwertmethode berücksichtigt den Zeitwert des Geldes: Ein Euro heute ist mehr wert als ein Euro in vier Jahren. Exakter Wert mit ungerundeten Faktoren: ca. 45.606 €. In der Klausur werden Abzinsungsfaktoren gegeben.
:::

---

# Übung: Lohnt sich das Ticketsystem? {.exercise}

Ein Unternehmen prüft die Einführung eines Ticketsystems:

- Investition: **80.000 €**, Nutzungsdauer 4 Jahre, kein Restwert
- jährliche Einsparung: **35.000 €**, jährliche Betriebskosten: **10.000 €**

1. Berechnen Sie die **Amortisationszeit**.
2. Berechnen Sie die **Rentabilität** (Gewinn nach Abschreibung ÷ durchschnittlich gebundenes Kapital).
3. Berechnen Sie den **Kapitalwert** bei 8 % (Faktoren wie auf der vorigen Folie).

::: notes
Rückfluss 25.000 €/Jahr. 1: 80.000 ÷ 25.000 = 3,2 Jahre. 2: Abschreibung 20.000 → Gewinn 5.000; Kapital 40.000 → 12,5 %. 3: 25.000 × (0,926 + 0,857 + 0,794 + 0,735) = 25.000 × 3,312 = 82.800 → C₀ = 2.800 € > 0, knapp vorteilhaft. Diskussion: Bei so knappem Ergebnis entscheiden Risiken und nicht monetäre Nutzen.
:::

---

# Nutzwertanalyse

Bewertet Alternativen anhand **gewichteter Kriterien** – auch nicht monetärer.

| Kriterium | Gewicht | App-Eigenbau | Standard-Software | Papier bleibt |
|---|---|---|---|---|
| Kosten | 30 % | 3 → 0,9 | 4 → 1,2 | 5 → 1,5 |
| Passgenauigkeit | 25 % | 5 → 1,25 | 3 → 0,75 | 1 → 0,25 |
| Einführungszeit | 20 % | 2 → 0,4 | 4 → 0,8 | 5 → 1,0 |
| Akzeptanz Fahrer | 25 % | 4 → 1,0 | 3 → 0,75 | 3 → 0,75 |
| **Nutzwert** | 100 % | **3,55** | **3,50** | **3,50** |

::: source
In Anlehnung an Bea et al. (2020).
:::

::: notes
Punkte 1–5 (5 = sehr gut), Teilnutzen = Gewicht × Punkte. Das knappe Ergebnis zeigt die Grenze der Methode: Gewichte und Punkte sind subjektiv. Sensitivitätsanalyse: Bei Gewichten 40 / 20 / 20 / 20 % liegt Papier mit 3,8 vorn (Standard 3,6, Eigenbau 3,4) – Diskussion, ob das sinnvoll ist (Wirkungsziele fehlen als Kriterium!).
:::

---

# Risikomanagement {.section}

Unsicherheit erkennen, bewerten und steuern

---

# Risiko und Problem

::: columns
**Risiko**

- ein **mögliches** Ereignis mit Auswirkung auf die Projektziele
- hat eine **Eintrittswahrscheinlichkeit**
- kann **negativ** (Bedrohung) oder **positiv** (Chance) sein
|||
**Problem**

- ein **eingetretenes** Ereignis
- muss **jetzt** gelöst werden (Issue)
- Ein nicht gesteuertes Risiko wird zum Problem
:::

::: callout
Risikomanagement ist ein **kontinuierlicher Prozess**: identifizieren → bewerten → Maßnahmen planen → überwachen.
:::

::: source
In Anlehnung an ISO 31000 (2018) und Project Management Institute (2021).
:::

---

# Risiken identifizieren und formulieren

- **Quellen:** Brainstorming, Checklisten, Lessons Learned, Experteninterviews, Stakeholderanalyse, Annahmen im Projektauftrag
- **Kategorien:** technisch, organisatorisch, personell, wirtschaftlich, rechtlich, extern

::: callout
**Formulierung:** *Weil* [Ursache], *könnte* [Ereignis] eintreten, *was zu* [Auswirkung] führt.
:::

- *Weil der TMS-Anbieter die Schnittstelle erst im März liefert, könnte die Integration nicht rechtzeitig fertig werden, was den Go-live um 4 Wochen verschiebt.*

::: source
In Anlehnung an Kuster et al. (2022).
:::

---

# Risiken bewerten

::: columns
![Risikomatrix mit den Risiken R1 bis R6 der LieferApp](img/pm-risikomatrix.png){width=92%}
|||
- **Risikowert = Eintrittswahrscheinlichkeit × Schadensausmaß**
- Skala z. B. 1–5; quantitativ auch in € (Erwartungswert)
- **rot:** sofort handeln · **gelb:** Maßnahmen planen · **grün:** beobachten
:::

::: source
Eigene Darstellung in Anlehnung an ISO 31000 (2018).
:::

::: notes
R1 Fahrer akzeptieren App nicht (3 × 4 = 12), R2 Schnittstelle verzögert (4 × 4 = 16), R3 Betriebsrat stimmt nicht zu (3 × 5 = 15), R4 Schlüsselentwickler fällt aus (2 × 4 = 8), R5 Lieferverzug Halterungen (2 × 2 = 4), R6 Funklöcher (4 × 3 = 12). Quantitativ: Wahrscheinlichkeit 30 % × Schaden 40.000 € = 12.000 € Risikokosten – Grundlage für die Reserve.
:::

---

# Maßnahmen: vier Strategien

| Strategie | Idee | Beispiel LieferApp |
|---|---|---|
| Vermeiden | Ursache beseitigen, Plan ändern | Offline-Fähigkeit einbauen (R6) |
| Vermindern | Wahrscheinlichkeit oder Schaden senken | Fahrer früh einbinden, Pilotgruppe (R1) |
| Übertragen | Risiko auf Dritte verlagern | Vertragsstrafe mit TMS-Anbieter, Versicherung (R2) |
| Akzeptieren | bewusst tragen, Reserve einplanen | Lieferverzug Halterungen (R5) |

::: callout
Vorbeugende Maßnahmen wirken **vor** dem Eintritt; **Notfallpläne** legen fest, was bei Eintritt passiert.
:::

::: source
In Anlehnung an Project Management Institute (2021).
:::

---

# Das Risikoregister

| Nr. | Risiko | W | S | Wert | Maßnahme | Verantw. | Status |
|---|---|---|---|---|---|---|---|
| R2 | Schnittstelle des TMS-Anbieters kommt zu spät | 4 | 4 | 16 | PoC im Januar, Vertragsstrafe, Puffer | PL | offen |
| R3 | Betriebsrat stimmt nicht zu | 3 | 5 | 15 | früh einbinden, Betriebsvereinbarung | PL | in Arbeit |
| R1 | Fahrer akzeptieren App nicht | 3 | 4 | 12 | Fahrer im Team, Pilot, Schulung | Dispo | in Arbeit |
| R6 | Funklöcher auf Touren | 4 | 3 | 12 | Offline-Modus | Entw. | erledigt |

::: callout
Das Register wird **regelmäßig** aktualisiert (z. B. im Statusmeeting) – neue Risiken, neue Bewertung, erledigte Maßnahmen.
:::

::: notes
Positive Risiken (Chancen) gehören auch ins Register, z. B. „Der TMS-Anbieter bietet eine fertige App-Schnittstelle an“ → Strategien: ausnutzen, verbessern, teilen, akzeptieren.
:::

---

# Übung: Wirtschaftlichkeit und Risiken Ihres Projekts {.exercise}

1. Schätzen Sie **einmalige und laufende Kosten** sowie den **Nutzen** Ihres Projekts
2. Berechnen Sie die **Amortisationszeit** (und optional den Kapitalwert)
3. Identifizieren Sie mindestens **acht Risiken** (Ursache – Ereignis – Auswirkung)
4. Bewerten Sie sie in der **Risikomatrix** und legen Sie das **Risikoregister** mit Maßnahmen an

::: notes
40 min. Hinweis: Annahmen offenlegen, plausible Größenordnungen reichen. Bei Projekten ohne klaren monetären Nutzen: Nutzwertanalyse mit Alternativen.
:::

---

# Das Wichtigste in Kürze

- Die **Machbarkeitsstudie** prüft technische, wirtschaftliche, rechtliche, organisatorische und zeitliche Machbarkeit; ein **PoC** testet eine kritische Annahme
- **Statische Verfahren:** Kosten-, Gewinnvergleich, Rentabilität, Amortisation · **dynamisch:** Kapitalwert
- Die **Nutzwertanalyse** bewertet Alternativen mit gewichteten, auch nicht monetären Kriterien
- **Risiko = Wahrscheinlichkeit × Schaden**; Strategien: vermeiden, vermindern, übertragen, akzeptieren
- Das **Risikoregister** wird laufend gepflegt

::: notes
Ausblick Termin 8: Steuerung, Qualität, Kommunikation und Abschluss.
:::

---

# Literatur {.references}

- Bea, F. X., Scheurer, S., & Hesselmann, S. (2020). *Projektmanagement* (3. Aufl.). UVK Verlag.
- ISO 31000. (2018). *Risk management – Guidelines*. ISO.
- Kuster, J., Bachmann, C., Huber, E., Hubmann, M., Lippmann, R., Schneider, E., Schneider, P., Witschi, U., & Wüst, R. (2022). *Handbuch Projektmanagement: Agil – Klassisch – Hybrid* (5. Aufl.). Springer Gabler.
- Project Management Institute. (2021). *A guide to the project management body of knowledge (PMBOK guide)* (7th ed.). Project Management Institute.
- Wöhe, G., Döring, U., & Brösel, G. (2023). *Einführung in die Allgemeine Betriebswirtschaftslehre* (28. Aufl.). Vahlen.
