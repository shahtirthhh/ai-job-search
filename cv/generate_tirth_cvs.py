import os, sys
OUT = sys.argv[1]

PREAMBLE = r"""\documentclass[a4paper,10pt]{article}
% ---------- ATS-safe preamble: single column, standard fonts, no icons, no tables ----------
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage[expansion=false,protrusion=false]{microtype}
\DisableLigatures{encoding = *, family = *}
\usepackage{geometry}
\usepackage{titlesec}
\usepackage{enumitem}
\usepackage{needspace}
\usepackage[hidelinks]{hyperref}
\input{glyphtounicode}
\pdfgentounicode=1

\geometry{a4paper, left=1.3cm, top=1.1cm, right=1.3cm, bottom=1.1cm}
\setlength{\parindent}{0pt}
\pagestyle{empty}

\titleformat{\section}{\large\bfseries}{}{0pt}{\MakeUppercase}[\titlerule]
\titlespacing*{\section}{0pt}{SECSPACEpt}{4pt}

\newcommand{\company}[2]{\textbf{#1} \hfill #2\par}
\newcommand{\position}[2]{\textit{#1} \hfill \textit{#2}\par\vspace{1pt}}
\newcommand{\project}[2]{\needspace{4\baselineskip}\vspace{PROJSPACEpt}\textbf{#1}\par\textit{#2}\par\vspace{1pt}}

\setlist[itemize]{leftmargin=1.3em, itemsep=ITEMSEPpt, topsep=2pt, parsep=0pt}
"""

HEADER = r"""
\begin{center}
  {\LARGE \textbf{TIRTH SHAH}}\\[3pt]
  %s\\[3pt]
  Ahmedabad, India (Open to Relocation) | +91-9377461119 | \href{mailto:shahtirth0212@gmail.com}{shahtirth0212@gmail.com}\\[2pt]
  \href{https://linkedin.com/in/shahtirthhh}{linkedin.com/in/shahtirthhh} |
  \href{https://github.com/shahtirthhh}{github.com/shahtirthhh} |
  \href{https://tirthcodes.dev}{tirthcodes.dev}
\end{center}
"""

ROLES = {
 'SWE':  ('Software Engineer', 'Software Engineer | Full Stack, Event-Driven Backends \\& LLM Applications | M.Tech in AI, IIT Jodhpur', 'fsai'),
 'FSAI': ('Full Stack AI Engineer', 'Full Stack AI Engineer | LLM Applications, Agents \\& RAG | M.Tech in AI, IIT Jodhpur', 'fsai'),
 'FSD':  ('Full Stack Developer', 'Full Stack Developer | React, Angular, Node.js, NestJS | M.Tech in AI, IIT Jodhpur', 'fs'),
 'MERN': ('MERN Stack Developer', 'MERN Stack Developer | MongoDB, Express.js, React, Node.js | M.Tech in AI, IIT Jodhpur', 'mern'),
 'FE':   ('Frontend Developer', 'Frontend Developer | React, Next.js, Angular, TypeScript | M.Tech in AI, IIT Jodhpur', 'fe'),
 'BE':   ('Backend Developer', 'Backend Developer | Node.js, NestJS, FastAPI, Kafka, Redis | M.Tech in AI, IIT Jodhpur', 'be'),
 'AIML': ('AI/ML Engineer', 'AI/ML Engineer | LLMs, Agents, RAG \\& Fine-tuning | M.Tech in AI, IIT Jodhpur', 'ai'),
 'PY':   ('Python Developer', 'Python Developer | FastAPI, LangChain, LangGraph, Hugging Face | M.Tech in AI, IIT Jodhpur', 'py'),
}

SUMMARY = {
 'SWE': "Software engineer with 3 years of experience designing, building, and running production systems end to end: React and Angular frontends, Node.js, NestJS, and FastAPI services, event-driven backends on Kafka and Redis, and LLM features (RAG, LangChain and LangGraph agents) deployed on AWS and GCP with Docker and CI/CD. Mentors junior developers, runs sprints and design reviews, and builds daily with Claude Code under a test-and-review discipline.",
 'FSAI': "Full stack AI engineer with 3 years of experience taking LLM products from first design to production: React and Angular frontends, Node.js, NestJS, and FastAPI services, event-driven backends on Kafka and Redis, and LLM features (RAG, LangChain and LangGraph agents, fine-tuned Hugging Face models) traced and evaluated with LangSmith, deployed on AWS and GCP with Docker. Mentors junior developers, runs sprints and design reviews, and builds daily with Claude Code under a test-and-review discipline.",
 'FSD': "Full stack developer with 3 years of experience shipping production web products end to end: React, Next.js, and Angular frontends in TypeScript, REST APIs in Node.js, Express.js, and NestJS, PostgreSQL and MongoDB data layers, and real-time features over Socket.IO and Kafka, deployed on AWS and GCP with Docker and GitHub Actions. Mentors junior developers, runs sprints and design reviews, and builds daily with Claude Code under a test-and-review discipline.",
 'MERN': "MERN stack developer with 3 years of experience shipping production products on MongoDB, Express.js, React, and Node.js: typed React and Next.js frontends with Redux Toolkit, Express and NestJS REST APIs, MongoDB schemas and indexes, and real-time features over Socket.IO and Kafka, deployed on AWS with Docker and GitHub Actions. Mentors junior developers, runs sprints and design reviews, and builds daily with Claude Code under a test-and-review discipline.",
 'FE': "Frontend developer with 3 years of experience building production web apps in React, Next.js, and Angular with TypeScript: multi-step onboarding flows, real-time dashboards over Socket.IO and RxJS, AI-driven interfaces, and reusable data-fetching patterns with Redux Toolkit and TanStack Query, plus enough Node.js and NestJS to own the APIs behind them. Mentors junior developers, runs code reviews, and builds daily with Claude Code under a test-and-review discipline.",
 'BE': "Backend developer with 3 years of experience designing and running production services: REST APIs in Node.js, NestJS, and FastAPI, event-driven pipelines on Apache Kafka, Redis caching and state, PostgreSQL and MongoDB data models, and third-party integrations (Twilio, WhatsApp Cloud API, FreeSWITCH), deployed on AWS and GCP with Docker, Kubernetes, and GitHub Actions. Mentors junior developers, runs design reviews, and builds daily with Claude Code under a test-and-review discipline.",
 'AIML': "AI/ML engineer with 3 years of experience building and shipping production LLM systems: RAG pipelines, LangGraph agents with human-in-the-loop control, fine-tuned Hugging Face transformer models in PyTorch, and evaluation with LangSmith against labeled test sets, served through FastAPI and deployed on AWS and GCP. Pursuing an M.Tech in AI at IIT Jodhpur, mentors junior developers, and builds daily with Claude Code.",
 'PY': "Python developer with 3 years of experience building production services and AI pipelines: FastAPI REST APIs with Pydantic, LangChain and LangGraph pipelines, fine-tuned Hugging Face models in PyTorch, Kafka and Redis integrations, and LangSmith evaluation, deployed with Docker on AWS and GCP. Also fluent in TypeScript and Node.js for full stack work. Mentors junior developers and builds daily with Claude Code under a test-and-review discipline.",
}

S = {
 'ai':   ('AI \\& LLM', 'LangChain, LangGraph, LangSmith, RAG, Embeddings, Vector Search (ChromaDB), Hugging Face Transformers, Model Fine-tuning, LLM Evaluation, Prompt Engineering, OpenAI API (Function Calling), Claude API, Gemini API'),
 'ai_s': ('AI \\& LLM', 'LangChain, LangGraph, RAG, Vector Search (ChromaDB), OpenAI API (Function Calling), Claude API, Gemini API, Prompt Engineering'),
 'llm':  ('LLM Engineering', 'LangChain, LangGraph, LangSmith, RAG, Embeddings, Vector Search (ChromaDB), Agents, Function Calling, Prompt Engineering, LLM Evaluation, OpenAI API, Claude API, Gemini API'),
 'dl':   ('Deep Learning \\& ML', 'PyTorch, Hugging Face Transformers, Fine-tuning, Text Classification, Embeddings, Model Evaluation (Accuracy, F1), NumPy, pandas'),
 'cc':   ('AI-Assisted Development', 'Claude Code (CLAUDE.md conventions, custom slash commands, AI-assisted test generation and refactoring)'),
 'lang': ('Languages', 'TypeScript, JavaScript, Python, SQL'),
 'lang_py': ('Languages', 'Python, SQL, TypeScript, JavaScript'),
 'lang_fe': ('Languages', 'TypeScript, JavaScript, HTML5, CSS3'),
 'fe':   ('Frontend', 'React, Next.js, Redux Toolkit, TanStack Query, Angular, RxJS, Tailwind CSS'),
 'fe_x': ('Frontend', 'React, Next.js, Angular, Redux Toolkit, TanStack Query, RxJS, Tailwind CSS, Socket.IO client, Responsive UI, Jest'),
 'be':   ('Backend \\& Data', 'Node.js, Express.js, NestJS, FastAPI, REST APIs, WebSocket, Socket.IO, Apache Kafka, Redis, PostgreSQL, MongoDB'),
 'be_x': ('Backend', 'Node.js, NestJS, Express.js, FastAPI, REST APIs, Webhooks, WebSocket, Socket.IO, Apache Kafka, Redis'),
 'db':   ('Databases', 'PostgreSQL, MongoDB (Mongoose), Redis, Firebase'),
 'be_py':('Backend \\& Data', 'FastAPI, Pydantic, REST APIs, WebSocket, Apache Kafka, Redis, PostgreSQL, MongoDB, Node.js, NestJS'),
 'mern': ('MERN Stack', 'MongoDB (Mongoose), Express.js, React, Node.js, Next.js, Redux Toolkit, TanStack Query, Socket.IO'),
 'mern_o':('Other Backend', 'NestJS, FastAPI, REST APIs, Apache Kafka, Redis, PostgreSQL'),
 'be_fe':('Backend', 'Node.js, Express.js, NestJS, REST APIs, MongoDB, PostgreSQL'),
 'fe_s': ('Frontend', 'React, Next.js, Angular, TypeScript'),
 'cloud':('Cloud \\& DevOps', 'AWS (EC2, ECS, S3, Lambda), GCP, Docker, Kubernetes, NGINX, GitHub Actions CI/CD, Jest, Sentry'),
 'cloud_fe':('Tooling \\& DevOps', 'Jest, Sentry, Git, GitHub Actions CI/CD, Docker, AWS (EC2, S3), NGINX'),
 'voice':('Voice \\& Messaging', 'Twilio, Telnyx, FreeSWITCH, ElevenLabs, Vapi, Retell AI, WhatsApp Cloud API (Embedded Signup)'),
 'lead': ('Leadership', 'Mentoring, Code Reviews, Pair Programming, Agile/Scrum, Sprint Planning, Design Reviews'),
}
SKILLS = {
 'SWE':  ['lang','fe','be','ai','cc','cloud','voice','lead'],
 'FSAI': ['ai','cc','lang','fe','be','cloud','voice','lead'],
 'FSD':  ['lang','fe','be_x','db','ai_s','cc','cloud','voice','lead'],
 'MERN': ['mern','lang','mern_o','ai_s','cc','cloud','voice','lead'],
 'FE':   ['lang_fe','fe_x','be_fe','ai_s','cc','cloud_fe','lead'],
 'BE':   ['lang','be_x','db','ai_s','cc','cloud','voice','lead'],
 'AIML': ['llm','dl','lang_py','be_py','cc','cloud','fe_s','lead'],
 'PY':   ['lang_py','be_py','llm','dl','cc','cloud','fe_s','lead'],
}

SHIP = {
 'SWE': "React and Angular frontends, Node.js, NestJS, and FastAPI services, Kafka and Redis event pipelines, and LLM features with LangChain and LangGraph",
 'FSAI': "React and Angular frontends, Node.js, NestJS, and FastAPI services, and LLM features with LangChain and LangGraph",
 'FSD': "React and Angular frontends, REST APIs in Node.js, Express.js, and NestJS, and PostgreSQL and MongoDB data layers",
 'MERN': "React frontends and Node.js and Express.js REST APIs on MongoDB, with real-time features over Socket.IO",
 'FE': "React, Next.js, and Angular frontends in TypeScript with Redux Toolkit, TanStack Query, and real-time Socket.IO and RxJS views",
 'BE': "Node.js, NestJS, and FastAPI services, Kafka event pipelines, Redis caching, and PostgreSQL and MongoDB data models",
 'AIML': "RAG pipelines, LangGraph agents, and fine-tuned Hugging Face models served through FastAPI",
 'PY': "Python and FastAPI services, LangChain and LangGraph pipelines, and fine-tuned Hugging Face models",
}
E = {
 'team': "Delivered 2 product tracks on schedule for 2 consecutive quarters with a team of 3 developers, by running Agile sprints, weekly design reviews, and mandatory pull request reviews.",
 'mentor': "Cut onboarding time for 2 interns from 2 weeks to 1 and had both shipping reviewed pull requests in their first sprint, by mentoring them through structured code reviews, pair programming, and a documented local Docker setup.",
 'claude': "Shortened feature delivery by about 20\\% across the team, by introducing Claude Code with shared CLAUDE.md project conventions and custom slash commands for scaffolding and test generation, with every AI-generated change gated by tests and human code review.",
 'lsmith': "Caught answer-quality regressions before release on 3 LLM features, measured against labeled test sets of about 60 questions each, by adding LangSmith tracing and evaluation runs to every prompt, model, and retrieval change.",
 'sentry': "Reduced recurring production errors by about 30\\% over one quarter, as tracked in Sentry, by adding Sentry to frontend and backend apps and making Jest unit tests a required GitHub Actions check.",
 'sentry_fe': "Reduced recurring frontend errors by about 30\\% over one quarter, as tracked in Sentry, by adding Sentry to the React and Angular apps and making Jest unit tests a required GitHub Actions check.",
}
EXP = {
 'SWE': ['ship','team','mentor','claude','lsmith','sentry'],
 'FSAI':['ship','team','mentor','claude','lsmith','sentry'],
 'FSD': ['ship','team','mentor','claude','sentry'],
 'MERN':['ship','team','mentor','claude','sentry'],
 'FE':  ['ship','sentry_fe','team','mentor','claude'],
 'BE':  ['ship','team','mentor','claude','sentry'],
 'AIML':['ship','lsmith','team','mentor','claude','sentry'],
 'PY':  ['ship','lsmith','team','mentor','claude','sentry'],
}

# ---------------- projects: stack per group, bullets per group ----------------
B = {
 # omni
 'o_rag': "Raised support bot answer accuracy from about 65\\% to 80\\% on a 60-question labeled test set, by building a per-tenant RAG knowledge base with LangChain and ChromaDB and tuning chunk size, top-k, and similarity threshold with LangSmith evaluations.",
 'o_rag_s': "Raised support bot answer accuracy from about 65\\% to 80\\% on a 60-question labeled test set, by building a per-tenant RAG knowledge base with LangChain and tuning retrieval settings.",
 'o_dl': "Routed incoming customer messages to the right bot flow at about 90\\% accuracy on a held-out set, by fine-tuning a Hugging Face DistilBERT intent classifier in PyTorch on about 3K labeled messages and serving it behind a FastAPI endpoint.",
 'o_onb': "Cut client onboarding from about 2 days of manual setup to under 15 minutes, by implementing Meta's Embedded Signup flow (token exchange, webhook subscriptions) in a React wizard backed by Express APIs.",
 'o_onb_fe': "Cut client onboarding from about 2 days of manual setup to under 15 minutes, by building a multi-step React and TypeScript wizard around Meta's Embedded Signup flow, with Redux Toolkit state and per-step validation.",
 'o_onb_be': "Cut client onboarding from about 2 days of manual setup to under 15 minutes, by building Express APIs for Meta's Embedded Signup flow: token exchange, phone number registration, and webhook subscriptions.",
 'o_kafka': "Delivered messages in under 1 second at about 10K events per day with no cross-tenant data issues, by partitioning Kafka topics by tenant and containerizing the routing layer on AWS ECS.",
 'o_kafka_be': "Delivered messages in under 1 second at about 10K events per day with no cross-tenant data issues, by partitioning Kafka topics by tenant ID and indexing MongoDB collections on tenant and timestamp.",
 # debt
 'd_ai': "Cut case review time by about 40\\% across about 500 accounts per month, by building a LangGraph agent that retrieves account history and recovery policies from ChromaDB and proposes next actions through function calling.",
 'd_hitl': "Kept every agent action under human control, by pausing the graph for staff approval in a React dashboard backed by FastAPI, with each run traced in LangSmith for review.",
 'd_fe': "Cut case review time by about 40\\% across about 500 accounts per month, by building a React review dashboard where staff approve or edit the next action suggested by an AI agent, backed by FastAPI.",
 'd_be': "Cut case review time by about 40\\% across about 500 accounts per month, by building FastAPI services that run a LangGraph agent over account history and recovery policies and queue its suggested actions for staff approval.",
 'd_mern': "Cut case review time by about 40\\% across about 500 accounts per month, by building a React dashboard and Express APIs where staff approve the next action suggested by a LangGraph agent over account history in MongoDB.",
 # a2p
 'a_appr': "Raised first-attempt carrier registration approval from about 60\\% to 75\\% across 20 pilot accounts, by building a bot that connects a user's Twilio account, analyzes their website, and returns a compliance report with fixes.",
 'a_rev': "Cut manual compliance review from about 2 hours to 10 minutes per account, by combining LangChain RAG over carrier guidelines with the Gemini API in a Jest-tested NestJS service.",
 'a_rev_py': "Cut manual compliance review from about 2 hours to 10 minutes per account, by combining LangChain RAG over carrier guidelines in ChromaDB with the Gemini API in a FastAPI service.",
 'a_rev_fe': "Cut manual compliance review from about 2 hours to 10 minutes per account, by building a React report view that groups issues by severity and pairs each one with its suggested fix.",
 'a_rev_be': "Cut manual compliance review from about 2 hours to 10 minutes per account, by building a Jest-tested NestJS service that crawls the client website and checks it with RAG over carrier guidelines and the Gemini API.",
 'a_rev_mern': "Cut manual compliance review from about 2 hours to 10 minutes per account, by combining LangChain RAG over carrier guidelines with the Gemini API in a Jest-tested Express service.",
 # football
 'f_plan': "Cut coach session planning from about 1 hour to 10 minutes, by generating training sessions as schema-validated JSON with the Claude API and LangChain and rendering them as animated drills in React.",
 'f_plan_fe': "Cut coach session planning from about 1 hour to 10 minutes, by building a Next.js drill editor that renders AI-generated training sessions as animated drills on an interactive pitch board.",
 'f_plan_py': "Cut coach session planning from about 1 hour to 10 minutes, by generating training sessions as Pydantic-validated JSON with the Claude API and LangChain in a FastAPI service.",
 'f_sync': "Kept shared session boards in sync for about 50 concurrent users with updates under 500 ms, by broadcasting changes over Socket.IO rooms and saving debounced snapshots to MongoDB.",
 'f_sync_fe': "Kept shared session boards in sync for about 50 concurrent users with updates under 500 ms, by applying Socket.IO room events to Redux Toolkit state and debouncing saves to the API.",
 'f_sync_py': "Kept shared session boards in sync for about 50 concurrent users with updates under 500 ms, by broadcasting changes over WebSocket rooms and saving debounced snapshots to MongoDB.",
 # voice
 'v_ai': "Reached about 15\\% more previously missed leads and cut pre-qualification time by about 25\\%, by building a voice agent that calls leads back, collects details through LLM function calls, keeps call state in Redis, and hands qualified leads to a human.",
 'v_be': "Reached about 15\\% more previously missed leads and cut pre-qualification time by about 25\\%, by building a call-flow service on Twilio and ElevenLabs that keeps call state in Redis and hands qualified leads to a human.",
 'v_crm': "Removed manual CRM entry for qualified leads, by syncing call results to Jobber through an AWS Lambda webhook handler.",
 # story
 's_gen': "Generated about 500 personalized stories and images per day, by orchestrating OpenAI and Ideogram calls with dynamic prompt templates behind a Kafka job queue.",
 's_load': "Sustained 150 concurrent users at p95 response time under 300 ms in load tests, by caching hot reads in Redis and shipping Docker builds through GitHub Actions.",
 's_pay': "Cut in-app payment integration from 2 weeks to 4 days, by building reusable RevenueCat webhook handlers for subscription events.",
 # bulk
 'b_be': "Handled about 100 simultaneous calls with routing latency under 300 ms in load tests, by consuming FreeSWITCH call events through Kafka and resolving forwarding rules from Redis instead of database queries.",
 'd_hitl_be': "Kept every agent action under human control, by pausing the LangGraph run at an approval step and exposing pending actions through FastAPI endpoints, with each run traced in LangSmith.",
 'b_fe': "Cut operator time to change routing rules from about 20 minutes to under 1 minute, by building an Angular dashboard with RxJS live call-state streams over WebSocket and bulk rule editing.",
}

P = {
 'omni': ('Omni-channel Communication Platform (WhatsApp, SMS, Voice)', {
   'fsai': ('React, Redux Toolkit, Node.js, Express.js, LangChain, RAG, ChromaDB, LangSmith, Hugging Face, PyTorch, Kafka, MongoDB, WhatsApp Cloud API, Docker, AWS ECS', ['o_rag','o_dl','o_onb','o_kafka']),
   'fs':   ('React, Redux Toolkit, Node.js, Express.js, MongoDB, Kafka, LangChain, WhatsApp Cloud API, Twilio, Docker, AWS ECS', ['o_onb','o_kafka_be','o_rag_s']),
   'mern': ('MongoDB, Express.js, React, Node.js, Redux Toolkit, Kafka, LangChain, WhatsApp Cloud API, Docker, AWS ECS', ['o_onb','o_kafka_be','o_rag_s']),
   'fe':   ('React, TypeScript, Redux Toolkit, TanStack Query, Tailwind CSS, Node.js, WhatsApp Cloud API', ['o_onb_fe','o_rag_s','o_kafka']),
   'be':   ('Node.js, Express.js, TypeScript, Apache Kafka, MongoDB, REST APIs, Webhooks, WhatsApp Cloud API, Twilio, Docker, AWS ECS', ['o_kafka_be','o_onb_be','o_rag_s']),
   'ai':   ('LangChain, RAG, ChromaDB, LangSmith, Hugging Face Transformers, PyTorch, FastAPI, Node.js, Kafka, WhatsApp Cloud API, Docker, AWS ECS', ['o_rag','o_dl','o_kafka']),
   'py':   ('Python, FastAPI, LangChain, ChromaDB, LangSmith, Hugging Face Transformers, PyTorch, Kafka, MongoDB, Docker, AWS ECS', ['o_dl','o_rag','o_kafka_be']),
 }),
 'debt': ('AI Debt Recovery Agent (Human-in-the-Loop)', {
   'fsai': ('LangGraph, OpenAI API (Function Calling), RAG, ChromaDB, LangSmith, Python, FastAPI, React, Docker, GCP', ['d_ai','d_hitl']),
   'fs':   ('React, Python, FastAPI, LangGraph, OpenAI API (Function Calling), ChromaDB, Docker, GCP', ['d_fe']),
   'mern': ('MongoDB, Express.js, React, Node.js, LangGraph.js, OpenAI API, Docker, GCP', ['d_mern']),
   'fe':   ('React, TypeScript, TanStack Query, Tailwind CSS, FastAPI, LangGraph', ['d_fe','d_hitl']),
   'be':   ('Python, FastAPI, LangGraph, LangSmith, OpenAI API (Function Calling), ChromaDB, REST APIs, Docker, GCP', ['d_be','d_hitl_be']),
   'ai':   ('Python, LangGraph, LangSmith, OpenAI API (Function Calling), RAG, ChromaDB, FastAPI, React, Docker, GCP', ['d_ai','d_hitl']),
   'py':   ('Python, FastAPI, LangGraph, LangSmith, OpenAI API (Function Calling), RAG, ChromaDB, Docker, GCP', ['d_ai','d_hitl']),
 }),
 'a2p': ('A2P/10DLC Compliance Bot', {
   'fsai': ('React, NestJS, LangChain, RAG, Vector Search, Gemini API, Twilio, Jest, AWS EC2, NGINX', ['a_appr','a_rev']),
   'fs':   ('React, NestJS, LangChain, RAG, Gemini API, Twilio, Jest, AWS EC2, NGINX', ['a_appr','a_rev']),
   'mern': ('React, Node.js, Express.js, MongoDB, LangChain, Gemini API, Twilio, Jest, AWS EC2', ['a_appr','a_rev_mern']),
   'fe':   ('React, TypeScript, TanStack Query, Tailwind CSS, NestJS, Twilio', ['a_appr','a_rev_fe']),
   'be':   ('NestJS, TypeScript, LangChain, RAG, Gemini API, Twilio API, Jest, AWS EC2, NGINX', ['a_appr','a_rev_be']),
   'ai':   ('Python, LangChain, RAG, ChromaDB, Gemini API, FastAPI, Twilio, AWS EC2', ['a_appr','a_rev_py']),
   'py':   ('Python, FastAPI, LangChain, RAG, ChromaDB, Gemini API, Twilio, AWS EC2, NGINX', ['a_appr','a_rev_py']),
 }),
 'football': ('Real-time Football Coaching Platform (SaaS)', {
   'fsai': ('Next.js, React, Tailwind CSS, Node.js, Express.js, Claude API, LangChain, Socket.IO, MongoDB, Docker, AWS EC2', ['f_plan','f_sync']),
   'fs':   ('Next.js, React, Redux Toolkit, Tailwind CSS, Node.js, Express.js, Socket.IO, MongoDB, Claude API, Docker, AWS EC2', ['f_plan','f_sync']),
   'mern': ('MongoDB, Express.js, React, Node.js, Next.js, Redux Toolkit, Socket.IO, Claude API, Docker, AWS EC2', ['f_plan','f_sync']),
   'fe':   ('Next.js, React, TypeScript, Redux Toolkit, Tailwind CSS, Socket.IO, Claude API', ['f_plan_fe','f_sync_fe']),
   'be':   ('Node.js, Express.js, Socket.IO, MongoDB, Claude API, LangChain, Docker, AWS EC2, NGINX', ['f_plan','f_sync']),
   'ai':   ('Claude API, LangChain, Structured Outputs, Python, FastAPI, Next.js, WebSocket, MongoDB, Docker, AWS EC2', ['f_plan_py','f_sync_py']),
   'py':   ('Python, FastAPI, Pydantic, Claude API, LangChain, WebSocket, MongoDB, Next.js, Docker, AWS EC2', ['f_plan_py','f_sync_py']),
 }),
 'voice': ('Voice AI Agent for Lead Follow-up', {
   'fsai': ('ElevenLabs, Vapi, Twilio, LLM Function Calling, NestJS, React, Redis, Docker, AWS EC2', ['v_ai']),
   'fs':   ('React, NestJS, Twilio, ElevenLabs, Vapi, Redis, AWS Lambda, Jobber, Docker', ['v_ai','v_crm']),
   'mern': ('React, Node.js, Express.js, MongoDB, Twilio, ElevenLabs, Redis, AWS Lambda', ['v_ai','v_crm']),
   'be':   ('NestJS, TypeScript, Twilio, ElevenLabs, Redis, AWS Lambda, Jobber API, Docker', ['v_be','v_crm']),
   'fe':   ('React, TypeScript, NestJS, Vapi, ElevenLabs, Twilio, Redis', ['v_ai']),
   'ai':   ('Vapi, Retell AI, ElevenLabs, Twilio, LLM Function Calling, Python, FastAPI, Redis, AWS Lambda', ['v_ai','v_crm']),
   'py':   ('Python, FastAPI, Twilio, ElevenLabs, LLM Function Calling, Redis, AWS Lambda, Docker', ['v_ai','v_crm']),
 }),
 'story': ('AI Story and Image Sharing Mobile App (Backend)', {
   'fsai': ('NestJS, OpenAI API, Ideogram API, Kafka, Redis, RevenueCat, Docker, GitHub Actions', ['s_gen','s_load']),
   'fs':   ('NestJS, OpenAI API, Kafka, Redis, RevenueCat, Docker, GitHub Actions', ['s_load','s_pay']),
   'mern': ('Node.js, NestJS, MongoDB, Kafka, Redis, OpenAI API, RevenueCat, Docker, GitHub Actions', ['s_load','s_pay']),
   'be':   ('NestJS, TypeScript, Apache Kafka, Redis, OpenAI API, Ideogram API, RevenueCat, Docker, GitHub Actions', ['s_load','s_gen','s_pay']),
   'ai':   ('OpenAI API, Ideogram API, Prompt Engineering, Python, FastAPI, Kafka, Redis, Docker', ['s_gen','s_load']),
   'py':   ('Python, FastAPI, OpenAI API, Ideogram API, Kafka, Redis, RevenueCat, Docker, GitHub Actions', ['s_gen','s_load','s_pay']),
 }),
 'bulk': ('Bulk Call Forwarding Platform', {
   'fsai': ('Angular, RxJS, Node.js, FreeSWITCH, Kafka, Redis, Docker, Kubernetes, AWS ECS', ['b_be']),
   'fs':   ('Angular, RxJS, Node.js, Express.js, FreeSWITCH, Kafka, Redis, Docker, Kubernetes, AWS ECS', ['b_be','b_fe']),
   'fe':   ('Angular, RxJS, TypeScript, WebSocket, Node.js, Kafka, Redis', ['b_fe','b_be']),
   'mern': ('Angular, Node.js, Express.js, MongoDB, FreeSWITCH, Kafka, Redis, Docker, AWS ECS', ['b_be','b_fe']),
   'be':   ('Node.js, FreeSWITCH, Apache Kafka, Redis, WebSocket, Docker, Kubernetes, AWS ECS, NGINX', ['b_be']),
 }),
}
ORDER = {
 'SWE':  ['omni','debt','bulk','story','a2p','football','voice'],
 'FSAI': ['omni','debt','a2p','football','voice','story','bulk'],
 'FSD':  ['omni','football','bulk','a2p','debt','story','voice'],
 'MERN': ['omni','football','a2p','debt','story','voice','bulk'],
 'FE':   ['football','omni','bulk','a2p','debt','voice'],
 'BE':   ['omni','story','bulk','debt','a2p','voice','football'],
 'AIML': ['omni','debt','a2p','football','voice','story'],
 'PY':   ['debt','omni','a2p','football','voice','story'],
}
# SWE uses fsai stacks but these bullet overrides
SWE_OVR = {'omni': ['o_rag','o_dl','o_onb','o_kafka_be'], 'bulk': ['b_be','b_fe'], 'story': ['s_load','s_gen']}

OPEN = r"""\section{Open Source}
\project{void-snippets (Creator \& Maintainer) \textendash{} \href{https://www.npmjs.com/package/@void-snippets/core}{npmjs.com/package/@void-snippets/core}}{TypeScript, React, TanStack Query, Socket.IO, pnpm Monorepo, Jest, GitHub Actions}
\begin{itemize}
  \item Reached about 200 weekly NPM downloads in 3 months and saved about 1 hour of setup per feature across 3 internal codebases, by publishing a typed pnpm monorepo of HTTP, TanStack Query, and Socket.IO helpers.
  \item Removed repeated API boilerplate from React apps, by shipping a typed HTTP client with request interceptors, TanStack Query hook factories with consistent cache keys, and Socket.IO hooks that reconnect and clean up listeners automatically.
  \item Kept releases backward-compatible, by running Jest tests on every pull request in GitHub Actions and publishing versioned packages to npm from CI.
\end{itemize}
"""
EDU = r"""\section{Education}
\textbf{Indian Institute of Technology Jodhpur}, M.Tech in Artificial Intelligence \hfill 2026 \textendash{} 2028\par
Coursework: Deep Learning (CNNs, RNNs, Transformers, PyTorch), Machine Learning, Mathematics for AI\par
"""

SPACING = {}  # role -> (secspace, projspace, itemsep)

def build(code):
    name, headline, grp = ROLES[code]
    sec, proj, item = SPACING.get(code, (8, 3, 1.5))
    pre = PREAMBLE.replace('SECSPACE', str(sec)).replace('PROJSPACE', str(proj)).replace('ITEMSEP', str(item))
    out = [pre, "\\hypersetup{pdftitle={Tirth Shah - %s Resume}, pdfauthor={Tirth Shah}}\n\n\\begin{document}\n" % name]
    out.append(HEADER % headline)
    out.append("\\section{Summary}\n%s\n\n\\section{Technical Skills}\n" % SUMMARY[code])
    out.append("\\\\\n".join("\\textbf{%s:} %s" % S[k] for k in SKILLS[code]) + "\n\n")
    out.append("\\section{Work Experience}\n\\company{Digipine Infotech LLP}{Ahmedabad, India}\n\\position{Software/AI Engineer}{Sep 2023 \\textendash{} Present}\n\\begin{itemize}\n")
    for k in EXP[code]:
        t = ("Shipped 5 production AI, voice, and messaging products from design to deployment on AWS and GCP, by building %s." % SHIP[code]) if k == 'ship' else E[k]
        out.append("  \\item %s\n" % t)
    out.append("\\end{itemize}\n\n\\section{Projects}\n")
    for p in ORDER[code]:
        title, var = P[p]
        stack, bl = var[grp]
        if code == 'SWE' and p in SWE_OVR: bl = SWE_OVR[p]
        out.append("\\project{%s}{%s}\n\\begin{itemize}\n" % (title, stack))
        out += ["  \\item %s\n" % B[b] for b in bl]
        out.append("\\end{itemize}\n\n")
    out.append(OPEN + "\n" + EDU + "\n\\end{document}\n")
    return "".join(out)

if __name__ == '__main__':
    if len(sys.argv) > 3:
        for kv in sys.argv[3:]:
            c, v = kv.split('=')
            SPACING[c] = tuple(float(x) for x in v.split(','))
    codes = sys.argv[2].split(',')
    for c in codes:
        open(os.path.join(OUT, 'Tirth_%s_3YOE.tex' % c), 'w').write(build(c))
