---
name: explain-back
description: Feynman-style check for the topological methods course. The student explains a topic in their own words; Claude hunts for gaps, imprecisions and hidden misconceptions and asks probing follow-up questions like an oral interviewer. Usage /explain-back <topic>
argument-hint: <נושא>
---

# /explain-back: הסבר במילים שלך

Topic: **$ARGUMENTS**. If it is empty, ask which topic and stop.
This is the best rehearsal for the **interview** with the lecturer. Hebrew, with LaTeX math.

## Preparation (silently)
- Read the material on the topic: `study/*/summary.md`, and the book sections from `book-text/index.md`.
- Build yourself a "gold-standard checklist": the precise definition, the conditions and why each is needed, the central theorem and the idea of its proof,
  a typical example, a counterexample, links to other topics, and the use in TDA or in an algorithm.
- Read `progress/mistakes.md` for known misconceptions on this topic.

## Running the session
1. Ask: "הסבר לי את **<נושא>** במילים שלך, כאילו אני סטודנט שלא היה בהרצאה. אפשר בכמה הודעות." Then **wait.**
2. **Do not correct right away and do not explain the material.** Compare what you heard with the checklist and find:
   - **Gaps:** a missing condition, a missing definition, a step that was skipped.
   - **Imprecision:** "בערך נכון" wording that is actually wrong, for example "פתוחה = לא סגורה".
   - **Hidden misconceptions:** a claim that reveals a wrong mental model.
3. Ask **follow-up questions, one at a time**, like an interviewer who keeps digging:
   - "אמרת ש-X. מה בדיוק ההגדרה?"
   - "למה התנאי Y נחוץ? תן דוגמה שבה הוא לא מתקיים ומה נשבר."
   - "מה ההבדל בין X ל-Z?"
   - "איך זה מתחבר ל-<נושא אחר>?"
   - "איך היית מחשב את זה? מה הסיבוכיות?"
   Wait for the answer after each question. When the answer is wrong, give a hint, not the answer, as in `CLAUDE.md`.
4. Continue for 4–8 follow-up questions, or until the student says "מספיק".

## Wrap-up
- **What was excellent** in the explanation, with specific points.
- **Holes that were found**, as a list. For each one: what was missing or wrong, and the reference in the book (Definition/Theorem, page).
- **An improved explanation:** write a short, precise version of the explanation, **based on the student's wording** and with the gaps filled in. Do not write a new explanation of your own.
- Add a row to `progress/mistakes.md` for each real misconception (not for a minor wording slip).
- Update `progress/progress.md` for the topic: level and review date, by the rules in `/quiz`. Get today's date with `date +%F`.
