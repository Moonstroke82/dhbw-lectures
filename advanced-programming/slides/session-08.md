---
course: Advanced Programming in Java
session: 8
title: Reference Semantics, the Object Contract and Records
subtitle: References and identity · equals, hashCode, toString · value objects and entities · records
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

# Reference Semantics, the Object Contract and Records {.title}

::: notes
Time plan for today (3 h): recap 10 min · reference semantics 25 min · equals/hashCode/toString 35 min · break 10 min · object contract exercises 30 min · records + exercises 45 min · wrap-up 5 min · ~10 min buffer.
Git › Update Project first (modules object-contract and records). This session closes the loop to session 2 (Object as the root class) and session 4 (HashSet/HashMap).
:::

---

# Today's Agenda

1. Recap: exceptions and static members
2. Reference semantics: variables hold references
3. Identity vs. equality: `==` and `equals`
4. The Object contract: `equals`, `hashCode`, `toString`
5. Value objects and entities
6. Records: immutable data carriers

::: notes
Time and format guide (not shown to students):
0:00 Recap (pairs) · 0:10 Reference semantics (demos 1–2) · 0:35 Object contract (demos 3–4) · 1:10 Break · 1:20 Exercises 1–2 · 1:50 Records (demos 5–7 + exercises 3–4) · 2:45 Wrap-up · ~10 min buffer.
:::

---

# Recap: Checked or Unchecked?

::: columns
**Decide and justify**

1. A ticket is bought for a journey that has already left
2. `null` is passed as the station name
3. The connection to the reservation server breaks
|||
**What is printed?**

```java
try {
    System.out.print("A");
    Integer.parseInt("x");
    System.out.print("B");
} catch (NumberFormatException e) {
    System.out.print("C");
} finally {
    System.out.print("D");
}
```
:::

::: notes
1: checked own exception (expected business case, caller offers another journey) — or unchecked if the UI should never allow it; let students argue. 2: unchecked (programming error). 3: checked (IOException, caller can retry). Output: ACD.
:::

---

# Reference Semantics {.section}

---

# Variables Hold References

::: columns
**Primitive types: the value**

```java
int a = 5;
int b = a;     // copies the value
b = 7;         // a is still 5
```
|||
**Objects: a reference**

```java
Passenger a = new Passenger("Aylin");
Passenger b = a;          // copies the reference
b.setName("Aylin K.");    // a sees the change
```
:::

- A variable of a class type stores a **reference** (an address) to an object, not the object itself
- Assigning copies the reference: two names for **one** object
- Java passes arguments **by value** — for objects that value is the reference: a method can change the object, but not the caller's variable

::: source
Gosling et al. (2025, Section 4.3.1); adapted from Eckstein (2026); course project, module `object-contract` (demos 1–2).
:::

::: notes
Demo 2: rename(p) changes the object (visible outside), replace(p) assigns a new object to the local parameter (not visible outside). Draw the boxes and arrows on the board. This explains why returning an internal list (session 4) lets callers change your object.
:::

---

# Identity vs. Equality

| | Question | Default in `Object` |
|---|---|---|
| `a == b` | Is it the **same object**? (identity) | compares references |
| `a.equals(b)` | Do they **mean the same**? (equality) | same as `==` — until you override it |

```java
TrainNumber t1 = new TrainNumber("RE", 4);
TrainNumber t2 = new TrainNumber("RE", 4);
t1 == t2;           // false: two objects
t1.equals(t2);      // true: equals is overridden

new String("RE 4") == "RE 4";       // false — never compare Strings with ==
```

::: source
Gosling et al. (2025, Section 15.21.3); Oracle (n.d.); course project, module `object-contract` (demo 3).
:::

::: notes
For primitives, == compares values. For enums, == is fine (one object per constant, session 5). Strings: literals may be shared (string pool), so == sometimes "works" by accident — always use equals.
:::

---

# The Object Contract {.section}

---

# Every Class Inherits from `Object`

| Method | Default behaviour | Override when … |
|---|---|---|
| `boolean equals(Object o)` | identity (`==`) | objects with the same content should count as equal |
| `int hashCode()` | a number derived from the identity | you override `equals` — always both |
| `String toString()` | `TrainNumber@1b6d3586` | a readable text helps (logs, tests, debugging) |

::: callout
The rules for these methods are a **contract**: collections like `HashSet` and `HashMap` rely on them.
:::

::: source
Oracle (n.d.); Bloch (2018, Items 10–12); adapted from Eckstein (2026).
:::

::: notes
Further Object methods (getClass, clone, wait/notify) are not needed here. The previous course called this the "Objektvertrag".
:::

---

# The Contract of `equals` and `hashCode`

::: columns
**`equals` must be**

- **Reflexive:** `a.equals(a)`
- **Symmetric:** `a.equals(b)` ⇔ `b.equals(a)`
- **Transitive:** a = b and b = c ⇒ a = c
- **Consistent:** same result while nothing changes
- **Null-safe:** `a.equals(null)` is `false`
|||
**`hashCode` must**

- Return the same value for **equal** objects
- Stay the same while the object is unchanged
- *May* be equal for different objects — but fewer collisions make hash tables faster
:::

::: callout
Equal objects must have equal hash codes. Otherwise `HashSet` and `HashMap` cannot find them.
:::

::: source
Oracle (n.d.); Bloch (2018, Items 10–11).
:::

::: notes
Demo 4: with TrainNumber the set detects the duplicate; with Passenger (no equals/hashCode) both stay. Typical bug: equals overridden, hashCode forgotten → contains() returns false for an "equal" object because it looks in the wrong bucket.
:::

---

# Writing `equals`, `hashCode` and `toString`

```java
@Override
public boolean equals(Object o) {
    if (this == o) return true;                          // same object
    if (!(o instanceof TrainNumber other)) return false; // null or another type
    return line == other.line && category.equals(other.category);
}

@Override
public int hashCode() {
    return Objects.hash(category, line);                 // the same fields as equals
}

@Override
public String toString() {
    return category + " " + line;
}
```

::: callout
IntelliJ can generate these methods — but you must decide **which fields** define equality.
:::

::: source
Bloch (2018, Items 10–12); course project, module `object-contract` (demo `TrainNumber`).
:::

---

# Value Objects and Entities

::: columns
**Value object**

- Defined by its values; no identity of its own
- Equal if all relevant values are equal
- Ideally immutable
- Examples: `TrainNumber`, `SeatId`, an amount of money, a time
|||
**Entity**

- Has an identity that stays the same while its data changes
- Equal if the **identity** (ID) is equal
- Often mutable
- Examples: a `Booking` (booking number), a passenger account, a train set
:::

::: callout
`hashCode` should only use fields that never change — otherwise an object gets "lost" in a `HashSet` after a change.
:::

::: source
Evans (2004); Bloch (2018, Item 11).
:::

::: notes
This distinction comes from domain-driven design and helps with the oral exam: "How would you implement equals for a booking?" — by booking number, not by all fields; a corrected passenger name must not create a "different" booking.
:::

---

# Exercise: Seat IDs and Bookings {.exercise}

In module `object-contract`, make `ObjectContractExerciseTest` green — write the methods by hand:

- **Exercise 1** `SeatId` — a value object: `equals` (wagon and seat), `hashCode`, `toString` ("W7-63"); it must work as a key in `HashSet` and `HashMap`
- **Exercise 2** `Booking` — an entity: equal by booking number only; the hash code must not change when the passenger name is corrected

::: notes
Exercise 1: the tests check reflexive, symmetric, null and other types. Exercise 2: the hash code must use only number (final) — if it used passenger, the last assertion would fail. Ask: what happens if you put a Booking in a HashSet and then change a field that hashCode uses?
:::

---

# Records {.section}

---

# Records: Data Carriers in One Line

::: columns
**Before (a "normal" class)**

- private final fields
- constructor
- getters
- `equals`, `hashCode`, `toString`
- … about 40 lines, easy to get wrong
|||
**With a record (Java 16+)**

```java
public record Station(String name,
                      int platforms) { }
```

- All of the left side is generated
- Accessors: `name()`, `platforms()`
- Immutable: fields are `final`
:::

```java
public record Station(String name, int platforms) {
    public Station {                                   // compact constructor: validation
        if (platforms < 1) throw new IllegalArgumentException("…");
    }
    public boolean isHub() { return platforms >= 10; } // own methods are allowed
}
```

::: source
Gosling et al. (2025, Section 8.10); Oracle (n.d.); course project, module `records` (demos 5–6); adapted from Eckstein (2026).
:::

::: notes
Records are ideal for value objects (previous slide). They cannot extend a class (they implicitly extend java.lang.Record) but can implement interfaces. "Changing" a record means creating a new one (withDelay in the exercise).
:::

---

# Records: Limits and Pitfalls

- **Shallow immutability:** a record with a `List` component is only immutable if the list is — copy it in the compact constructor with `List.copyOf(...)`
- **No setters:** to "change" a record, create a new one: `connection.withDelay(5)`
- **No inheritance** between records; use interfaces
- **Not for entities** with changing state — records compare all components

::: callout
Optional outlook: `sealed` interfaces with records and record patterns in `switch` let the compiler check that every case is handled (demo 7).
:::

::: source
Gosling et al. (2025, Sections 8.10 and 14.30); Bloch (2018, Item 50); course project, module `records` (demo 7).
:::

::: notes
Demo 7 combines sealed interfaces (session 3: interfaces), records and pattern switch (session 4). Not exam-relevant beyond recognising it.
:::

---

# Exercise: Connections and Itineraries {.exercise}

In module `records`, make `RecordsExerciseTest` green:

- **Exercise 3** `Connection(from, to, minutes)` — validate in the compact constructor; `reversed()` and `withDelay(...)` return **new** records
- **Exercise 4** `Itinerary(List<Connection> legs)` — defensive copy, at least one leg, legs must connect; `totalMinutes()` and `route()`

::: notes
Exercise 4a: in the compact constructor, assign legs = List.copyOf(legs); — the copy is unmodifiable, so the test with add() passes as well. route(): the first from, then every to — a stream with Collectors.joining(" -> ") or a StringBuilder.
:::

---

# Wrap-up and Outlook

::: columns
**Today**

- Variables hold references; Java passes by value
- `==` identity, `equals` equality
- The contract of `equals` and `hashCode` — always both
- Value objects vs. entities
- Records: immutable data carriers
|||
**Next session: polymorphism and exam preparation**

- Polymorphism: one call, many behaviours
- Repetition across the course
- Mock exam in groups of three: oral part and coding at the computer
:::

::: callout
Before next session: finish the exercises, try worksheet 8, and run **Git › Update Project**.
:::

---

# References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Eckstein, T. (2026). *Programmierung II mit Java* [Unpublished course material]. DHBW Mannheim.
- Evans, E. (2004). *Domain-driven design: Tackling complexity in the heart of software*. Addison-Wesley.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Oracle. (n.d.). *Class Object* and *Class Record*. Java SE 25 API documentation. https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html
