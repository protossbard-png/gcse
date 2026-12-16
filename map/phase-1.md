# Phase 1 · Curriculum audit

16 December 2026 · [Source materials](../references/README.md) · [Specification register](spec.csv) · [Topic register](topics.csv) · [Evidence by requirement](audit.csv)

## What the evidence shows

The scheme already has a place for each of the 26 numbered OCR content subsections. The main risk is losing detail between the mapping list, the two timetable views and the organiser prompts. Two numbered items lack their own lesson row. A topic title alone cannot establish what was taught at the board. The original files remain unchanged.

**First actions for resource development**

1. Restore explicit coverage of data types and casting under programming basics, and network encryption alongside wired and wireless connections.
2. Give network security its own organiser. Replace the repeated protocols task with prompts matching threats to prevention methods and explaining their limits.
3. Give the later CPU visit a register task distinguishing a memory address from its contents. Bring cache into primary storage as well as CPU performance.
4. Teach the distinction between invalid and erroneous input and require a test plan. Keep deliberate practice in writing SQL, designing validation and tracing algorithms within this project.
5. Check the teaching order below before finalising topic positions. No new teaching materials were produced during the audit.

## Evidence and interpretation

The [OCR qualification page](https://www.ocr.org.uk/qualifications/gcse/computer-science-j277-from-2020/) linked to [J277 version 3.1, May 2026](https://www.ocr.org.uk/Images/558027-specification-gcse-computer-science-j277.pdf) on 16 December. Its edition and 49-page length match the teacher's copy. The register uses **printed pages 6–21** in sections 2b and 2c. Add two to find the PDF page. The 157 rows are project-level summaries of content and required guidance, not an official OCR count or a list of lessons. All search and sort rows include recognition from code, understanding segments, prerequisites and execution on data.

In audit.csv each S ID links to a proposed topic. Mapping numbers refer to column A of Mapping, not Excel row numbers. SOW rows refer to the detailed sheet, columns B–E for theory and G–J for the second strand. Commas denote multiple locations. A dash means no dedicated lesson row or matching organiser prompt was found. An asterisk marks an indirect slide link. Other slide references indicate related prompts, never proof of complete coverage. Look up an S ID in spec.csv for the target and a T ID in topics.csv for the teaching location. Later phases add individual learning and resource links. These 162 links include the CPU cycle in both years, character representation and compression.

## Teaching order to confirm

The provisional 33 blocks follow the detailed SOW headings in each strand, preserving their relative order. Positions are consecutive within a strand, not weeks or original Overview numbers. The second strand collects examinable concepts only. Practical Python remains separate under [D14](../decisions/programming.md).

- **Detailed SOW** places Data Representation 2 at rows 41–45 before CPU and networks. CPU purpose, performance and embedded systems sit at 47–52. Components and architecture return at 95–97. Visualising Logic returns at 99–101.
- **Overview** repeats its main list at rows 2–24 and 28–50, skips label 8, places CPU once at 9 and Data Representation 2 after SQL. Rows 37–42 on the right also list defensive design, testing, algorithms, languages and IDE. SQL, testing, algorithms, languages and defensive design should share one source each across both views. A second appearance can signal retrieval without a second production obligation.
- **Teacher clarification · 16 December 2026** · Use the posted Overview as the current baseline for review. Retain separate CPU and network units with their own objectives. The detailed SOW provides evidence of their content. Neither tab determines the final year boundary. See [D15](../decisions/curriculum.md).

### Confirmed CPU split

[Decision D16](../decisions/curriculum.md#d16--processors-and-cpu-architecture) fixes Processors in Year 1 and CPU Architecture in Year 2. Overview rows 9 and 35 show the same single heading in two copies of the list. Detailed SOW rows 47 and 95 use identical headings for different content. Mapping entry 1 spans both units. The year assignments in [the sequence register](sequence.csv) take precedence over those headings.

### Revision links

- CPU Architecture · Explain why the address of an instruction and the instruction itself are different, using MAR and MDR. Pupils must recall what fetching achieves and how the processor uses memory. The new demand is distinguishing the roles of the registers.
- Network security · Give pupils a network diagram and ask them to justify where data needs protection and why. They must use their earlier understanding of clients, servers and connections to explain the risk and select a suitable protection.

The network example remains a proposal.

## Workbook reconciliation

| Evidence | Finding and proposed handling |
|---|---|
| Mapping 52–58 and 90, SOW 20–22, 55, 101 | Column E is inconsistent. Row 52 describes tracing, 53 describes constructs, 56 and 57 have descriptions without IDs, and 58 pairs trace tables with IDE features. Use column A and C plus the detailed SOW to restore input/process/output, structure diagrams, traces and IDE tools. From row 58 the ID differs from the row. |
| Mapping IDs 15–18, SOW 35, 36, 38, 44 | Four titled rows lack numbers. Restore denary/binary, addition, shifts and hex by meaning. Add binary to hex in both directions and significant bits explicitly. |
| Mapping ID 30, SOW 60–63 and 74 | Encryption appears under security but lacks a connection lesson entry. Cover protection on any network connection, including wired links. |
| Mapping ID 66, Overview 2 and 28, SOW 2–7, slide 11 | Data types and casting lack a detailed SOW entry. Include character separately from string. Check constants as well as variables. |
| Mapping IDs 19 and 22, SOW 12, 39, 42, 43 | Repeated character and compression entries may be deliberate. First encounter can introduce codes and storage savings. Revisit code capacity and justify compression choices using image and sound contexts. |
| SOW 9–12 before 34–45 | Capacity calculations precede full coverage of images and sound. Introduce units, bits per character, pixel dimensions and sampling quantities with supplied values first. Later explain quality trade-offs. |
| SOW 19–22 vs second strand 9–19 | Check learners can follow assignment, branching and loop conditions before tracing a nested algorithm. Introduce subprogram symbols explicitly. |
| SOW 24–27, 48–52, 95–97 | Relate RAM to an executing program. Revisit cache as a speed factor and later as a CPU component. Use data versus address as the prerequisite for register work. |
| SOW 16, 19, 22, 25–26 and 29 in the second strand | Make two-dimensional arrays, records, function returns, local/global scope, array parameters, file opening/closing and random ranges explicit. Use a table of records before SQL filters. |
| SOW 32–40 in the second strand | Include authentication, misuse, validation, subprograms, indentation and comments. Distinguish iterative from final testing. Explicitly contrast a value outside a permitted range with an input of the wrong type. Include test plans and refinement. |
| SOW 66–69, 72–74 | Cover hosting, cloud trade-offs, DNS, TCP/IP and protocol purposes. Name data interception, theft, SQL injection, access levels and physical protection alongside the existing examples. |
| SOW 77–80 and 83–93 | Ensure the three named utilities are represented. Distinguish ethical, privacy, legal, cultural and environmental impacts. Link each law to actions and each licence choice to trade-offs. Investigation methods can support discussion. |
| SOW 55 in the second strand | IDE is a heading only. Include editor, diagnostics, run-time environment and translator with how each supports development. |

## Organiser review

| Slide | Use in the next design pass |
|---|---|
| 1–2 | Keep the examples and gate representations. Add application of algorithmic thinking to a problem and correction of a multi-gate diagram. |
| 3 | Finish the incomplete trace instruction. For input 3 the repeated doubling gives 6, 12, 24, then 34 after adding 10. State a positive starting value to avoid a non-terminating loop for zero or negative values. Check the equal-to-20 and equal-to-30 routes. |
| 4 | The binary search prompt asks for a linear search comparison. Correct the label and include sorted input, code recognition and traces for all five algorithms. |
| 5 | Use slide 5 for Processors. Create a separate CPU Architecture organiser covering components, registers and shared memory. |
| 6–8 | Add file management to OS tasks, cache to primary storage and reliability to the secondary storage criteria. Slide 6 already names defragmentation and encryption despite different SOW examples. |
| 9–10 | Retain translator comparisons and data calculations. Add IDE tasks separately. Slide 10 already supplies nibble, PB and text size. |
| 11–12 | Add character and constants. Use OCR Exam Reference Language for examples here. Keep the practical Python part of slide 12 with the separate workbook. |
| 13 | Retain tables, fields, records and result prediction. SELECT, FROM and WHERE are the named core. Do not make LIKE a separate required outcome on the strength of this slide. |
| 14 | Keep the number, image and character prompts. Add explicit binary/hex conversion, sound and applied compression work in the second block. |
| 15–17 | Include device count in performance, scenario-based choices and connection encryption. Distinguish a DNS service from one server. |
| 18–19 | Slide 18 has empty placeholders. Slide 19 repeats the body of 17 under a security heading. No security task is evidenced there. |

No dedicated organiser was found for the later structure-diagram work, IDE, impacts and legislation, defensive design, testing, arrays, subprograms, files or random generation. Decide how to group prompts during design. Sequences, selection and iteration appear within slide 3.

## Boundaries and assessment

- **Printed pp. 6–9** · Teach register purposes without requiring a register-transfer sequence. Teach virtual memory transfers without detailed paging. Compare storage devices without internal construction. Use decimal units by default. OCR also allows 1,024 conversions and metadata allowances. Use eight-bit ASCII representations in exam practice without memorising codes. Specific compression procedures are unnecessary.
- **Printed pp. 11–16 and 21** · Teach the purpose of layers without requiring each TCP/IP layer name and function. Avoid extra requirements for individual standards, IP address categories, connection protocol internals, segmentation, memorised sorting code or assemblers. Use examples from the workbook as contexts.
- **Printed pp. 17–22, 2d** · Classroom practice in a text-based high-level language, including design, writing, testing and refinement, stays with the separate project. The school still needs practical opportunities, IDE experience and the programming statement. Do not infer compliance from this map. Retain design and reasoning here, including practical SQL queries, validation designs and test plans.
- **Printed pp. 23–34, 3a–3e** · Plan for the extended response on Paper 1. Match Paper 2 responses to the question. Section A permits flexible logical representations. For a Section B write task use OCR Exam Reference Language here. Ordinary pseudocode is insufficient for that response type. Refer to pp. 25–31 for notation, 32–33 for command words and 34 for assessment objectives.
