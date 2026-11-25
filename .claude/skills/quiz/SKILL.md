---
name: quiz
description: Interactive quiz on a topic or lecture of the topological methods course. One question at a time, waits for the student's answer, hints instead of answers on mistakes, prioritizes weak topics from progress.md, and updates progress.md at the end. Usage /quiz <topic or lecture number>
argument-hint: <נושא או מספר הרצאה>
---

# /quiz: בוחן אינטראקטיבי

The argument is **$ARGUMENTS**: a topic or a lecture number. If it is empty, choose by weakness (step 1).
Follow the teaching rules in `CLAUDE.md`. Everything you say to the student is in Hebrew, with LaTeX math.

## Preparation (silently, without showing the student)
1. Read `progress/progress.md` and `progress/mistakes.md`.
   - Restrict to topics matching the argument (by lecture number or by topic name).
   - **Order of priority:** lowest mastery level first, then topics with no level yet, then topics whose review date has passed.
     Within each group, prefer topics that appear in `mistakes.md` without a ✅.
2. Read the material: `study/NN-<topic>/summary.md` if it exists. Otherwise read the lecture PDF and the matching sections in `book-text/`.
3. Plan 5–8 questions of increasing difficulty, of mixed types:
   recall a definition, check an example, compute, prove a short claim, "why is the condition needed", "what happens if", counterexample, and "explain in your own words" (interview style).
   **Do not reuse** questions that appear in `exercises.md`. Write new ones.

## Running the quiz
- **One question per message.** Number it ("שאלה 2/6"), state the topic, and **stop and wait for the answer.** Do not continue until the student answers.
- **When the answer is wrong or partial:**
  - Say exactly what is wrong.
  - Give **hint 1**: a direction. Let the student try again.
  - Still wrong: give **hint 2**, which is more specific. Let the student try again.
  - Only after that, or if the student asks after two attempts, explain the full solution, and make sure they understand it by asking a short follow-up question.
  - Identify the misconception and add a row to `progress/mistakes.md`:
    `| תאריך | נושא | השאלה | מה עשיתי | אי-ההבנה | הכלל הנכון |`
- **When the answer is correct:** ask "למה?" or a follow-up question once, to rule out a guess. Then move on.
- Keep a silent per-topic score: correct the first time / correct after a hint / wrong.
- The student can say "מספיק" at any time. Then jump to the wrap-up.

## Wrap-up
1. A short summary: what was strong, what was weak, and which misconceptions were found.
2. **Update `progress/progress.md`** for every topic that was asked about:
   - Learning date: if it is empty, today's date. Get today's date with `date +%F`.
   - Mastery level from performance:
     - Everything correct, including the "why": up one level, up to 5. If the level was empty, set it to 3, or 4 if the "why" answers were excellent.
     - Correct after a hint: keep the level, or set it to 3 if it was empty.
     - Wrong: down one level, minimum 1. If it was empty, set it to 2.
   - Next review date by the intervals in `CLAUDE.md` (1→+1, 2→+2, 3→+4, 4→+7, 5→+14 days).
3. Show the student the rows that changed.
