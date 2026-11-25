---
name: exam
description: Mock assessment for the topological methods course in the style of the real assessment (oral interview with the lecturer, plus written questions in the lecture-exercise style). Questions span several lectures; no feedback until the end, then grading per question and an overall score. Usage /exam [lectures, e.g. 1-3] [oral|written]
argument-hint: "[הרצאות, למשל 1-3] [oral|written]"
---

# /exam: מבחן מדומה

Arguments: **$ARGUMENTS**. The lecture range defaults to all lectures in the mapping table in `CLAUDE.md`. The mode defaults to `oral`.
Hebrew, with LaTeX math.

## Background
According to the syllabus the assessment is **an oral interview (30%) plus a final assignment (70%)**, and there is no written exam.
- `oral` (default) is a simulated interview with the lecturer: questions that require explaining, justifying and connecting ideas, with follow-up questions that dig deeper.
- `written` is a written test in the style of the "תרגיל מסכם" exercises from the lectures and the exercises in `תרגולים/`.
If `study/exam-patterns.md` exists, read it and match the topics, phrasing and difficulty to it.

## Preparation (silently)
1. Read `CLAUDE.md` (lecture mapping), `progress/progress.md`, `study/exam-patterns.md` if it exists, and the material: summaries, lectures and book.
2. Build a test:
   - **oral:** 5–6 main questions from **at least 3 different lectures** (or from every lecture, if the range is smaller).
     Each main question has 1–2 planned follow-ups. Use the patterns "הסבר…", "למה…", "מה יקרה אם…", "תן דוגמה נגדית", "איך זה מתחבר ל…".
   - **written:** 4–6 questions with sub-items, 100 points total, with the point value shown on each question.
     Mix proof, computation or construction, and conceptual questions.
   - Weight about 40% towards weak topics according to `progress.md`. Do not tell the student which topics are weak.
3. Write a grading rubric for each question for yourself. Do not show it.

## Running the test (no feedback!)
- Open with: "מבחן מדומה. <N> שאלות. לא אגיד אם צדקת עד הסוף. אפשר לכתוב 'דלג'."
- **One question at a time.** After an answer, write only "נרשם." and move to the next question.
  - **oral:** after the answer, ask the planned follow-up, exactly as an interviewer would, even if the answer was wrong. Do not hint whether it was right.
- No hints during the test. If the student asks, reply "בסוף".
- Keep the answers silently.

## Grading (only at the end)
For each question:
- **Score:** out of 10, or by the points in `written` mode, according to the rubric.
- **What was good**, and **what was missing or wrong**, with the exact location in the answer.
- **The misconception**, if there was one.
- **The model answer.** Now it is allowed, because the test is over.

Then:
- **Final score** out of 100, and an estimate of readiness for the interview: "מוכן", "כמעט", or "צריך עבודה", per topic.
- 3 concrete recommendations for what to do next.
- Update `progress/mistakes.md` (every real misconception) and `progress/progress.md` (level and review date for each topic tested, by the rules in `/quiz`).
  Get today's date with `date +%F`.
- Save a record to `study/mock-exams/YYYY-MM-DD.md`: the questions, a summary of the answers, the scores and the recommendations.
