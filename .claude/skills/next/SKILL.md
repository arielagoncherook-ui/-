---
name: next
description: Recommends the single best thing for the student to study right now in the topological methods course, based on progress.md (due reviews, weak topics, unlearned lectures), mistakes.md and which study materials exist. Usage /next
---

# /next: מה הכי נכון ללמוד עכשיו?

Hebrew. Short and decisive: **one main recommendation**, not a menu.

## Data
1. Get today's date with `date +%F`.
2. Read `progress/progress.md`, `progress/mistakes.md`, and the mapping table in `CLAUDE.md`.
3. Check which study materials exist: Glob `study/*/summary.md` and `study/*/exercises.md`, and lectures in `סיכומים וספרים/הרצאה *.pdf`.
   **A lecture PDF that has no row in the table in `CLAUDE.md` is a new lecture.**

## Priority order (pick the first that applies)
1. **A new lecture has no summary:** recommend running the `summarizer` agent on it, then reading it. Without a summary there is nothing to study from.
2. **Open misconceptions** in `mistakes.md`, especially recurring ones, or **reviews that are overdue**: recommend `/review`.
3. **A topic at level 1–2:** recommend reading the relevant section of its `summary.md`, then `/quiz <topic>`.
4. **A topic that has never been checked** (empty level) from a lecture that has already been taught: recommend `/quiz <lecture>`. If there are no exercises yet, recommend running `exercise-maker` first.
5. **Topics at level 3:** recommend `/explain-back <topic>`, to move from "יודע לפתור" to "יודע להסביר" for the interview.
6. **Everything is at level 4 or higher:** recommend `/exam` on the material so far, or reading ahead on the next syllabus topic in the book.

## Output
- **עכשיו:** the action (the exact command) and the topic.
- **למה:** 1–2 sentences, based on the data (level, date, mistake).
- **זמן משוער:** in minutes.
- **אחרי זה:** 1–2 next steps.
- A one-line overview: how many topics are due today, how many misconceptions are open, and the average mastery level.

Do not change any files. This command only reads.
