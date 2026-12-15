# Phase 0 verification · 15 December 2026

- Reopen a clean copy from the README. Follow STATUS and AGENTS to the first open roadmap task, its sources and blank output. No conversation history is needed to identify P1.1. This checks file-based handover. Automatic discovery from a separate live ChatGPT Project conversation remains unverified.
- Compare Git blob hashes for the workbook and presentation against the uploads. Check the Drive parent and four child IDs.
- Run `python3 tools/check.py --test`. It checks internal navigation and records, then uses in-memory examples only. A concept must find the five relevant files and exclude an unrelated file. A mixed assessment must return two concepts. Teacher approval changes only the classroom count. Reopening the worksheet removes its current approval, and fixing it restores only production. A broken concept link must fail.
- Empty registers are intentional. Use strict mode only at final coverage review. No claims about curriculum coverage or teaching quality follow from passing setup checks.
- Single records serve multiple views. The dashboard is a handover, the roadmap holds task completion, work.csv holds feedback and issues and resources.csv supplies both progress measures.
