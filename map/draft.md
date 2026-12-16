# Proposed course divisions · 16 December 2026

For discussion. Only the two CPU year placements are settled. Numbers indicate draft order, independent of the permanent topic IDs. The existing registers remain unchanged.

[Source index](../references/README.md) · [Full requirement descriptions](spec.csv) · [Draft coverage links](draft-coverage.csv)

PowerPoint prompts determine the main divisions. SOW rows fill omissions and the Overview informs the sequence. Slide numbers below refer to the original organiser. OCR references use J277 v3.1. Examples illustrate tasks and contexts. Section 3c gives exam notation. Practical Python and practical IDE delivery remain in the separate project.

## Year 1

### 1. Boolean logic

Slide 2 · OCR 2.4.1

- Recognise and draw AND, OR and NOT gates. Complete truth tables.
- Build combined circuits and translate between diagrams, expressions and truth tables.

### 2. Data capacity

Slide 10 · OCR 1.2.3

- Explain binary storage. Convert bits, nibbles, bytes and KB through PB.
- Calculate text, image and sound sizes and the number of files that fit. Introduce each quantity with a worked example.

### 3. Computational thinking

Slide 1 and teacher addition · OCR 2.1.1, 2.1.2 and introduction to 2.2.3

- Apply abstraction, decomposition and algorithmic thinking.
- Identify inputs, processes and outputs for a given problem.
- Use decomposition to identify smaller jobs. Introduce a subprogram as a named set of instructions that performs one job when called. Show how control returns to the main algorithm.
- Trace two rounds of a quiz. Each round calls the same “Check answer” subprogram with different answers. Ask pupils to show where the quiz continues after each call. No coding required.

### 4. Variables, data types and expressions

Slide 11 · OCR 2.2.1, 2.2.2, 2.2.3

- Use identifiers, variables, constants, assignment, input and output. Select integer, real, character, string or Boolean and use casting.
- Evaluate arithmetic, including powers, DIV and MOD, comparisons and random values within bounds.

### 5. Visualising logic 1 · following and writing algorithms

Slide 3 · OCR 2.1.2, 2.2.1

- Use sequence, selection, count-controlled and condition-controlled loops, and Boolean conditions.
- Read and draw flowcharts, including labelled branches and subprogram symbols. Follow the quiz call and return from section 3. Write pseudocode, read OCR reference language and trace variables and outputs.

### 6. Primary storage

Slide 7 · OCR 1.2.1

- Explain why memory is needed. Compare RAM, ROM and cache, including purposes and volatility.
- Explain how virtual memory moves data between RAM and secondary storage. Introduce persistent storage here.

### 7. Secondary storage

Slide 8 · OCR 1.2.2

- Distinguish optical, magnetic and solid-state storage.
- Justify choices using capacity, speed, portability, durability, reliability and cost.

### 8. Data representation 1 · binary, text and images

Slide 14 · OCR 1.2.4

- Convert between denary and eight-bit binary. Identify significant bits, add, explain overflow and shift in both directions.
- Explain character sets, ASCII, Unicode and code capacity. Relate pixels, resolution, colour depth and metadata to image files.

### 9. String manipulation

Slide 12 · OCR 2.2.3

- Concatenate strings and extract substrings using positions and lengths.
- Interpret length, case conversion and character-code operations in OCR notation.

### 10. Processors

Slide 5 · OCR 1.1.1, 1.1.2, 1.1.3

- Explain the CPU’s purpose and fetch, decode and execute. Compare clock speed, core count and cache size alone and in combination.
- Identify embedded systems and explain their purpose, characteristics and constraints.

### 11. Networks

Slide 15 · OCR 1.3.1

- Compare LAN and WAN, client-server and peer-to-peer networks.
- Draw and compare star and mesh topologies. Explain the effects of bandwidth and device count.

### 12. Network hardware and connections

Slide 16 · OCR 1.3.1, 1.3.2

- Explain NICs, switches, routers, wireless access points and transmission media. Compare Ethernet, Wi-Fi and Bluetooth.
- Recognise IPv4, IPv6 and MAC formats and purposes. Explain the role of connection encryption.

### 13. The internet and protocols

Slide 17 · OCR 1.3.1, 1.3.2

- Explain DNS, hosting, web clients and servers, and cloud services. Follow a web request.
- Explain standards and layers. Distinguish TCP/IP, HTTP, HTTPS, FTP, SMTP, POP and IMAP.

### 14. Arrays and files

SOW 16 and 22 · OCR 2.2.3

- Trace indexed access and updates in fixed-length 1D and 2D arrays.
- Follow open, read, write and close operations. Distinguish values held in an array from saved data.

### 15. Records and SQL

Slide 13 · OCR 2.2.3

- Identify tables, fields and records. Relate a row to a record and a column to a field.
- Write SELECT, FROM and WHERE queries and predict the returned rows and columns.

### 16. Searching algorithms

Slide 4 · OCR 2.1.3

- Trace linear and binary searches including unsuccessful searches. Explain the sorted-input requirement.
- Recognise both methods from code fragments and explain the steps.

## Year 2

### 17. Data representation 2 · hexadecimal, sound and compression

SOW 41–45 · OCR 1.2.4, 1.2.5

- Convert between hexadecimal, binary and denary. Explain sound sampling, sample rate, bit depth and duration.
- Compare lossy and lossless compression and justify a choice for a file.

**Revisits Year 1 sections 2, 7, 8** · Fit an image and a recording on a storage device. Calculate sizes and choose which file to compress. Use binary place value to convert a colour byte to hex.

### 18. CPU Architecture

SOW 95–97 and Mapping 1 · OCR 1.1.1

- Explain the stored-program concept and shared memory for instructions and data. Link the ALU, control unit and cache to the cycle.
- Distinguish the PC, MAR, MDR and accumulator by purpose and contents, including addresses versus data.

**Revisits Year 1 sections 6, 10** · Explain why fetching an instruction needs both its address and its contents. Identify the relevant registers and explain the purpose of each stage.

### 19. Systems software

Slide 6 · OCR 1.5.1, 1.5.2

- Explain interfaces, memory management, multitasking, peripheral management and drivers, user accounts and file management.
- Explain encryption, defragmentation and compression utilities.

**Revisits Year 1 sections 6, 7** · Explain what the OS manages when two applications compete for RAM and a user saves a file.

### 20. Sorting algorithms

Slide 4 · OCR 2.1.3

- Trace bubble, insertion and merge sorts, showing intermediate states.
- Recognise each algorithm from a fragment and explain its operations.

**Revisits Year 1 sections 5, 14, 16** · Sort a list, then trace a binary search on it. Explain why the original order mattered.

### 21. Subprograms and scope

SOW 19 · OCR 2.2.3 · Proposed follow-up to section 3. Placement of detailed programming content remains under review.

- Choose procedures or functions. Trace arguments, parameters and return values.
- Distinguish local and global variables and constants. Pass and return arrays.

**Revisits Year 1 sections 4, 5, 14** · Trace a function using an array and explain which variable changes when a result is returned.

### 22. Visualising logic 2 · designing and refining solutions

SOW 99–101 · OCR 2.1.2

- Draw structure diagrams showing how the main task uses the subprograms first introduced in section 3. Combine nested selection and iteration.
- Create, complete, correct and refine algorithms using flowcharts, pseudocode and OCR Exam Reference Language.

**Revisits Year 1 sections 1, 3, 5** · Decompose a problem, then use a trace to locate a wrong Boolean branch inside a loop and fix it.

### 23. Languages and translators

Slide 9 · OCR 2.5.1

- Compare the purposes and characteristics of high-level and low-level languages.
- Explain why translation is needed and compare compilers and interpreters.

**Revisits Year 1 sections 10** · Explain why a processor cannot directly execute a high-level instruction.

### 24. IDE tools

SOW 55 · OCR 2.5.2

- Explain how editors and error diagnostics support development.
- Distinguish the functions of the translator and run-time environment.

**Revisits Year 1 sections 4, 5** · Choose the tool that helps investigate an invalid expression and the tool that helps check unexpected output.

### 25. Defensive design

SOW 32–34 · OCR 2.3.1

- Anticipate misuse, design authentication and validate inputs. Explain what happens after invalid input.
- Improve maintainability through subprograms, naming, indentation and comments.

**Revisits Year 1 sections 1, 4, 9, 15** · Design checks for a new record using type, range and string length. Distinguish these checks from verifying identity.

### 26. Testing and debugging

SOW 37–40 · OCR 2.1.2, 2.3.2

- Compare iterative and final testing. Diagnose syntax and logic errors.
- Create test plans with normal, boundary, invalid and erroneous data. Compare expected and actual outputs and refine the solution.

**Revisits Year 1 sections 4, 5, 9** · Test the previous input rules, including an endpoint, a value outside the range and a wrong type. Trace a failing case.

### 27. Network security

Slide 19 heading only and SOW 72–74 · OCR 1.4.1, 1.4.2

- Recognise malware, social engineering, brute force, denial of service, interception, theft and SQL injection at a conceptual level.
- Justify protections including penetration testing, anti-malware, firewalls, access levels, passwords, encryption and physical security.

**Revisits Year 1 sections 11, 12, 13, 15** · Annotate a client-server diagram to explain which protections apply to transmitted data and which apply to stored records.

### 28. Ethical, cultural and privacy issues

SOW 83–85 and 89 · OCR 1.6.1

- Discuss effects on different groups, including access, inclusion and the digital divide.
- Evaluate privacy and ethical trade-offs in collecting and sharing data.

**Revisits Year 1 sections 11, 13, 15** · Consider what is collected in a cloud database, who benefits and who may be excluded.

### 29. Environmental issues

SOW 88–89 · OCR 1.6.1

- Discuss energy use, manufacture, device lifespan and electronic waste.
- Weigh environmental consequences of keeping, upgrading or replacing technology.

**Revisits Year 1 sections 6, 7, 10** · Assess whether a memory or storage upgrade could extend the life of existing computers.

### 30. Legal issues and licensing

SOW 92–93 · OCR 1.6.1

- Apply the Data Protection Act 2018, Computer Misuse Act 1990 and Copyright, Designs and Patents Act 1988 to scenarios.
- Explain licensing and recommend open-source or proprietary software with reasons.

**Revisits Year 1 sections 13, 15** · Distinguish handling personal records, unauthorised access and copying software in one online service.

## Checks before agreeing the sequence

All 157 register entries have a proposed home across 26 content subsections. All 16 first-year sections have at least one proposed later task. Links touch selected ideas only. Explicitly revisit truth tables, embedded systems, protocol names, binary overflow and shifts through short mixed questions.

Check that Year 1 leaves time for tracing before searching. If time is short, keep the two search methods together and move the whole section to the start of Year 2. Review the relative load of the two years using available lessons.

Slide 18 is empty and 19 repeats slide 17. New coverage is needed for security. The draft separates searching and sorting from slide 4 and gives the second CPU unit its own objectives. Compare the [original audit](phase-1.md) for the other gaps.
