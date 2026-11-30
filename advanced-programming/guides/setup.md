---
course: Advanced Programming in Java
kind: guide
title: Setting up Java, IntelliJ and the course project
subtitle: Please do this before session 1 — it takes about 30 minutes
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

In this course you work in one Java project that contains the demos and the exercises of every session. The exercises are **JUnit tests**: they start red, and you write the code that makes them green. You need a laptop on which you can install software, about 5 GB of free disk space and an internet connection. You do **not** need a GitHub account.

If something does not work, bring your laptop to session 1 — we fix it together at the start.

## Install Java 25 (JDK)

1. Download the **JDK 25 (LTS)** from [adoptium.net](https://adoptium.net) (Eclipse Temurin) for your operating system and install it with the default options.
2. Open a terminal (Windows: *Terminal* or *cmd*; macOS: *Terminal*) and check:

```bash
java -version
```

> The output must show version **25**. A different version is fine on your computer as long as IntelliJ uses 25 for the course project (step 4).

## Install IntelliJ IDEA

Download **IntelliJ IDEA** from [jetbrains.com/idea](https://www.jetbrains.com/idea/download/) and install it. The free version is enough. With your DHBW e-mail address you can also get the full version for free at [jetbrains.com/student](https://www.jetbrains.com/community/education/#students).

Visual Studio Code works too, but the course is prepared for IntelliJ — use it at your own risk.

## Get the course project

1. Create a folder for your projects, for example `C:\Projects` (Windows) or `~/Projects` (macOS). Avoid folders that are synchronised by OneDrive or iCloud.
2. In IntelliJ: **File › New › Project from Version Control** (on the start screen: **Clone Repository**).
3. URL: `https://github.com/Moonstroke82/advanced-programming-java` · Directory: your projects folder.
4. Click **Clone**. If IntelliJ says Git is missing, click **Download and Install**. When asked, click **Trust Project**.

IntelliJ now loads the Maven project and downloads JUnit; this takes a few minutes the first time (progress bar at the bottom right).

## Check the Java version of the project

Open **File › Project Structure › Project** and set **SDK** to **25** (if it is not in the list: **Add SDK › JDK** and select the folder you installed in step 1, or **Download JDK › version 25, Eclipse Temurin**). Set **Language level** to **SDK default**.

## Run the setup check

1. Open the project view on the left and find the module `setup-check`.
2. Right-click its folder `src/test/java` › **Run 'All Tests'**.

> **All tests green?** You are ready for session 1. Red or errors? Read the message at the bottom — it usually names the problem (most often: wrong SDK, see step 4).

## Before every session: get the new material

New demos and exercises are added during the semester. Before each session: **Git › Update Project** (Windows `Ctrl+T`, macOS `⌘T`), keep the default *Merge*, click **OK**.

Your own code stays on your laptop. To keep a version of it, use **Git › Commit** (saved only locally; nothing is uploaded).

::: hint
**Update Project shows a conflict?** This happens when you changed a file that was also updated. Choose *Accept Theirs* to take the new version from the course (your version of that file is lost), or *Merge* to combine both by hand.
:::

## Rules for AI tools

You may use AI tools to have code explained to you. Write the exercise code yourself — you need this skill in the exam, where AI tools are **not** allowed. Some sessions include tasks where you generate code with AI on purpose and then check it.
