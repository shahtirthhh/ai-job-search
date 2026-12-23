"""2-page, 2+ YOE role CVs for Tirth (roomier layout than the 1-page version).
Reuses content from generate_tirth_cvs.py (g) and generate_tirth_cvs_1page.py (m).
Usage: python3 generate_tirth_cvs_2page.py <outdir> SWE,FSAI,... [CODE=secspace,projspace,itemsep ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv, _argv = sys.argv[:2] + ['NONE'], sys.argv  # keep imported modules from acting on our args
import generate_tirth_cvs as g
import generate_tirth_cvs_1page as m
sys.argv = _argv

TAIL = {
 'SWE': "Strong in data structures and algorithms (100+ LeetCode problems), works in Agile teams, mentors juniors, and builds daily with Claude Code under a test-and-review discipline.",
 'FSAI': "Works in Agile teams, mentors juniors, and builds daily with Claude Code under a test-and-review discipline.",
 'FSD': "Works in Agile teams, mentors juniors, and builds daily with Claude Code under a test-and-review discipline.",
 'MERN': "Works in Agile teams, mentors juniors, and builds daily with Claude Code under a test-and-review discipline.",
 'FE': "Maintains an open source React library on npm, works in Agile teams, mentors juniors, and builds daily with Claude Code.",
 'BE': "Works in Agile teams, mentors juniors, and builds daily with Claude Code under a test-and-review discipline.",
 'AIML': "Pursuing an M.Tech in AI (Executive) at IIT Jodhpur, works in Agile teams, and builds daily with Claude Code.",
 'PY': "Also fluent in TypeScript and Node.js, works in Agile teams, mentors juniors, and builds daily with Claude Code.",
}
SUM = {k: m.SUM[k] + " " + TAIL[k] for k in m.SUM}

PRAC = ('Practices \\& Tools', 'Agile/Scrum, Sprint Planning, Stand-ups, Retrospectives, Code Reviews, Pair Programming, Mentoring, Git, Jira, Confluence, Postman, Claude Code (AI-assisted development)')
SK = {}
for k, lines in m.SK.items():
    body = [l for l in lines if l[0] != 'Practices \\& Tools']
    if k in ('SWE', 'BE', 'AIML', 'PY'):
        body.append(m.CS)
    SK[k] = body + [PRAC]

E = dict(g.E)
E['team'] = m.E['team']
EXP = {
 'SWE':  ['ship','team','mentor','claude','lsmith','sentry'],
 'FSAI': ['ship','lsmith','team','mentor','claude','sentry'],
 'FSD':  ['ship','team','mentor','claude','sentry'],
 'MERN': ['ship','team','mentor','claude','sentry'],
 'FE':   ['ship','sentry_fe','team','mentor','claude'],
 'BE':   ['ship','team','mentor','claude','sentry'],
 'AIML': ['ship','lsmith','team','mentor','claude','sentry'],
 'PY':   ['ship','lsmith','team','mentor','claude','sentry'],
}
OVR = {('SWE','omni'): ['o_rag','o_dl','o_kafka_be'], ('FSD','debt'): ['d_fe','d_hitl']}

ACH = r"""\section{Achievements}
\begin{itemize}
  \item Solved 100+ data structures and algorithms problems on LeetCode (\href{https://leetcode.com/u/shahtirthhh/}{leetcode.com/u/shahtirthhh}).
\end{itemize}
"""
EDU = r"""\section{Education}
\textbf{Indian Institute of Technology Jodhpur}, M.Tech in Artificial Intelligence (Executive) \hfill 2026 \textendash{} 2028\par
\textbf{LDRP Institute of Technology and Research}, B.Tech in Computer Engineering \hfill 2020 \textendash{} 2024\par
Coursework: Deep Learning (CNNs, RNNs, Transformers, PyTorch), Machine Learning, Data Structures \& Algorithms, DBMS\par
"""

SPACING = {}

def build(code):
    name, headline, grp = g.ROLES[code]
    sec, proj, item = SPACING.get(code, (8, 3, 1.5))
    pre = g.PREAMBLE.replace('[a4paper,10pt]', '[a4paper,11pt]').replace('SECSPACE', str(sec)).replace('PROJSPACE', str(proj)).replace('ITEMSEP', str(item))
    out = [pre, "\\hypersetup{pdftitle={Tirth Shah - %s Resume}, pdfauthor={Tirth Shah}}\n\n\\begin{document}\n" % name]
    out.append(g.HEADER % headline)
    out.append("\\section{Summary}\n%s\n\n\\section{Technical Skills}\n" % SUM[code])
    out.append("\\\\\n".join("\\textbf{%s:} %s" % kv for kv in SK[code]) + "\n\n")
    out.append("\\section{Work Experience}\n\\company{Digipine Infotech LLP}{Ahmedabad, India}\n\\position{Software/AI Engineer}{Sep 2024 \\textendash{} Present}\n\\begin{itemize}\n")
    for k in EXP[code]:
        t = ("Shipped 5 production AI, voice, and messaging products from design to deployment on AWS and GCP, by building %s." % g.SHIP[code]) if k == 'ship' else E[k]
        out.append("  \\item %s\n" % t)
    out.append("\\end{itemize}\n\n\\section{Projects}\n")
    for p in m.ORDER[code]:
        title, var = g.P[p]
        stack, bl = var[grp]
        bl = OVR.get((code, p), bl)
        out.append("\\project{%s}{%s}\n\\begin{itemize}\n" % (title, stack))
        out += ["  \\item %s\n" % g.B[b] for b in bl]
        out.append("\\end{itemize}\n\n")
    out.append(g.OPEN + "\n" + ACH + "\n" + EDU + "\n\\end{document}\n")
    return "".join(out)

if __name__ == '__main__':
    for kv in sys.argv[3:]:
        c, v = kv.split('=')
        SPACING[c] = tuple(float(x) for x in v.split(','))
    for c in sys.argv[2].split(','):
        open(os.path.join(sys.argv[1], 'Tirth_%s_2YOE.tex' % c), 'w').write(build(c))
