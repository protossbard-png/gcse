# Curriculum and resource map

[Phase 1 findings](phase-1.md) · [Workbook cross-reference](audit.csv). Run `python3 tools/check_audit.py` with openpyxl to check the original workbook links. [Confirmed course years](sequence.csv) records only agreed placements. Join to topics by ID. Positions record the detailed SOW source order only. See [D15](../decisions/curriculum.md) for sequencing. The audit is a source comparison. Keep scope.csv for the individual learning requirements developed in Phase 2.

Apply [D14](../decisions/programming.md) across both strands. Map all J277 concepts. Record any exclusively practical Python delivery separately in the audit notes with the relevant specification reference. Exclude practical Python files from the register and both completion measures.

Use UTF-8 CSV, one row per record. Quote text containing commas. IDs use a permanent letter and four digits allocated in sequence. Keep IDs independent of ordering and OCR numbers. Never recycle one. Folder IDs stay fixed when teaching order changes.

- [Specification](spec.csv) · S for a single sourced requirement. Include edition, reference and page. Preserve old rows when specifications change.
- [Topics](topics.csv) · T with strand, position and title.
- [Learning](learning.csv) · K for a single piece of knowledge or skill. Record an observable expectation and the canonical definition or method. Link to its topic brief.
- [Scope](scope.csv) · one S, T, K combination per row. Repeat IDs for many-to-many links. Add new mappings for a future qualification without changing the underlying K.
- [Resources](resources.csv) · R for each planned release, including answer files and cumulative work. Give each a title, kind, revision, editable source, release link, evidence and two independent statuses.
- [Coverage](coverage.csv) · link each R to every K it uses. Specify the slide, page or question and the role, e.g. teaches, practises, retrieves, assesses or answers. Record assumptions as prerequisites where a change could affect the task.
- [Answers](answers.csv) · connect the pupil R and question to the answer R and location. Shared keys may cover multiple worksheets. Map the key itself in coverage too.

## Use the links

Run `python3 tools/check.py K0001` to see affected files and locations. Enter an S or T for a wider lookup, or an R to see its concepts and related resources. Use the exact concept for precise changes. Inspect related answers as well as cross-topic materials. Without Python, filter scope for the ID, coverage for each K, answers for the resulting Rs, then resources for their links. Record the review in [work](../project/work.csv).

## Progress

Production is planned, draft, provisional, revision-required or retired. Classroom is untried, tried, approved or revisit. Use yes or no for needs_answer. Include every planned item once and exclude retired records. Both percentages use all active items, including teacher materials which can be confirmed during marking. Production counts provisional. Classroom counts approved only. A missing denominator means unscoped. Label incomplete inventories clearly.

Run `python3 tools/check.py --strict` at the full course coverage review. Check semantic accuracy manually against each brief. Automated links cannot establish educational quality.
