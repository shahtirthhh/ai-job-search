"""1-page, 2+ YOE role CVs for Tirth. Reuses bullets/projects from generate_tirth_cvs.py.
Usage: python3 generate_tirth_cvs_1page.py <outdir> SWE,FSAI,... [CODE=secspace,projspace,itemsep ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generate_tirth_cvs as g

PRAC = ('Practices \\& Tools', 'Agile/Scrum, Sprint Planning, Code Reviews, Pair Programming, Mentoring, Git, Jira, Postman, Claude Code')
CS = ('CS Fundamentals', 'Data Structures \\& Algorithms, Object-Oriented Design, Design Patterns, System Design, Operating Systems, DBMS, Computer Networks')

SK = {
 'SWE': [
  ('Languages', 'TypeScript, JavaScript, Python, Java, SQL'),
  ('Frontend', 'React, Next.js, Redux Toolkit, TanStack Query, Angular, RxJS, Tailwind CSS'),
  ('Backend', 'Node.js, NestJS, Express.js, FastAPI, Spring Boot, REST APIs, GraphQL, WebSocket, Microservices'),
  ('Data \\& Messaging', 'PostgreSQL, MySQL, MongoDB, Redis, Apache Kafka, RabbitMQ'),
  ('AI \\& LLM', 'LangChain, LangGraph, RAG, Vector Search, Hugging Face, OpenAI API, Claude API'),
  ('Cloud \\& DevOps', 'AWS (EC2, ECS, S3, Lambda), GCP, Docker, Kubernetes, NGINX, GitHub Actions CI/CD, Jest, Sentry'),
  PRAC],
 'FSAI': [
  ('AI \\& LLM', 'LangChain, LangGraph, LangSmith, RAG, Vector Search (ChromaDB, Pinecone), Hugging Face, Fine-tuning, LLM Evaluation, OpenAI API (Function Calling), Claude API, Gemini API, MCP'),
  ('Languages', 'TypeScript, JavaScript, Python, SQL'),
  ('Frontend', 'React, Next.js, Redux Toolkit, TanStack Query, Angular, RxJS, Tailwind CSS, Vercel AI SDK'),
  ('Backend \\& Data', 'Node.js, NestJS, Express.js, FastAPI, REST APIs, GraphQL, WebSocket, Apache Kafka, Redis, PostgreSQL (pgvector), MongoDB'),
  ('Cloud \\& DevOps', 'AWS (EC2, ECS, S3, Lambda, Bedrock), GCP, Docker, Kubernetes, GitHub Actions CI/CD, Jest, Sentry'),
  PRAC],
 'FSD': [
  ('Languages', 'TypeScript, JavaScript, Python, SQL, HTML5, CSS3'),
  ('Frontend', 'React, Next.js, Redux Toolkit, TanStack Query, Apollo Client, Angular, RxJS, Tailwind CSS, Material UI'),
  ('Backend', 'Node.js, Express.js, NestJS, FastAPI, REST APIs, GraphQL, WebSocket, Socket.IO, Apache Kafka, Redis'),
  ('Databases \\& ORMs', 'PostgreSQL, MySQL, MongoDB (Mongoose), Redis, Prisma, TypeORM'),
  ('Testing', 'Jest, React Testing Library, Playwright, Supertest'),
  ('AI \\& LLM', 'LangChain, LangGraph, RAG, OpenAI API, Claude API, Gemini API'),
  ('Cloud \\& DevOps', 'AWS (EC2, ECS, S3, Lambda), GCP, Docker, Kubernetes, NGINX, GitHub Actions CI/CD, Sentry'),
  PRAC],
 'MERN': [
  ('MERN Stack', 'MongoDB (Mongoose, Aggregation Pipeline, Indexing), Express.js, React (Hooks, React Router), Node.js'),
  ('Frontend', 'Next.js, Redux Toolkit, TanStack Query, Tailwind CSS, Material UI, Socket.IO'),
  ('Languages', 'TypeScript, JavaScript (ES6+), HTML5, CSS3, Python, SQL'),
  ('Backend \\& APIs', 'NestJS, REST APIs, GraphQL, JWT/OAuth Authentication, WebSocket, Apache Kafka, Redis, PostgreSQL'),
  ('Testing', 'Jest, React Testing Library, Supertest, Playwright'),
  ('AI \\& LLM', 'LangChain, LangGraph, RAG, OpenAI API, Claude API'),
  ('Cloud \\& DevOps', 'AWS (EC2, ECS, S3, Lambda), Docker, NGINX, GitHub Actions CI/CD, Vercel, Sentry'),
  PRAC],
 'FE': [
  ('Languages', 'TypeScript, JavaScript (ES6+), HTML5, CSS3, SCSS'),
  ('Frontend', 'React (Hooks, Context, React Router), Next.js, Redux Toolkit, Zustand, TanStack Query, Apollo Client (GraphQL), Angular, RxJS'),
  ('Styling \\& UI', 'Tailwind CSS, Material UI, Styled Components, Storybook, Figma handoff, Responsive Design'),
  ('Quality \\& Performance', 'Jest, React Testing Library, Playwright, Cypress, Accessibility (WCAG 2.1, ARIA), Lighthouse, Core Web Vitals'),
  ('Build \\& Tooling', 'Webpack, Vite, Babel, ESLint, Prettier, npm/pnpm, GitHub Actions CI/CD, Sentry'),
  ('APIs \\& Backend', 'REST APIs, GraphQL, WebSocket, Socket.IO, Node.js, NestJS, MongoDB, PostgreSQL, AWS, Docker'),
  PRAC],
 'BE': [
  ('Languages', 'TypeScript, JavaScript, Python, Java, SQL'),
  ('Backend', 'Node.js, NestJS, Express.js, FastAPI, Spring Boot, REST APIs, GraphQL, gRPC, WebSocket, Microservices'),
  ('Messaging \\& Caching', 'Apache Kafka, RabbitMQ, Redis (Caching, Pub/Sub), Webhooks'),
  ('Databases \\& ORMs', 'PostgreSQL, MySQL, MongoDB, Redis, Prisma, TypeORM, SQLAlchemy'),
  ('System Design', 'Event-driven Architecture, Multi-tenancy, Caching Strategies, Rate Limiting, Idempotency, Load Testing (k6)'),
  ('Cloud \\& DevOps', 'AWS (EC2, ECS, S3, Lambda, SQS), GCP, Docker, Kubernetes, GitHub Actions CI/CD, Jest, Prometheus, Grafana'),
  PRAC],
 'AIML': [
  ('LLM Engineering', 'LangChain, LangGraph, LangSmith, RAG, Agents, Function Calling, Vector Search (ChromaDB, FAISS), Prompt Engineering, LLM Evaluation, OpenAI API, Claude API'),
  ('Deep Learning \\& ML', 'PyTorch, Hugging Face Transformers, PEFT/LoRA Fine-tuning, scikit-learn, NumPy, pandas, Text Classification, Model Evaluation (Accuracy, F1)'),
  ('MLOps \\& Serving', 'FastAPI, Docker, MLflow, Weights \\& Biases, AWS (SageMaker, Lambda), GCP (Vertex AI), GitHub Actions'),
  ('Languages', 'Python, SQL, TypeScript, JavaScript'),
  ('Data \\& Backend', 'PostgreSQL (pgvector), MongoDB, Redis, Apache Kafka, REST APIs, Node.js, React'),
  PRAC],
 'PY': [
  ('Languages', 'Python, SQL, TypeScript, JavaScript'),
  ('Python Backend', 'FastAPI, Django, Flask, Pydantic, SQLAlchemy, Celery, asyncio, REST APIs, WebSocket, pytest'),
  ('Data \\& Messaging', 'PostgreSQL, MySQL, MongoDB, Redis, Apache Kafka, RabbitMQ'),
  ('AI \\& ML', 'LangChain, LangGraph, LangSmith, RAG, Vector Search (ChromaDB), PyTorch, Hugging Face Transformers, Fine-tuning, pandas, NumPy, OpenAI API, Claude API'),
  ('Cloud \\& DevOps', 'AWS (EC2, ECS, S3, Lambda), GCP, Docker, Kubernetes, NGINX, GitHub Actions CI/CD, Sentry'),
  PRAC],
}

SUM = {
 'SWE': "Software engineer with 2+ years of experience designing, building, and running production systems end to end: React and Angular frontends, Node.js, NestJS, and FastAPI services, event-driven backends on Kafka and Redis, and LLM features (RAG, LangGraph agents) deployed on AWS and GCP with Docker and CI/CD.",
 'FSAI': "Full stack AI engineer with 2+ years of experience taking LLM products from first design to production: React frontends, Node.js, NestJS, and FastAPI services, Kafka and Redis backends, and LLM features (RAG, LangGraph agents, fine-tuned Hugging Face models) evaluated with LangSmith and deployed on AWS and GCP.",
 'FSD': "Full stack developer with 2+ years of experience shipping production web products end to end: React, Next.js, and Angular frontends in TypeScript, REST APIs in Node.js, Express.js, and NestJS, PostgreSQL and MongoDB data layers, and real-time features over Socket.IO and Kafka, deployed on AWS with Docker and GitHub Actions.",
 'MERN': "MERN stack developer with 2+ years of experience shipping production products on MongoDB, Express.js, React, and Node.js: typed React and Next.js frontends with Redux Toolkit, Express REST APIs, MongoDB schemas and indexes, and real-time features over Socket.IO and Kafka, deployed on AWS with Docker and GitHub Actions.",
 'FE': "Frontend developer with 2+ years of experience building production web apps in React, Next.js, and Angular with TypeScript: multi-step onboarding flows, real-time dashboards over Socket.IO and RxJS, AI-driven interfaces, and reusable data-fetching patterns with Redux Toolkit and TanStack Query.",
 'BE': "Backend developer with 2+ years of experience designing and running production services: REST APIs in Node.js, NestJS, and FastAPI, event-driven pipelines on Apache Kafka, Redis caching and state, PostgreSQL and MongoDB data models, and third-party integrations (Twilio, WhatsApp Cloud API, FreeSWITCH), deployed on AWS with Docker and Kubernetes.",
 'AIML': "AI/ML engineer with 2+ years of experience building production LLM systems: RAG pipelines, LangGraph agents with human-in-the-loop control, fine-tuned Hugging Face transformer models in PyTorch, and evaluation with LangSmith against labeled test sets, served through FastAPI on AWS and GCP.",
 'PY': "Python developer with 2+ years of experience building production services and AI pipelines: FastAPI REST APIs with Pydantic, LangChain and LangGraph pipelines, fine-tuned Hugging Face models in PyTorch, Kafka and Redis integrations, and LangSmith evaluation, deployed with Docker on AWS and GCP.",
}

EXP = {
 'SWE':  ['ship','teamm','claude'],
 'FSAI': ['ship','lsmith','teamm','claude'],
 'FSD':  ['ship','teamm','claude','sentry'],
 'MERN': ['ship','teamm','claude','sentry'],
 'FE':   ['ship','sentry_fe','teamm','claude'],
 'BE':   ['ship','teamm','sentry'],
 'AIML': ['ship','lsmith','teamm','claude'],
 'PY':   ['ship','lsmith','teamm','claude'],
}
E = dict(g.E)
E['teamm'] = "Delivered 2 product tracks on schedule for 2 consecutive quarters with a team of 3 developers and cut intern onboarding from 2 weeks to 1, by running Agile/Scrum sprints, design reviews, and pull request reviews, and mentoring through pair programming."
E['claude'] = "Shortened feature delivery by about 20\\%, by introducing Claude Code with shared CLAUDE.md conventions for scaffolding and test generation, with every change gated by tests and code review."
E['team'] = "Delivered 2 product tracks on schedule for 2 consecutive quarters with a team of 3 developers, by running Agile/Scrum sprints (planning, daily stand-ups, retrospectives), weekly design reviews, and mandatory pull request reviews."

ORDER = {
 'SWE': ['omni','debt','football'], 'FSAI': ['omni','debt','football'], 'FSD': ['omni','debt','football'],
 'MERN': ['omni','debt','football'], 'AIML': ['omni','debt','football'], 'PY': ['debt','omni','football'],
 'FE': ['football','omni','bulk'], 'BE': ['omni','story','bulk'],
}
OVR = {  # (role, project) -> bullet list
 ('MERN','omni'): ['o_onb','o_kafka_be'], ('FSD','omni'): ['o_onb','o_kafka_be'], ('BE','omni'): ['o_kafka_be','o_onb_be'],
 ('AIML','omni'): ['o_rag','o_dl'], ('PY','omni'): ['o_dl','o_rag'], ('BE','story'): ['s_load','s_gen'],
 ('FSD','debt'): ['d_fe','d_hitl'],
 ('SWE','omni'): ['o_rag','o_kafka_be'],
 ('FSAI','omni'): ['o_rag','o_dl'], ('FSAI','debt'): ['d_ai'], ('AIML','debt'): ['d_ai'],
 ('FE','omni'): ['o_onb_fe','o_rag_s'],
 ('FE','bulk'): ['b_fe','b_be'],
 ('BE','bulk'): ['b_be','b_fe'],
}

OPEN = r"""\section{Open Source \& Achievements}
\begin{itemize}
  \item \textbf{void-snippets} (Creator \& Maintainer, \href{https://www.npmjs.com/package/@void-snippets/core}{npmjs.com/package/@void-snippets/core}): reached about 200 weekly NPM downloads in 3 months, by publishing a typed monorepo of HTTP, TanStack Query, and Socket.IO helpers for React.
  \item Solved 100+ data structures and algorithms problems on LeetCode (\href{https://leetcode.com/u/shahtirthhh/}{leetcode.com/u/shahtirthhh}).
\end{itemize}
"""
EDU = r"""\section{Education}
\textbf{Indian Institute of Technology Jodhpur}, M.Tech in Artificial Intelligence (Executive) \hfill 2026 \textendash{} 2028\par
\textbf{LDRP Institute of Technology and Research (LDRP-ITR)}, B.Tech in Computer Engineering \hfill 2020 \textendash{} 2024\par
Coursework: Deep Learning (Transformers, PyTorch), Machine Learning, Data Structures \& Algorithms, DBMS\par
"""
ACH = ""

SPACING = {}

def build(code):
    name, headline, grp = g.ROLES[code]
    sec, proj, item = SPACING.get(code, (5, 2, 1))
    pre = g.PREAMBLE.replace('SECSPACE', str(sec)).replace('PROJSPACE', str(proj)).replace('ITEMSEP', str(item))
    pre = pre.replace('left=1.3cm', 'left=1.1cm').replace('right=1.3cm', 'right=1.1cm').replace('top=1.1cm', 'top=0.9cm').replace('bottom=1.1cm', 'bottom=0.9cm').replace('{4pt}\n', '{3pt}\n')
    out = [pre, "\\hypersetup{pdftitle={Tirth Shah - %s Resume}, pdfauthor={Tirth Shah}}\n\n\\begin{document}\n" % name]
    out.append(g.HEADER % headline)
    out.append("\\section{Summary}\n%s\n\n\\section{Technical Skills}\n" % SUM[code])
    out.append("\\\\\n".join("\\textbf{%s:} %s" % kv for kv in SK[code]) + "\n\n")
    out.append("\\section{Work Experience}\n\\company{Digipine Infotech LLP}{Ahmedabad, India}\n\\position{Software/AI Engineer}{Sep 2024 \\textendash{} Present}\n\\begin{itemize}\n")
    for k in EXP[code]:
        t = ("Shipped 5 production AI, voice, and messaging products from design to deployment on AWS and GCP, by building %s." % g.SHIP[code]) if k == 'ship' else E[k]
        out.append("  \\item %s\n" % t)
    out.append("\\end{itemize}\n\n\\section{Projects}\n")
    for p in ORDER[code]:
        title, var = g.P[p]
        stack, bl = var[grp]
        bl = OVR.get((code, p), bl)
        out.append("\\project{%s}{%s}\n\\begin{itemize}\n" % (title, stack))
        out += ["  \\item %s\n" % g.B[b] for b in bl]
        out.append("\\end{itemize}\n\n")
    out.append(OPEN + "\n" + EDU + "\n" + ACH + "\n\\end{document}\n")
    return "".join(out)

if __name__ == '__main__':
    for kv in sys.argv[3:]:
        c, v = kv.split('=')
        SPACING[c] = tuple(float(x) for x in v.split(','))
    for c in sys.argv[2].split(','):
        open(os.path.join(sys.argv[1], 'Tirth_%s_2YOE.tex' % c), 'w').write(build(c))
