from lib import *
d=Doc("../Unit3_Professional_Writing_Skills.pdf","UNIT 3: Professional Writing Skills",
 "Compiled study notes based on the Units 3, 4, 5 Exam Study Guide, expanded with examples and practice questions for exam preparation.",
 "Style & Structure · Email & Netiquette · Responsible AI Use · Resume & Cover Letter")
d.h1("1. Structure and Style of Professional Writing")
d.p("Professional and technical writing differs from academic essays or creative writing. Its aim is <b>operational utility</b>: busy readers (managers, clients, colleagues) must understand complex information quickly and decide without ambiguity.")
d.h2("Key principles of professional style")
d.bl(["<b>Reader-centric ('You' attitude):</b> write for the reader's needs, knowledge baseline and time constraints. Use the 'You' attitude, not the self-referential 'I/We' perspective.",
"<b>Inverted pyramid:</b> conclusion / recommendation / required action first, then evidence, method and background.",
"<b>Active voice:</b> passive is acceptable in scientific experiment reports ('The solution was heated to 100°C'), but professional engineering writing prefers active voice. It names the actor, is 20-30% shorter and fixes responsibility.",
"<b>Avoid nominalizations ('zombie nouns'):</b> a verb/adjective turned into an abstract noun, e.g. 'conduct an investigation' instead of 'investigate', 'perform an analysis of' instead of 'analyze'. They bloat text and hide the action.",
"<b>Readability and chunking:</b> aim for 15-20 words per sentence (comprehension falls from ~90% at 15 words to under 10% above 40 words). Use subheadings, bullets, bold lead-ins and whitespace."])
d.cmp("Nominalization and passive voice",
 ["\"An evaluation was carried out by the development team in relation to the new compression algorithm, and the arrival at a decision was made that the implementation of the system will result in the achievement of performance enhancements.\""],
 ["\"The development team evaluated the new compression algorithm and concluded that deploying it will increase data processing throughput by 28%.\""],
 "36 words, heavy nominalizations, hidden actor (passive), no numbers.",
 "20 words (44% shorter), strong active verbs, named actor, specific result.")
d.q("EASY","What is a nominalization ('zombie noun')? Give one example.","A verb or adjective unnecessarily converted into an abstract noun, which drains energy and adds words. Example: 'perform an analysis of' should be 'analyze'; 'conduct an investigation' should be 'investigate'.")
d.q("EASY","State the inverted pyramid principle.","Put the main conclusion, recommendation or required action in the opening paragraph, then follow with supporting evidence, methodology and background.")
d.q("MEDIUM","Why does professional engineering writing prefer active voice over passive voice? When is passive acceptable?","Active voice identifies who did what, shortens sentences by 20-30% and avoids ambiguity about technical responsibility. Passive is legitimate in formal scientific experiment reporting where the process matters more than the person, e.g. 'The solution was heated to 100°C'.")
d.q("HARD","Rewrite and justify: 'A decision was made by the team to carry out the replacement of the old server.'","'The team decided to replace the old server.' The passive and nominalized phrases ('a decision was made', 'carry out the replacement') are replaced with an active actor ('The team') and strong verbs ('decided', 'replace'). Word count drops from 16 to 8 and the actor is explicit.")

d.h1("2. Email Writing and Netiquette")
d.p("Email is the main <b>asynchronous</b> (not at the same time) medium of formal communication. It leaves a permanent audit trail, reflects your professionalism and builds institutional credibility.")
d.h2("Structure of a professional email")
d.bl(["<b>Descriptive subject line:</b> concrete, searchable, with action tags such as [Action Required] / [Approval Needed]. Never blank or one word ('Hi', 'Issue', 'Query'). Example: 'Approval Needed: Q3 Database Server Migration Budget - Team DevOps'. Other tags: [Briefing].",
"<b>Professional salutation:</b> honorific + surname ('Dear Dr. Pujara,'). Also 'Dear Professor Jha,' or 'Hello Mr. Sharma,'. Avoid overly informal greetings ('Hey guys,', 'Hi buddy,') and outdated formulas ('Respected Sir,', 'To Whom It May Concern').",
"<b>Direct purpose statement (hook):</b> first line states why you are writing, e.g. 'I am writing to formally request a two-week extension...'.",
"<b>Scannable body:</b> 2-3 sentence paragraphs, bold lead-ins, bullets or tables for multiple items.",
"<b>Call-to-action and deadline:</b> who must do what, by when, through which channel. 'Let me know what you think' causes paralysis.",
"<b>Sign-off and signature block:</b> 'Sincerely,' / 'Best regards,' / 'Warm regards,' + full name, designation, department, institution, phone, location."])
d.h2("Netiquette rules")
d.table([["Rule","Detail"],
["To vs CC vs BCC","<b>To</b> = people who must act; <b>CC</b> = information only; <b>BCC</b> = large lists to protect privacy and avoid Reply-All storms. Never use BCC to secretly watch colleagues."],
["Reply All hazard","Use only if everyone on the thread needs your reply. 'Thanks!' / 'Noted' to all clutters inboxes."],
["Turnaround and holding email","Acknowledge within 24-48 hours on working days. If a full answer needs time, send a holding note with a date: 'I will provide a complete report by Thursday, 3:00 PM IST.'"],
["24-hour cooling-off","Never send an email while angry. Emails are permanent, forwardable and legally admissible. Draft, wait 24 h, re-read."],
["Attachments","Mention them in the body ('As attached in Appendix A (PDF, 2.4 MB)...'), use clear file names (Project_Alpha_Architecture_v1.2.pdf, not document(1).pdf), keep under 10 MB or share a secure cloud link."]],[42,132])
d.cmp("Email requesting a lab make-up",
 ["Subject: exam issue","Hey professor, i missed the communication lab test yesterday because i had some personal emergency stuff come up. can u pls give me a re-test or tell me when to come to ur cabin? also send me the questions that came in the test so i can prepare. thanks. Sent from my iPhone"],
 ["Subject: Request for Make-Up Lab Evaluation - Ashita Thakur (B.Tech IT, Roll No. 36001386)","Dear Professor Jha, I am writing to respectfully inform you that I was unable to attend the Professional Communication Lab evaluation on Tuesday, November 18, 2026, due to sudden acute food poisoning. I have attached my medical certificate from the University Health Centre. I have completed the preliminary workbook exercises independently. Could you kindly advise if I may attend an alternative lab batch this week, or schedule a 15-minute slot in your office hours? Thank you for your consideration and guidance.","Sincerely, Ashita Thakur | B.Tech IT (Semester I) | Roll No. 36001386 | Section A | Adani University | Email and mobile"],
 "cryptic subject, slang greeting, vague reason, entitled demand for the questions, no name / roll number / section, default mobile signature.",
 "identifiable subject, formal salutation, clear reason with proof, shows initiative, polite non-entitled request, complete signature block.")
d.q("EASY","Differentiate between To, CC and BCC.","To: direct recipients who must act or reply. CC (carbon copy): informed for awareness only, no action expected. BCC (blind carbon copy): hidden recipients, used for large distribution lists to protect privacy and prevent Reply-All storms; it must not be used to spy on colleagues.")
d.q("EASY","What is a 'holding email'? Give an example.","A brief acknowledgement sent when a full reply needs time. Example: 'Thank you for your email. I am analyzing the server logs and will provide a complete diagnostic report by Thursday, 3:00 PM IST.'")
d.q("MEDIUM","List the six components of a professional email.","1) Descriptive subject line, 2) professional salutation, 3) direct purpose statement, 4) scannable body paragraphs, 5) call-to-action with deadline, 6) formal sign-off with signature block.")
d.q("MEDIUM","Why is the 24-hour emotional cooling-off rule important?","A written message is permanent, forwardable and can be used legally. An email written in anger can damage relationships and reputation. Drafting, waiting 24 hours and re-reading with a calm mind lets you remove emotional or unprofessional language.")
d.q("HARD","A student writes 'Subject: help' and 'Hey sir, send me notes'. Identify five faults and rewrite the opening.","Faults: vague subject; informal greeting; no self-identification (name/roll/section); no context or reason; no polite request, deadline or sign-off. Rewrite: 'Subject: Request for Unit 3 Lecture Notes - [Name], B.Tech IT, Roll No. __. Dear Professor Jha, I am writing to request the Unit 3 lecture notes, as I missed Tuesday's class due to illness. Could you please share them by Friday? Thank you. Sincerely, [Name], Roll No. __, Section A.'")

d.h1("3. Responsible Use of AI for Emails, Correspondence and Resumes")
d.p("Generative AI (LLM-based tools such as GPT, Claude, Gemini, Copilot, Grammarly) can draft, summarize and adjust tone in seconds, but uncritical reliance on it creates serious risks.")
d.h2("Engineering use cases")
d.bl(["<b>Summarization:</b> condense 50-page vendor documents or API specs into short briefs.","<b>Drafting:</b> first skeletons of memos, proposals and SOPs; beats blank-page syndrome.","<b>Tone modulation:</b> turn blunt or defensive text into diplomatic, constructive feedback.","<b>Resume optimization:</b> align bullets with the job description, find missing keywords, standardize action verbs."])
d.h2("Pros and cons")
d.table([["Dimension","Pros","Cons / risks"],
["Speed","First drafts 60-80% faster; automates routine templates.","Cognitive laziness; text accepted without checking logic."],
["Accuracy","Quickly extracts patterns across broad domains.","<b>Hallucinations:</b> confident but false facts, fake APIs, invented statistics or clauses."],
["Privacy and IP","Enterprise tools run in closed security boundaries.","<b>Data leakage:</b> pasting source code, patents or client data into public LLMs exposes secrets."],
["Tone","Fixes grammar and awkward phrasing (helps ESL users).","<b>Homogenization:</b> bland AI cliches ('delve into', 'testament to', 'beacon of innovation') erase personal voice."],
["Ethics","Helps structure genuine achievements.","<b>Credential fraud:</b> exaggerated or invented contributions fail at interview."]],[28,72,74])
d.h2("CPTFC prompt framework")
d.bl(["<b>C - Context:</b> domain, background, constraints, audience.","<b>P - Persona:</b> expert role, e.g. 'Act as a Senior Infrastructure Security Architect'.","<b>T - Task:</b> exact deliverable (e.g. a 3-paragraph executive memo).","<b>F - Format:</b> layout, headings, length, reading level.","<b>C - Constraints:</b> negative limits: no undefined jargon, no invented benchmarks, use only supplied data."])
d.box("<b>Human-in-the-Loop (HITL):</b> AI is a scaffold, not the author. You carry 100% responsibility for every word, number and claim. HITL = (1) zero-trust verification of facts, (2) scrub proprietary identifiers, (3) rewrite AI cliches in your own voice, (4) follow organizational AI policy.")
d.cmp("AI prompt for a resume bullet",
 ["Prompt: \"Write a resume bullet for an IT engineering student who worked on a web project.\"","Output: \"Spearheaded the revolutionary development of an enterprise-grade, world-class full-stack web application utilizing cutting-edge deep learning, achieving 99.9% customer satisfaction and driving millions of dollars in revenue.\""],
 ["Prompt: Context: B.Tech Sem I student applying for a web dev internship. Task: 2-line bullet for 'Campus Bus Tracker'. Stack: React, Node.js, MongoDB. Outcome: 450 students daily, ~30% shorter waiting queries. Format: Google XYZ. Constraints: no buzzwords, no exaggeration.","Polished output: \"Developed and deployed 'Campus Bus Tracker' using React, Node.js and MongoDB, enabling 450+ daily students to track shuttles in real time and cutting transit inquiry wait times by 30%.\""],
 "no constraints or metrics in the prompt; output has hype and fabricated revenue figures, which recruiters spot at once.",
 "rich context, real stack, verified metrics, anti-hype constraints; output is factual and ATS-friendly.")
d.q("EASY","What is an AI hallucination?","When a language model produces plausible-sounding but false content with high confidence, such as non-existent API parameters, fake legal clauses or fabricated statistics.")
d.q("EASY","Expand CPTFC.","Context, Persona, Task, Format, Constraints.")
d.q("MEDIUM","Why must engineers apply the Human-in-the-Loop principle when using AI for documentation?","Because AI can hallucinate, leak data and sound generic, while the engineer remains fully accountable for what is submitted. HITL requires verifying every fact, removing confidential identifiers, rewriting formulaic phrases and following organizational AI policy.")
d.q("MEDIUM","Discuss the main technical, ethical and legal risks of using public generative AI in corporate engineering communication.","Technical: hallucinated facts and over-trust of unchecked output. Ethical: homogenized, inauthentic voice and exaggerated or fabricated credentials (credential fraud). Legal / security: leaking proprietary code, patents or client data into public models, and breaching company AI governance rules.")
d.q("HARD","How can an engineer use AI responsibly to optimize a resume without producing a generic or fraudulent profile?","Give AI only verified facts (real stack, real metrics) using a CPTFC prompt with 'no exaggeration' constraints; use it for keyword alignment and verb choice, not to invent achievements; then fact-check each line, rewrite cliches in your own words and be ready to explain every bullet in an interview.")

d.box("<b>HIGH-PROBABILITY EXAM TOPICS (from the guide):</b><br/>- Discuss the primary technical, ethical, and legal risks of using consumer Generative AI tools (e.g. ChatGPT) in corporate engineering communication.<br/>- What is 'algorithmic hallucination'? Explain why technical engineers must enforce the Human-in-the-Loop (HITL) principle when drafting technical documentation.<br/>- How can engineers leverage AI responsibly for resume optimization without violating corporate integrity or producing generic profiles?","#FFF6D6","#B8860B")
d.h1("4. Resume Writing and Cover Letter")
d.p("A resume is a marketing document meant to earn an interview within a <b>6-10 second scan</b>. Over 75% of engineering resumes are first filtered by an <b>Applicant Tracking System (ATS)</b>.")
d.h2("Structure of an engineering resume")
d.bl(["<b>Header:</b> name (bold, 16-18 pt), mobile, professional email, LinkedIn, GitHub, portfolio. Omit photo, street address, date of birth, marital status.",
"<b>Professional summary / objective:</b> 2-3 sentences on skills and verified achievements.",
"<b>Technical skills:</b> grouped (Languages, Web/Frameworks, Tools/DevOps, Databases/Cloud). No subjective rating bars ('Python: 4/5 stars'): ATS cannot parse them.",
"<b>Education:</b> reverse-chronological: degree, department, university, expected year, CGPA, Class XII %.",
"<b>Projects:</b> the centerpiece for freshers. Title, tech stack, core function, 2-3 impact bullets using the <b>Google XYZ formula</b> (Accomplished X, measured by Y, by doing Z).",
"<b>Experience, certifications, leadership:</b> internships, open source, hackathons, publications, club roles (IEEE, ACM, Coding Club)."])
d.h2("Resume types")
d.table([["Type","Description","Use"],
["Reverse-chronological","Most recent first; shows current academic strength and trajectory.","Gold standard for campus placements."],
["Functional (skill-based)","Organized by skill clusters, not timeline.","Discouraged for freshers; looks like hiding gaps."],
["Hybrid / combination","Skills matrix on top, reverse-chronological log below.","Good for mixed profiles."]],[38,86,50])
d.cmp("Resume bullets (XYZ formula)",
 ["Worked on a machine learning project for predicting housing prices.","Responsible for front-end bug fixing and website maintenance.","Helped team with database queries and backend stuff."],
 ["Engineered a housing price regression model using Python, Scikit-Learn and XGBoost, achieving 94.2% accuracy across 50,000 records.","Refactored legacy React frontend, cutting initial render latency by 38% and removing 14 UI bottlenecks.","Optimized PostgreSQL indexing and connection pooling, cutting database latency by 45% at 2,500 requests/second."],
 "weak passive verbs (worked on, responsible for, helped), no stack, no numbers, no proof of competence.",
 "strong action verbs, named technologies, quantified scale and impact.")
d.h2("Cover letter architecture")
d.bl(["<b>Paragraph 1 - Hook and purpose:</b> role applied for, how you found it, why the company's work resonates.","<b>Paragraph 2 - Value and evidence:</b> link 1-2 projects directly to the job requirements; show you researched their tech stack.","<b>Paragraph 3 - Call-to-action close:</b> restate enthusiasm, request an interview, mention the resume, thank them."])
d.h2("Exemplary cover letter: Graduate Engineer Trainee (GET) application")
d.box("Avyey Thaker | Ahmedabad, Gujarat | Email: vvv@adaniuni.ac.in | Mobile: +91 2222222222 | GitHub: github.com/abc<br/>November 24, 2026<br/><br/>Hiring Committee, Technical Talent Acquisition<br/>Adani Ports and Special Economic Zone Ltd. (APSEZ)<br/>Infrastructure Technology Division<br/>Ahmedabad, Gujarat<br/><br/>Dear Hiring Committee,<br/><br/><b>[Paragraph 1: hook]</b> I am writing to express my strong enthusiasm for the Graduate Engineer Trainee (GET - Automation & Systems) position within Adani Ports' Digital Infrastructure division. Having followed APSEZ's automated container terminal initiatives at Mundra, I am eager to apply my foundational skills in distributed systems, real-time telemetry processing, and embedded IoT architectures to your smart port logistics operations.<br/><br/><b>[Paragraph 2: value and evidence]</b> During my B.Tech studies in Information Technology at Adani University, I have focused on high-throughput sensor data ingestion. In my recent capstone project, 'Automated Port Yard Equipment Telemetry Tracker,' I architected an IoT telemetry pipeline utilizing Node.js, MQTT protocol, and PostgreSQL, which ingested mock sensor feeds from 100 industrial logistics units simultaneously while maintaining data packet loss below 0.1%. Furthermore, my training in automated CI/CD deployment pipelines and containerization using Docker directly complements your team's current transition toward cloud-native microservices for predictive equipment maintenance.<br/><br/><b>[Paragraph 3: close]</b> I welcome the opportunity to discuss how my technical discipline, analytical problem-solving, and dedication to infrastructure excellence can contribute to APSEZ's automation milestones. Thank you for your time, consideration, and leadership in global trade infrastructure.<br/><br/>Sincerely,<br/>Avyey Thaker")
d.q("EASY","What is an ATS?","An Applicant Tracking System: software that automatically parses and filters resumes by keywords and format before a human sees them. Over 75% of engineering resumes are screened this way.")
d.q("EASY","State the Google XYZ formula.","'Accomplished X, as measured by Y, by doing Z': an achievement, its measurable result, and the method used.")
d.q("MEDIUM","Why is the reverse-chronological resume preferred for campus placements, and why is the functional resume discouraged?","Reverse-chronological shows the latest academics and projects first so recruiters judge technical trajectory quickly. A functional resume groups skills without dates and is suspected of hiding gaps or lack of experience.")
d.q("MEDIUM","What should and should not appear in the resume header?","Include: name, mobile, professional email, LinkedIn, GitHub, portfolio. Omit photo, physical address, date of birth and marital status, as they confuse ATS parsers and conflict with anti-bias hiring norms.")
d.q("HARD","Convert to an XYZ bullet: 'Helped with a library management system.' (Facts: Python/Flask/SQLite, 300 books, search time 6 s to 1 s.)","'Built a library management system with Python, Flask and SQLite cataloguing 300+ books, cutting search time from 6 s to 1 s.' It starts with a strong verb, names the stack, and quantifies scale (X) and measurable improvement (Y) through the method used (Z).")
d.q("HARD","Describe the three-paragraph structure of a cover letter and what each achieves.","P1 hook: names the role, source of the opening and why the company's mission appeals. P2 value: ties one or two projects to the job's requirements with evidence of company research. P3 close: reaffirms enthusiasm, asks for an interview, points to the resume and thanks the reader. Together they show fit, proof and a clear next step.")

d.h1("5. Unit 3 Supplement: Reports, Memos, Notices and Minutes")
d.box("<b>Note:</b> the syllabus lists these topics, but the study guide and slides do not cover them. This section is written from standard business-communication practice (see Lesikar & Flatley; Raman & Sharma). If your professor taught a specific layout, follow that.","#FFF6D6","#B8860B")
d.h2("5.1 Technical report writing basics")
d.p("A technical report is a formal, objective document that presents the facts, analysis and conclusions of a technical investigation, project or experiment for a specific reader who must act on it.")
d.bl(["<b>Qualities:</b> accuracy, objectivity (facts, not opinions), clarity and conciseness, logical organization, impersonal tone, correct referencing.",
"<b>Types:</b> informational (progress / status), analytical (feasibility, evaluation), recommendation reports; also lab, project, and incident reports."])
d.table([["Section","Content"],
["Title page","Title, author(s), roll no. / designation, institution, date, submitted to."],
["Abstract / executive summary","150-250 words: purpose, method, main findings, conclusion. Written last, read first."],
["Table of contents / list of figures","Headings with page numbers (long reports)."],
["Introduction","Background, problem statement, objectives, scope and limitations."],
["Methodology","How the work was done: tools, procedure, data sources, so it can be repeated."],
["Results / findings","Data in tables, graphs and figures with captions, stated objectively."],
["Discussion / analysis","What the results mean, comparison with expectations, sources of error."],
["Conclusion","Direct answers to the objectives; no new data."],
["Recommendations","Specific, actionable next steps (who, what, by when)."],
["References","Cited sources in one consistent style (IEEE / APA)."],
["Appendices","Raw data, code, calculations, questionnaires."]],[48,126])
d.p("<b>Process:</b> plan (purpose, reader) -> collect data -> outline -> draft -> revise for clarity and style -> proofread -> format. Use numbered headings, numbered figures / tables, passive voice only where the process matters, and a formal, third-person tone.")
d.h2("Responsible AI use for reports")
d.p("AI can outline, summarize raw findings and polish grammar, but you must verify every figure, never paste confidential project data into public tools, cite real sources only (AI invents citations), and disclose AI assistance where policy requires. Apply the same HITL and CPTFC rules as for emails.")
d.h2("5.2 Memo (memorandum)")
d.p("A memo is a short, internal document circulated within an organization for announcements, instructions, requests or policy. It is brief (usually one page), direct, and has no salutation or signature (initials beside the sender's name are optional).")
d.box("<b>Format</b><br/>[ORGANIZATION NAME / LETTERHEAD] &nbsp; <b>MEMORANDUM</b><br/><b>TO:</b> All B.Tech Sem I Students &nbsp;|&nbsp; <b>FROM:</b> Course Coordinator, Professional Communication<br/><b>DATE:</b> 24 November 2026 &nbsp;|&nbsp; <b>SUBJECT:</b> Rescheduling of Lab Continuous Evaluation<br/>----------------------------------------------------------<br/><b>Opening (purpose / main point):</b> The lab evaluation scheduled for 26 November is moved to 28 November.<br/><b>Body (details, reason, action):</b> Venue and time unchanged (Lab 3, 10:00). Bring your lab workbook. Absentees must inform the coordinator in writing by 27 November.<br/><b>Closing:</b> Contact the coordinator for queries.<br/>Enclosure (if any): revised timetable")
d.bl(["Use the inverted pyramid: purpose first, details after.","One subject per memo; clear subject line; short paragraphs or bullets.","Neutral, courteous tone; use for internal circulation (a letter goes outside the organization)."])
d.h2("5.3 Notice")
d.p("A notice is a formal public announcement for a group (students, staff, residents) displayed on a board or circulated online. It must be short, complete and clear.")
d.box("<b>Format</b><br/><b>ADANI UNIVERSITY</b> (name of issuing body)<br/><b>NOTICE</b><br/>Date: 24 November 2026 &nbsp;&nbsp; Ref. No. (optional): FEST/PC/2026/14<br/><b>Title: Mock Group Discussion Session for B.Tech Sem I</b><br/>Body: A mock GD session will be held on Saturday, 29 November 2026 at 10:00 AM in Seminar Hall 2. Interested students must register with the Professional Communication faculty by 27 November, 5:00 PM. Participation is limited to 60 students on a first-come basis.<br/>Name: Prof. A. Jha<br/>Designation: Course Coordinator, FEST")
d.bl(["Elements: issuing organization, the word NOTICE, date, heading, body, writer's name and designation.","Include the 5 Ws (what, when, where, who, how to respond) and any deadline; keep it within about 50-80 words; use a box border on the board; impersonal tone; no salutation."])
d.h2("5.4 Meeting minutes")
d.p("Minutes are the official written record of what was discussed and decided at a meeting. They are factual, objective, in the past tense and circulated soon after the meeting. An <b>agenda</b> is the pre-circulated list of items; minutes follow it.")
d.box("<b>Format</b><br/><b>MINUTES OF THE MEETING of the Technical Fest Organizing Committee</b><br/>Date / Time / Venue: 24 Nov 2026, 3:00-3:45 PM, Room C-204<br/>Chair: Priya Shah &nbsp;|&nbsp; Minute-taker: Rahul Mehta<br/>Present: (names) &nbsp;|&nbsp; Absent with apology: (names)<br/><b>1. Call to order and approval of previous minutes:</b> Called to order at 3:00 PM; minutes of 17 Nov approved.<br/><b>2. Budget:</b> Estimated cost of Rs. 45,000 presented. Decision: sponsorship to be sought for 50%.<br/><b>3. Venue booking:</b> Auditorium to be booked for 12-13 Dec.<br/><b>Action items:</b> Sponsor letters - Aman - 28 Nov; Venue request - Neha - 26 Nov.<br/><b>Next meeting:</b> 1 Dec 2026, 3:00 PM. Meeting adjourned at 3:45 PM.<br/>Signed: Minute-taker / Chair")
d.bl(["Record decisions, responsibilities and deadlines, not word-for-word conversation.","Typical order: heading, attendance, approval of previous minutes, agenda items with decisions, action items (owner + deadline), next meeting, adjournment, signatures.","Write in the past tense, neutral language, numbered items, and send within 24-48 hours."])
d.h2("Comparison")
d.table([["Document","Audience","Length / tone","Key features"],
["Report","Specific readers who must decide or act","Long, formal, objective","Abstract, sections, data, conclusions, references"],
["Memo","Internal staff","One page, direct","TO / FROM / DATE / SUBJECT; no salutation or signature"],
["Notice","Group, public display","Very short, formal","Issuer, date, heading, body, name and designation"],
["Minutes","Meeting members, record","Concise, past tense","Attendance, decisions, action items, next meeting"]],[26,40,40,68])
d.q("EASY","List the main sections of a technical report.","Title page, abstract / executive summary, table of contents, introduction, methodology, results, discussion, conclusion, recommendations, references and appendices.")
d.q("EASY","What are the headings of a memo?","TO, FROM, DATE and SUBJECT, followed by the body. It has no salutation or formal signature.")
d.q("MEDIUM","Differentiate between a memo and a notice.","A memo is an internal, one-to-one or group message within an organization (TO/FROM/DATE/SUBJECT) for instructions, requests or information. A notice is a short public announcement to a wider group, displayed on a board or portal, with issuer, date, heading, body and writer's name and designation.")
d.q("MEDIUM","What is the difference between an agenda and minutes of a meeting? What should minutes contain?","The agenda is the list of items prepared before the meeting; minutes are the official record written after it. Minutes contain date, time, venue, attendees and absentees, items discussed with decisions taken, action items with owner and deadline, next meeting and adjournment time.")
d.q("MEDIUM","Why is an abstract written last but placed first in a report?","It summarizes purpose, method, findings and conclusion, so it can only be written once the work and conclusions are finished; it is placed first so busy readers get the key outcome without reading the whole report.")
d.q("HARD","Draft a notice announcing a mock group discussion on 29 November, 10 AM, Seminar Hall 2, registration by 27 November.","NOTICE | Adani University | Date: 24 Nov 2026 | Title: Mock Group Discussion Session | Body: A mock GD for B.Tech Sem I will be held on Saturday, 29 November 2026 at 10:00 AM in Seminar Hall 2. Students wishing to participate must register with the Professional Communication faculty by 27 November, 5:00 PM. | Name, designation. It includes issuer, date, heading, all 5 Ws and the deadline in a short, impersonal form.")
d.q("HARD","Write the action-items part of minutes and explain why it is the most useful part.","'Prepare sponsor letters - Aman - by 28 Nov; book auditorium - Neha - by 26 Nov.' Action items convert discussion into accountability by stating the task, the owner and the deadline, so progress can be checked at the next meeting.")
d.build()
