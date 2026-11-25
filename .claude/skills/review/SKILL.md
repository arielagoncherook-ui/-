---
name: review
description: Spaced-repetition review session for the topological methods course. Asks questions on topics whose review date in progress.md has arrived and on unresolved misconceptions from mistakes.md, then reschedules them. Usage /review
---

# /review: חזרה מרווחת

Hebrew, with LaTeX math. Follow the teaching rules in `CLAUDE.md`.

## Choosing material (silently)
1. Get today's date with `date +%F`.
2. From `progress/progress.md`, collect the **due topics**: review date ≤ today. Sort by lowest level first, then by the oldest date.
3. From `progress/mistakes.md`, collect **open misconceptions**: rows without ✅. These come first.
4. If nothing is due and no misconception is open, tell the student, show the nearest review date, and suggest `/next` or `/quiz` on a new topic. Then stop.
5. Plan **6–10 questions**:
   - For each open misconception, one question that **checks the same misconception in a new context**. Never repeat the original question; build a variation that would catch the same mistake.
   - For each due topic, one or two questions: a short definition plus an application or a "why".
   - Interleave topics. Do not cluster questions by topic, because interleaving improves retention.
   - Start with a short list: "היום בחזרה: <נושאים>, <N> שאלות".

## Running the session
- One question at a time. Wait for the answer.
- Wrong answer: hint 1, then hint 2, then the solution, as in `/quiz`.
  - A new misconception gets a new row in `mistakes.md`.
- Correct answer: one short "why" follow-up.
- A question on an old misconception that is answered correctly **without a hint**: add `✅ תוקן ב-<תאריך>` to the end of the "הכלל הנכון" column of that row.

## Wrap-up
- Update every topic that was reviewed in `progress/progress.md`: level and review date, by the rules in `/quiz` and the intervals in `CLAUDE.md`.
- Show the student a summary: what was closed (✅), what is still open, and when the next review is.
