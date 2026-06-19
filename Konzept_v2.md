# AILA-XXX – Überarbeitetes Konzept

*AI Literacy and Applications in XXX – Vorschlag für die AI-Kommission der FAU*

Andreas Maier · Juni 2026 · v2

---

## Zusammenfassung der Überarbeitung

Die folgende Version baut auf dem von der Kommission vorgelegten Draft
(„Schweizer-Käse-Modell", AILA-XXX) auf, adressiert aber drei wesentliche
Lücken, die ich im Original gesehen habe:

1. **Informatische Grundlagen sind ausgedünnt.** Client–Server,
   Internettechnologien, APIs, API-Keys, Cloud vs. Edge, Sicherheit
   und Datenschutz tauchen praktisch nicht auf. Wer KI nutzen soll,
   muss aber wissen *wo* das Modell rechnet, *welche Daten* dafür wohin
   übertragen werden, und *welche Risiken* dabei entstehen.
2. **Es gibt keinerlei Praxis mit aktuellen KI-Werkzeugen.** Vibe
   Coding, agentische Tools (Claude Code, Codex, OpenCode), MCP,
   Function Calling, RAG und Prompt-Patterns sind 2026 Standard – und
   müssen Teil eines AI-Literacy-Kurses an einer Universität sein.
3. **Das Curriculum liest sich wie eine ausgedünnte KI-Vorlesung von
   vor 20 Jahren.** A\*, Hill Climbing, knN und Constraint Satisfaction
   sind für ein AI-Literacy-Programm 2026 nicht der richtige Schwerpunkt.
   Sie können in Tiefenmodulen für interessierte Fachgruppen bleiben,
   gehören aber nicht in den Pflichtteil für alle.

Außerdem ist das Konzept jetzt explizit am **UNESCO AI Competency
Framework for Teachers (2024)** ausgerichtet und sieht einen
**Master-of-Honors-Track (30 ECTS)** als Vertiefung vor.

---

## 1 Konzept-Kern (übernommen aus dem Draft)

Der Kurs **„AI Literacy and Applications in XXX"** (AILA-XXX; XXX =
Fachdisziplin/-gruppe an der FAU) vermittelt theoretisches und
praktisches Wissen über einschlägige AI-Werkzeuge sowie die
Einschätzung ihrer Wirkung und Nebenwirkungen für die jeweilige
Fachdisziplin.

Der Kurs besteht aus **12–14 Teilmodulen** (je nach Disziplin), die
jeweils aus den gleichen vier Bausteinen aufgebaut sind:

| Baustein                      | Dauer    | Lead                          |
|-------------------------------|----------|-------------------------------|
| Theorie/Einführung (online)   | async    | AI-Spezialist                 |
| Online-Quiz (auto-graded)     | 10 min   | –                             |
| F2F-Recap                     | 40 min   | INF / KI-nahe Lehrende        |
| Anwendungen / Lab (hands-on)  | 40 min   | XXX-Fachlehrende              |

Co-Teaching von AI-Spezialist und Fachvertreter ist Pflicht. Jedes
Teilmodul wird unabhängig bewertet (Quiz + benotetes Lab/Projekt) und
führt zu einem **Micro-Certificate**, sodass Studierende AILA-XXX über
zwei Semester strecken können.

Platzierung im **4./5. Bachelor-Semester**: Fachkenntnisse sind da,
GOP-Stress vorbei, Bachelor-Arbeit noch nicht akut.

Das **AILA-Framework** stellt ca. 20 Teilmodule bereit. AILA-XXX
wählt daraus die für XXX relevanten aus. Z. B. AILA-INF braucht
keine Informatik-Grundlagen, AILA-Psych braucht vielleicht keine
fortgeschrittene Statistik.

---

## 2 Inhalte (überarbeitet)

### 2.1 Annäherungen an Künstliche Intelligenz *(leicht überarbeitet)*

- Warum sich jetzt mit KI beschäftigen – die Dringlichkeit in einem Bild
  (Capability skaliert, Integrität erodiert, Regulierung hinkt hinterher)
- Sicht auf KI und Einstellung zu KI (UNESCO „human-centred mindset")
- Was sagt die Forschung – Chancen, Herausforderungen, Bedingungen für
  erfolgreichen KI-Umgang im Berufsalltag
- Der „Great AI Divide": Frontier-Modelle vs. öffentliche Wahrnehmung
  der Gratis-Chatbots
- Das Teacher–AI–Student-Triangle: die Lehre wird dreigliedrig

### 2.2 Informatische Grundlagen *(massiv erweitert – Punkt 1 der Kritik)*

Dieser Block ist im Draft praktisch leer und wird hier deutlich
ausgebaut. **Pflichtteil für alle XXX**, da ohne dieses Verständnis
weder Risiken noch Kosten von KI seriös bewertet werden können.

**2.2.1 Wie das Internet funktioniert (und wo die KI sitzt)**

- Client–Server-Architektur, HTTP/HTTPS, REST, JSON
- Cloud, On-Prem, Edge: wo läuft das Modell, wo liegen die Daten?
- Latenz, Bandbreite, Energie- und CO$_2$-Kosten von Inferenz und Training
- Vergleich der Anbieter (OpenAI, Anthropic, Google, Meta, lokal/Ollama)

**2.2.2 APIs, API-Keys und Authentifizierung**

- Was ist eine API, wofür braucht man sie?
- API-Keys: Funktionsweise, Lebenszyklus, sichere Aufbewahrung
- Authentifizierung vs. Autorisierung, OAuth-Grundideen
- Kosten- und Quotenmodelle (Pay-per-Token, Rate Limits)

**2.2.3 Sicherheit und Datenschutz**

- DSGVO und KI: was darf in welche Cloud, was nicht?
- Prompt Injection, Jailbreaks, Data Exfiltration
- Halluzinationen und gefälschte Zitate (Lancet-Audit: 12× Anstieg
  fabrizierter Quellen seit 2023)
- Verifikationspflicht: jede KI-generierte Quelle prüfen
- Agenten-Sicherheit: Defense-in-Depth, Sandboxing, Permission-Layer
  (Claude Code als Fallbeispiel: 7 Sicherheitsschichten, 98 % des Codes
  sind Infrastruktur, nicht Modell-Logik)

**2.2.4 Was ist Künstliche Intelligenz – kurz und ehrlich**

- Begriffsklärung: KI, ML, Deep Learning, Generative KI, Agenten
- Kurzer historischer Überblick (nicht im Detail – siehe Honors-Track)
- Klassifikation:
  - Nicht-generative KI: Klassifikation, Regression, Vorhersage
  - Generative KI: Text, Bild, Code, Audio
  - **Agentische KI**: LLM + Tools + Loop – heutiger Frontier

### 2.3 Praktische KI-Nutzung *(neu – Punkt 2 der Kritik)*

Dieser Block fehlt im Draft komplett. Ohne Praxis ist AI Literacy
unvollständig. Mindestens **drei** Teilmodule sind praktisch
ausgerichtet.

**2.3.1 Python-Basics für KI-Workflows**

- Minimales Python (Skripte, Funktionen, Notebooks)
- HTTP-Requests, JSON, Umgang mit API-Antworten
- Wo nötig: numpy/pandas/matplotlib auf Awareness-Niveau

**2.3.2 LLM-APIs und Prompt Engineering**

- Erster Aufruf einer LLM-API (OpenAI / Anthropic) per Python
- System Prompts, User Prompts, Few-Shot-Beispiele, Chain-of-Thought
- Token-Kosten messen und optimieren
- Lokale Modelle (Ollama) für Datenschutz-sensible Use-Cases

**2.3.3 KI-Agenten effektiv einsetzen**

- Was ist ein Agent? (LLM + Tools + Loop, Defense in Depth)
- Hands-on mit **Claude Code**, **Codex**, **OpenCode**
- Function Calling, Tool Use, Model Context Protocol (MCP)
- Vibe Coding: KI-assistierte Softwareentwicklung an konkreten
  XXX-Use-Cases
- RAG-Grundlagen: eigene Quellen mit LLMs verbinden

**2.3.4 Verifikation und Qualitätssicherung von KI-Output**

- Quellen prüfen (gegen Lancet-Audit-Risiko)
- KI-off-Intervalle zur Skill-Erhaltung (Deskilling/Mis-skilling/
  Never-skilling)
- Wann KI *nicht* verwenden – Kompetenzschutz

### 2.4 Auswirkungen von KI *(übernommen mit Ergänzungen)*

- Überblick: Veränderungen durch KI im Berufsalltag
- Epistemische Auswirkungen (was wissen wir noch selbst?)
- Ökonomische Auswirkungen (Arbeitsmarkt, Produktivitäts-Lücke)
- Gesellschaftliche und politische Auswirkungen
- Ethik und Verantwortung beim Einsatz von KI
- Ökologische Auswirkungen (CO$_2$, Wasser, Hardware-Lebenszyklus)
- **NEU**: Detektor-Wettrüsten – warum statische Verteidigungen
  nicht mehr funktionieren (75 % Stil-Gap geschlossen, 20 Iterationen
  täuschen jeden Detektor)

### 2.5 Rechtliche Grundlagen und Regulation *(übernommen, präzisiert)*

- EU AI Act: Geltungsbereich, Risikoklassen, Pflichten
- DSGVO im KI-Kontext
- Urheberrecht an Trainingsdaten und KI-Output
- Hochschulinterne Regeln zur KI-Nutzung in Prüfungen und Forschung

### 2.6 UNESCO-Mapping *(neu)*

Jedes Teilmodul wird explizit auf das **UNESCO AI Competency Framework
for Teachers (2024)** abgebildet – 5 Dimensionen × 3 Progressionslevel
= 15 Kompetenzblöcke.

| Dimension                       | Acquire           | Deepen            | Create            |
|---------------------------------|-------------------|-------------------|-------------------|
| Human-centred mindset           | §2.1              | §2.4.3            | Honors-Thesis     |
| Ethics of AI                    | §2.5              | §2.5              | §2.4.4            |
| AI foundations and applications | §2.2, §2.3        | §2.3              | Honors-Track      |
| AI pedagogy                     | F2F-Recap         | Co-Teaching       | Lab-Design        |
| AI for professional learning    | Micro-Certificates| Peer-Learning     | Train-the-Trainer |

So weiß sowohl die Lehrende als auch die Studentin jederzeit, welcher
Kompetenzblock in welchem Teilmodul adressiert wird.

---

## 3 Master-of-Honors-Track (30 ECTS, neu)

Für besonders interessierte und leistungsstarke Studierende richten wir
parallel zur AILA-XXX-Grundausbildung eine **Vertiefungs­spezialisierung
als Master of Honors** ein – aufgesetzt auf ein bestehendes
FAU-Master-Programm:

| Komponente                                          | ECTS  | UNESCO-Bezug              |
|-----------------------------------------------------|-------|---------------------------|
| Modul 1 Deep-Dive (CS, ML, NN, LLMs)                | 6     | AI foundations – *Deepen* |
| Modul 2 Deep-Dive (Python, APIs, Agenten)           | 6     | AI foundations – *Deepen* |
| Modul 3 Deep-Dive (Selbstbestimmter Einsatz, Ethik) | 6     | Mindset / Ethics – *Deepen* |
| Modul 4 Deep-Dive (Gesellschaft, EU AI Act)         | 6     | Ethics of AI – *Create*   |
| Honors-Thesis mit AI-Fokus                          | 6     | *Create*                  |
| **Summe**                                           | **30**| *Acquire → Create*        |

Honors-Studierende werden zu „Champions" an ihren Fakultäten und
können in den AILA-XXX-Modulen als TutorInnen mitarbeiten – das
löst zumindest teilweise die im Draft offene Frage *„Wer didaktisiert
die Anwendungen?"*.

---

## 4 Antworten auf die offenen Fragen aus dem Draft

**Frage: Wie differenzieren wir die Tiefe zwischen TechFak und PhilFak?**

Drei Tiefenstufen pro Teilmodul, entlang UNESCO *Acquire / Deepen /
Create*. Die Studierenden absolvieren denselben Pflichtkern (Acquire),
PhilFak und TechFak unterscheiden sich in der Tiefe und im
Anwendungs-Lab. Der Master-of-Honors-Track liefert die *Create*-Stufe.

**Frage: Wie kommen wir an die Anwendungen für XXX?**

Drei Quellen parallel:

1. **Fachdidaktiken** – wo vorhanden, sind sie der natürliche Partner.
2. **Communities of Practice** in jeder Fachgruppe – ein gezielter
   Aufruf („Wer arbeitet schon mit KI?") bringt erfahrungsgemäß
   2–5 begeisterte Personen pro Fach hervor.
3. **Honors-Studierende** als TutorInnen – die didaktisch wertvollsten
   Anwendungen entstehen oft dort, wo fortgeschrittene Studierende
   selbst lehren.

**Frage: Wie erfahren wir von den richtigen Leuten?**

Ein zentraler **Call for AILA-XXX Champions** im WS25/26 vor dem Pilot,
plus Direktansprache der Studiendekan:innen. Sichtbar machen via FAU-
Newsletter, FAU.TV und einer kleinen Auftaktveranstaltung.

**Frage: Bekommen wir überhaupt eine Finanzierung?**

Mögliche Quellen:

- **Bayerisches Programm „KI an Hochschulen"** (HighTech Agenda Bayern)
- **BMBF „KI in der Hochschullehre"** (KI-Campus / Stiftung Innovation)
- **DAAD** – internationale Komponente (Studierenden­austausch,
  Sommerschulen)
- **EU-Mittel** im Rahmen des AI Act und der EU-AI-Strategie
- **Industriepartner** für Lab- und Honors-Thesis-Projekte (insbes.
  Siemens Healthineers, Siemens, Schaeffler, adidas im FAU-Umfeld)

Wahrscheinlich realistisch ist ein **Mix**: Anschubfinanzierung
Bayern/BMBF für das Framework, ergänzende Industriefinanzierung für
Labs und Honors.

---

## 5 Kosten, Aufwände, Pilotierung *(übernommen, präzisiert)*

**Pilot WS26/27** für 1–2 Fachgruppen XXX. In den Folgesemestern
sukzessiver Roll-out auf weitere XXX.

**Personalbedarf für das AILA-Framework:**

- 2–3 KI/INF-Lehrende (Framework-Entwicklung + Co-Teaching)
- je 1 XXX-Fachspezialist pro beteiligter Fachgruppe
- ½ E-13-Stelle pro beteiligter Fachgruppe für die Lab-Entwicklung
- FAU hat ca. 20 Fachgruppen → ~4 pro Fakultät → längerfristiger
  Personalbedarf nicht trivial

**Lehre:** ca. **6 SWS pro Fachgruppe**.

**Zusätzlicher Bedarf für die hier neu vorgeschlagenen Praxis-Teile:**

- Lab-Infrastruktur: GPU-Pool (geteilt mit RRZE-Bestand), API-Budgets
  (geschätzt 5 000–10 000 €/Jahr pro Fachgruppe für OpenAI/Anthropic
  Educational Tiers)
- 1 Lab-Engineer (E13) gemeinsam für mehrere Fachgruppen, der die
  Lab-Umgebungen pflegt und Tools wie Claude Code, Codex, OpenCode
  bereitstellt

**Master-of-Honors-Track:**

- Pro Honors-Kohorte ein/e Programm-Koordinator/in (mind. ¼ E-14)
- Thesis-Betreuung durch beteiligte Fachvertreter:innen

---

## 6 Literatur (übernommen, ergänzt)

- Miao, F., & Cukurova, M. (2024). *AI competency framework for
  teachers*. UNESCO. <https://doi.org/10.54675/ZJTE2084>
- Long, D., & Magerko, B. (2020). *What is AI Literacy? Competencies
  and Design Considerations.* CHI 2020. <https://doi.org/10.1145/3313831.3376727>
- Bellogín, A. et al. (2024). *The EU AI Act and the Wager on Trustworthy
  AI.* Comm. ACM 67(12). <https://doi.org/10.1145/3665322>
- de Witt, C., Rampelt, F., & Pinkwart, N. (Eds.) (2020). *Whitepaper
  Künstliche Intelligenz in der Hochschulbildung.* KI-Campus.
  <https://doi.org/10.5281/zenodo.4063722>
- Berges, M. et al. (2025). *KI-Bildung! Sechs Thesen zum Verhältnis
  von Künstlicher Intelligenz, Bildung und Gesellschaft.*
  MedienPädagogik. <https://doi.org/10.21240/mpaed/00/2025.07.07.X>
- Maier, A. (2025). *The great AI divide: when free chatbots…* Substack.
  <https://akmaier.substack.com/p/the-great-ai-divide-when-free-chatbots>
- Maier, A. (2025). *Peering inside the engine: diving…* Substack.
  <https://akmaier.substack.com/p/peering-inside-the-engine-diving>
- Maier, A. (2025). *When the AI writes the detectors.* Substack.
  <https://akmaier.substack.com/p/when-the-ai-writes-the-detectors>
- Maier, A. (2025). *Don't let the robots steal our craft.* Substack.
  <https://akmaier.substack.com/p/dont-let-the-robots-steal-our-craft>
- Maier, A. (2026). *Catching the liars: a massive audit.* Substack.
  <https://akmaier.substack.com/p/catching-the-liars-a-massive-audit>

---

## Anhang A: Bezug zur ursprünglichen E-Mail an Michael

Die Überarbeitung adressiert die in meiner E-Mail vom Frühjahr 2026
genannten Punkte:

> *„Gibt es einen Grund, warum in dem Konzept Grundlagen der Informatik
> wie Client ↔ Server und Internettechnologien fehlen? Ich denke, hier
> sollte man schon wissen, wo die KI gerechnet wird und welche Risiken
> das birgt. API, API-Keys, Sicherheit, usw. sollte auch erwähnt werden.
> Zudem ist in dem Kurs keinerlei Praxis vorgesehen. Wie nutzt man KI
> Agenten effektiv? Ich denke, das sollte jeder an der FAU wissen.
> Der aktuelle Vorschlag liest sich wie eine ausgedünnte KI-Vorlesung
> von vor 20 Jahren. Ich halte das Konzept leider für unzureichend für
> den Bedarf bzw. zu den Technologien, die tatsächlich zum Einsatz
> kommen."*

- **Informatik-Grundlagen** (Client/Server, Internet, Cloud) → §2.2.1
- **APIs, API-Keys, Sicherheit** → §2.2.2 + §2.2.3
- **Praxis mit KI-Agenten** → §2.3 (kompletter neuer Block)
- **Aktualität (statt 20-Jahre-Vorlesung)** → A\*/Hill-Climbing/CSP
  in den Pflichtteil-Modulen gestrichen, in den Honors-Track verschoben.
  Der Pflichtkern fokussiert auf das, was *2026* tatsächlich im Einsatz
  ist: LLMs, Agenten, MCP, Function Calling, RAG, Vibe Coding.

## Anhang B: Bezug zur AI-Literacy-Folienreihe (FAU)

Diese Konzeptversion ist konsistent mit der parallel entstandenen
Folienreihe **„AI Literacy at FAU – From the UNESCO framework to FAU
practice"** (35 Folien, FAU-Beamer-Template, im selben Repository).
Die vier Module dort entsprechen den vier AILA-Module-Familien hier:

| Folien-Modul                       | AILA-Block                                 |
|------------------------------------|--------------------------------------------|
| Module 1: Understanding AI         | §2.2 Informatische Grundlagen + §2.2.4     |
| Module 2: AI at FAU                | §2.3 Praktische KI-Nutzung                 |
| Module 3: Self-determined AI use   | §2.3.4 + §2.4 (Auswirkungen)               |
| Module 4: AI and Society           | §2.4 + §2.5 (Recht & Regulation)           |
| Master of Honors (30 ECTS)         | §3 Master-of-Honors-Track                  |
