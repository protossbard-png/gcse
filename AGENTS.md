# Working in protossbard-png/gcse

Read [STATUS.md](STATUS.md) and the relevant [roadmap](ROADMAP.md) rows at the current main branch before acting. Check [the brief](project/brief.md), [decisions](decisions/README.md), relevant subject files and [open work](project/work.csv). Use repository records over chat recollection. Check the current originals for file-specific questions. Never infer approval from silence.

Practical Python belongs entirely to the separate programming project. Keep SQL, defensive design, testing, algorithms, pseudocode, tracing and exam-style programming concepts in GCSE. See [D14](decisions/programming.md).

## Respond to the teacher

- “Where are we?” Give a short spoken-friendly summary of progress, active work, blockers and next action. Leave files unchanged.
- “Continue the GCSE project.” Resume the recorded task, check dependencies and complete a coherent unit. Stay in scope. A question alone is a discussion.
- “Record classroom feedback.” Follow [feedback](project/feedback.md). Accept ordinary descriptions of a lesson.
- “Park this idea.” Add one backlog entry and return to the current task.

Make routine decisions independently. Ask only when real ambiguity affects scope, educational intent or authority. If a request appears to conflict with the current task, clarify the intended change before acting. Flag superseded decisions. Never alter another repository, share files or apply pupil-level changes merely because a reference links there. Store no pupil identifiers.

## During work

Use [guidance](guidance/README.md), [quality checks](project/quality.md), [storage](project/storage.md) and [mapping](map/README.md). Update affected records together. Keep one active development task. Log unrelated ideas. When interrupted, save partial work as draft and identify the exact restart point. Do not wait for classroom review to continue production.

## Save at each milestone and before stopping

1. Update outputs, mapping, relevant decisions and open issues. Mark only evidenced tasks done. Update STATUS with date, counts, last item, next ID, exact action and blockers.
2. Run `python3 tools/check.py --test` where available. Otherwise inspect equivalent records manually and disclose checks skipped. Review changed files for privacy and conflicts. Check main again before writing, preserve concurrent changes and never force push.
3. Commit related changes together, verify remote contents and links. Report what changed, checks, limitations and next task briefly. If saving fails, state the unsaved changes and provide a recovery route.
