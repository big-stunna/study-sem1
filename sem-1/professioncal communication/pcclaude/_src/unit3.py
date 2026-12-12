from lib import *
d=Doc("../Unit3_Professional_Writing_Skills.pdf","UNIT 3: Professional Writing Skills",
 "Compiled study notes based on the Units 3, 4, 5 Exam Study Guide, expanded with examples and practice questions for exam preparation.",
 "Style & Structure · Email & Netiquette · Responsible AI Use · Resume & Cover Letter")
d.h1("1. Structure and Style of Professional Writing")
d.p("Professional and technical writing differs from academic essays or creative writing. Its aim is <b>operational utility</b>: busy readers (managers, clients, colleagues) must understand complex information quickly and decide without ambiguity.")
d.h2("Key principles of professional style")
d.bl(["<b>Reader-centric ('You' attitude):</b> write for the reader's needs, knowledge and time, not around 'I/We'.",
"<b>Inverted pyramid:</b> conclusion / recommendation / required action first, then evidence, method and background.",
"<b>Active voice:</b> passive is acceptable in scientific experiment reports ('The solution was heated to 100 C'), but professional engineering writing prefers active voice. It names the actor, is 20-30% shorter and fixes responsibility.",
"<b>Avoid nominalizations ('zombie nouns'):</b> a verb/adjective turned into an abstract noun, e.g. 'conduct an investigation' instead of 'investigate', 'perform an analysis of' instead of 'analyze'. They bloat text and hide the action.",
"<b>Readability and chunking:</b> aim for 15-20 words per sentence (comprehension falls from ~90% at 15 words to under 10% above 40 words). Use subheadings, bullets, bold lead-ins and whitespace."])
d.cmp("Nominalization and passive voice",
 ["\"An evaluation was carried out by the development team in relation to the new compression algorithm, and the arrival at a decision was made that the implementation of the system will result in the achievement of performance enhancements.\""],
 ["\"The development team evaluated the new compression algorithm and concluded that deploying it will increase data processing throughput by 28%.\""],
 "36 words, heavy nominalizations, hidden actor (passive), no numbers.",
 "20 words (44% shorter), strong active verbs, named actor, specific result.")
d.q("EASY","What is a nominalization ('zombie noun')? Give one example.","A verb or adjective unnecessarily converted into an abstract noun, which drains energy and adds words. Example: 'perform an analysis of' should be 'analyze'; 'conduct an investigation' should be 'investigate'.")
d.q("EASY","State the inverted pyramid principle.","Put the main conclusion, recommendation or required action in the opening paragraph, then follow with supporting evidence, methodology and background.")
d.q("MEDIUM","Why does professional engineering writing prefer active voice over passive voice? When is passive acceptable?","Active voice identifies who did what, shortens sentences by 20-30% and avoids ambiguity about technical responsibility. Passive is legitimate in formal scientific experiment reporting where the process matters more than the person, e.g. 'The solution was heated to 100 C'.")
d.q("HARD","Rewrite and justify: 'A decision was made by the team to carry out the replacement of the old server.'","'The team decided to replace the old server.' The passive and nominalized phrases ('a decision was made', 'carry out the replacement') are replaced with an active actor ('The team') and strong verbs ('decided', 'replace'). Word count drops from 16 to 8 and the actor is explicit.")

d.h1("2. Email Writing and Netiquette")
d.p("Email is the main <b>asynchronous</b> (not at the same time) medium of formal communication. It leaves a permanent audit trail, reflects your professionalism and builds institutional credibility.")
d.h2("Structure of a professional email")
d.bl(["<b>Descriptive subject line:</b> concrete, searchable, with action tags such as [Action Required] / [Approval Needed]. Never blank or one word ('Hi', 'Issue', 'Query').",
"<b>Professional salutation:</b> honorific + surname ('Dear Dr. Pujara,'). Avoid 'Hey guys', 'Respected Sir', 'To Whom It May Concern'.",
"<b>Direct purpose statement (hook):</b> first line states why you are writing, e.g. 'I am writing to formally request a two-week extension...'.",
"<b>Scannable body:</b> 2-3 sentence paragraphs, bold lead-ins, bullets or tables for multiple items.",
"<b>Call-to-action and deadline:</b> who must do what, by when, through which channel. 'Let me know what you think' causes paralysis.",
"<b>Sign-off and signature block:</b> 'Sincerely,' / 'Best regards,' + full name, designation, department, institution, phone, location."])
d.h2("Netiquette rules")
d.table([["Rule","Detail"],
["To vs CC vs BCC","<b>To</b> = people who must act; <b>CC</b> = information only; <b>BCC</b> = large lists to protect privacy and avoid Reply-All storms. Never use BCC to secretly watch colleagues."],
["Reply All hazard","Use only if everyone on the thread needs your reply. 'Thanks!' / 'Noted' to all clutters inboxes."],
["Turnaround and holding email","Acknowledge within 24-48 hours on working days. If a full answer needs time, send a holding note with a date: 'I will provide a complete report by Thursday, 3:00 PM IST.'"],
["24-hour cooling-off","Never send an email while angry. Emails are permanent, forwardable and legally admissible. Draft, wait 24 h, re-read."],
["Attachments","Mention them in the body, use clear file names (Project_Alpha_Architecture_v1.2.pdf, not document(1).pdf), keep under 10 MB or share a secure cloud link."]],[42,132])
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
["Tone","Fixes grammar and awkward phrasing (helps ESL users).","<b>Homogenization:</b> bland AI cliches ('delve into', 'testament to') erase personal voice."],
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

d.h1("4. Resume Writing and Cover Letter")
d.p("A resume is a marketing document meant to earn an interview within a <b>6-10 second scan</b>. Over 75% of engineering resumes are first filtered by an <b>Applicant Tracking System (ATS)</b>.")
d.h2("Structure of an engineering resume")
d.bl(["<b>Header:</b> name (bold, 16-18 pt), mobile, professional email, LinkedIn, GitHub, portfolio. Omit photo, street address, date of birth, marital status.",
"<b>Professional summary / objective:</b> 2-3 sentences on skills and verified achievements.",
"<b>Technical skills:</b> grouped (Languages, Web/Frameworks, Tools/DevOps, Databases/Cloud). No star or bar ratings: ATS cannot parse them.",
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
d.box("<b>Sample (shortened):</b> 'Dear Hiring Committee, I am writing to express my strong enthusiasm for the Graduate Engineer Trainee (Automation and Systems) position at Adani Ports... In my capstone project, an IoT telemetry pipeline using Node.js, MQTT and PostgreSQL, I ingested mock feeds from 100 logistics units with under 0.1% packet loss... I welcome the opportunity to discuss how my technical discipline and analytical problem-solving can contribute to your automation milestones. Sincerely, Avyey Thaker'")
d.q("EASY","What is an ATS?","An Applicant Tracking System: software that automatically parses and filters resumes by keywords and format before a human sees them. Over 75% of engineering resumes are screened this way.")
d.q("EASY","State the Google XYZ formula.","'Accomplished X, as measured by Y, by doing Z': an achievement, its measurable result, and the method used.")
d.q("MEDIUM","Why is the reverse-chronological resume preferred for campus placements, and why is the functional resume discouraged?","Reverse-chronological shows the latest academics and projects first so recruiters judge technical trajectory quickly. A functional resume groups skills without dates and is suspected of hiding gaps or lack of experience.")
d.q("MEDIUM","What should and should not appear in the resume header?","Include: name, mobile, professional email, LinkedIn, GitHub, portfolio. Omit photo, physical address, date of birth and marital status, as they confuse ATS parsers and conflict with anti-bias hiring norms.")
d.q("HARD","Convert to an XYZ bullet: 'Helped with a library management system.' (Facts: Python/Flask/SQLite, 300 books, search time 6 s to 1 s.)","'Built a library management system with Python, Flask and SQLite cataloguing 300+ books, cutting search time from 6 s to 1 s.' It starts with a strong verb, names the stack, and quantifies scale (X) and measurable improvement (Y) through the method used (Z).")
d.q("HARD","Describe the three-paragraph structure of a cover letter and what each achieves.","P1 hook: names the role, source of the opening and why the company's mission appeals. P2 value: ties one or two projects to the job's requirements with evidence of company research. P3 close: reaffirms enthusiasm, asks for an interview, points to the resume and thanks the reader. Together they show fit, proof and a clear next step.")
d.build()
