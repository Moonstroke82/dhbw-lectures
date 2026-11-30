# Advanced Programming (Java part) — Session Plan (draft 2026-11-30)

Java part of module W4WI_104. **9 sessions × 3 h = 27 h** for now (the official share is 30 × 45 min = 22.5 h); the pace is reviewed after sessions 1 and 2, and the plan is shortened if needed. First run: 2027.

Assessment: joint group exam with the algorithms and data structures part — 60 min in groups of three, oral part (modelling or interview) and written part live at the computer. Every session therefore trains both: explaining a model or a piece of code, and writing code at the computer.

Running case: the IT of a **fictional railway operator** — trains and wagons, stations, routes and sections, timetables and journeys, delays and dispatching.

Credit: the structure, the railway case and many demos and exercises are based on the course material of **Thorsten Eckstein** (previous lecturer), used and adapted with his permission.

Legend for learning-outcome links: **SC** subject competence · **MC** methodological competence · **PSC** personal/social · **OC** overarching (see [MODULE.md](MODULE.md)).

## Part A — Object-oriented foundations

| # | Session | Contents | Case / activity | LO |
|---|---|---|---|---|
| 1 | **Setup, tools and Java basics** | Course, exam and railway case; IntelliJ, Maven project structure, Git; Java basics; primitive data types and casting | Clone the course project, run the first test; casting exercises | SC, MC |
| 2 | **Classes, objects and inheritance** | Test-driven development with JUnit; classes and instances, packages; inheritance; the class as a complex data type, casting objects; generating a class with AI and checking it | Model train types as a class hierarchy, test first | SC, MC |
| 3 | **Visibility, interfaces and abstract classes** | Access modifiers and scopes; interfaces; abstract classes; combining both in a hierarchy | Wagon model: interface, abstract class, concrete wagons | SC, MC |

## Part B — Working with the class library

| # | Session | Contents | Case / activity | LO |
|---|---|---|---|---|
| 4 | **Collections, control structures and operators** | Collections API (List, Set, Map, Queue); control structures incl. switch expressions; logical operators | A train as a list of wagons; passenger lookup with a map | SC, MC |
| 5 | **Overloading and overriding, associations, enums** | Overload vs. override; associations (1:n, n:m), aggregation and composition; enums with fields and methods | Platform displays; trains, wagons and seat reservations; train categories as an enum | SC, MC |
| 6 | **Generics and functional programming** | Generic classes, interfaces and methods; lambdas and functional interfaces; streams | Generic timetable entries; filtering and sorting journeys with streams | SC, MC |

## Part C — Robust code and exam preparation

| # | Session | Contents | Case / activity | LO |
|---|---|---|---|---|
| 7 | **Exceptions and static elements** | Checked and unchecked exceptions, own exception types, exception handling; static fields and methods, factories; modelling a scenario as a class model | Delay and capacity exceptions; class model for a new scenario | SC, MC, PSC |
| 8 | **Reference semantics, the Object contract and records** | Reference vs. value semantics; `equals`, `hashCode`, `toString`; records as immutable data carriers | Stations and passengers as value objects | SC, MC |
| 9 | **Polymorphism and exam preparation** | Polymorphism and dynamic binding; repetition; exam format, practice in exam style (oral and at the computer) | Mock exam in groups of three | SC, PSC, OC |

## Teaching principles (draft)

- **Theory, demo, exercise, discussion.** Each topic follows the same rhythm: short input, live demo in the course project, exercise at the computer, discussion of solutions.
- **Each 3 h block is planned as roughly:** ~60 min input and demos · ~90 min exercises and solution discussion · ~30 min buffer.
- **Core vs. optional slides.** Optional slides and exercises move to self-study if a session runs long, not to the next session.
- **Exercises as tests.** Exercises are given as JUnit tests in the course project; students make them pass.
- **AI tools:** used in class to explain code and, in sessions 2 and 3, to generate a class that students then check. Not allowed in the exam.

## Notes

- **Split with the algorithms part (open):** GUI, threads and synchronisation, and I/O streams are in the module description but not yet in this plan; collections and iterators overlap with the data structures part. To be agreed with the second lecturer.
- **Overlap with W4WI_103:** sessions 1 and 4 repeat basics (data types, loops, operators). If students know them well, these parts become short repetition and the time goes to the open topics above.
- **Course project:** students need a Maven project to clone (demos, exercises as tests, no solutions). To be set up as a separate public repository before the first run; solutions stay private.
- **Versions:** Java 25 (LTS), IntelliJ IDEA, Maven, JUnit 5 — to be checked before the first run.
