import os, re, textwrap
from html import escape

C, P, K, BG = "#00F5D4", "#8B2CFF", "#FF007F", "#080C1A"
FONT = "font-family:'JetBrains Mono',Consolas,Menlo,monospace"

EXPERIENCE = [
    ("TCS Innovation Labs", "Summer Intern | Jun 2026 to Aug 2026 | Mumbai", [
        "Built a scalable data architecture to ingest and retrieve healthcare data, optimized for machine learning processing.",
        "Engineered backend services with Node.js and GraphQL, containerized with Podman for deployment on Azure.",
        "Decoupled system components through an event-driven architecture using Kafka.",
    ]),
    ("Agribid Pvt. Ltd.", "Full Stack Developer Intern | Jan 2026 to Apr 2026 | Remote", [
        "Architected a secure FastAPI middleware to ingest, process and route agricultural data from the AgriStack portal.",
        "Enforced data access with API key authentication and role-based access control across client integrations.",
        "Engineered a Next.js and Tailwind CSS management dashboard with SQLite for metadata and credential tracking.",
    ]),
]
PROJECTS = [
    ("Saraswati AI", "AI academic research assistant", [
        "Gemini tool-calling agent that discovers ArXiv papers, verifies claims by web search and scores credibility.",
        "RAG and knowledge graph pipeline over Gemini embeddings, pgvector and Neo4j.",
        "Google OAuth and SSE-streamed chat.",
    ], "Next.js / FastAPI / Gemini API / Supabase pgvector / Neo4j"),
    ("SamudraWatch", "Real-time ocean hazard intelligence", [
        "Fine-tuned RoBERTa-base to classify ocean hazards from tweets.",
        "Coastal proximity filtering to isolate actionable marine alerts from noisy streams.",
        "Interactive Leaflet dashboard with hazard markers and incident clustering.",
    ], "Python / RoBERTa / NER / Leaflet / React"),
    ("SyncGrid", "Collaborative project management platform", [
        "Live multi-user sync with Supabase Realtime.",
        "Collaborative Tiptap rich text editor.",
        "Supabase Auth and role-based workspace permissions.",
    ], "Next.js / Tailwind CSS / Supabase / PostgreSQL / Tiptap"),
    ("Giripremi", "Adventure gear logistics engine", [
        "End-to-end rental lifecycle and automated inventory management for reliable equipment dispatch.",
    ], "React / FastAPI / MySQL / Tailwind CSS"),
]
REPO = "https://github.com/dh4wall?tab=repositories"

def text(x, y, s, size, fill="#E2E8F0", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" style="{FONT}" {extra}>{escape(s)}</text>'

def save(name, w, h, body):
    os.makedirs("assets", exist_ok=True)
    open(f"assets/{name}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{P}"/><stop offset="1" stop-color="{C}"/></linearGradient></defs><style>@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>')

def frame(h):
    d = f"M28 2H998V{h-28}L972 {h-2}H2V28Z"
    return (f'<path d="{d}" fill="{BG}" stroke="url(#g)" stroke-width="2"/>'
            f'<path d="{d}" fill="none" stroke="{C}" stroke-width="4" stroke-dasharray="90 2600"><animate attributeName="stroke-dashoffset" from="2690" to="0" dur="6s" repeatCount="indefinite"/></path>')

def hero():
    a = "M70 250C40 90 230 20 420 45S730 0 880 80S1000 300 890 410S640 450 480 470S90 430 70 250Z"
    b = "M30 230C80 60 260 55 440 20S790 40 920 130S950 370 830 440S600 420 430 455S0 390 30 230Z"
    m = f'<animate attributeName="d" dur="10s" repeatCount="indefinite" values="{a};{b};{a}"/>'
    grid = "".join(f'<path d="M{x} 0V500"/>' for x in range(0, 1001, 40)) + "".join(f'<path d="M0 {y}H1000"/>' for y in range(0, 501, 40))
    mid = 'text-anchor="middle" font-weight="800"'
    name = "DHAWAL SHINDE"
    body = (f'<clipPath id="c"><path d="{a}">{m}</path></clipPath>'
            f'<path d="{a}" fill="url(#g)">{m}</path>'
            f'<g clip-path="url(#c)"><g stroke="#fff" stroke-opacity=".14">{grid}</g>'
            f'<rect width="1000" height="60" fill="#fff" opacity=".12"><animate attributeName="y" from="-60" to="500" dur="4s" repeatCount="indefinite"/></rect></g>'
            f'<style>.l{{animation:j 3s steps(1) infinite}}.r{{animation:j 3s steps(1) infinite reverse}}@keyframes j{{0%,86%,100%{{transform:none}}88%{{transform:translate(-9px,2px)}}92%{{transform:translate(8px,-2px)}}}}</style>'
            f'<g class="l">{text(496, 245, name, 82, C, mid)}</g><g class="r">{text(504, 251, name, 82, K, mid)}</g>'
            + text(500, 248, name, 82, "#fff", mid)
            + text(500, 308, "Systems Architect | Full-Stack Engineer", 26, "#fff", 'text-anchor="middle"')
            + text(500, 346, "Competitive Programmer", 26, "#fff", 'text-anchor="middle"'))
    save("hero", 1000, 490, body)

def header(slug, title):
    body = (f'<path d="M0 12H360L388 40H1000" fill="none" stroke="url(#g)" stroke-width="3"/>'
            + text(6, 52, "> " + title, 32, C, 'font-weight="800"')
            + f'<rect x="{6 + (len(title) + 2) * 19.2 + 8}" y="26" width="16" height="30" fill="{K}"><animate attributeName="opacity" values="1;0" calcMode="discrete" dur="1s" repeatCount="indefinite"/></rect>')
    save(slug, 1000, 68, body)

def achievements():
    body = frame(220)
    stats = [("1298", "Meta Hacker Cup", "Round 2 rank", K), ("1860", "LeetCode", "Knight", C), ("1641", "CodeChef", "3 star", P), ("1426", "Codeforces", "Specialist", C)]
    for i, (n, site, note, col) in enumerate(stats):
        x = 40 + i * 236
        body += f'<rect x="{x}" y="22" width="212" height="180" fill="{col}" fill-opacity=".1" stroke="{col}" stroke-width="2"/>'
        mid = 'text-anchor="middle"'
        body += text(x + 106, 94, n, 54, col, mid + ' font-weight="800"') + text(x + 106, 140, site, 20, "#fff", mid) + text(x + 106, 174, note, 18, "#94A3B8", mid)
    save("achievements", 1000, 220, body)

def card(slug, title, sub, points, foot=""):
    rows = []
    for point in points:
        rows += [(i == 0, line) for i, line in enumerate(textwrap.wrap(point, 68))]
    h = 150 + 34 * len(rows) + (46 if foot else 0)
    body = frame(h) + text(40, 66, title, 36, "#fff", 'font-weight="800"') + text(40, 104, sub, 21, C)
    for i, (first, line) in enumerate(rows):
        y = 152 + 34 * i
        if first:
            body += f'<rect x="40" y="{y-13}" width="9" height="9" fill="{K}"/>'
        body += text(64, y, line, 21)
    if foot:
        body += text(40, h - 36, foot, 18, K)
    save(slug, 1000, h, body)

def rows_for(points, width):
    rows = []
    for point in points:
        rows += [(i == 0, line) for i, line in enumerate(textwrap.wrap(point, width))]
    return rows

def edu_card(slug, title, sub, points, foot=""):
    hexagon = "M150 45L245 100V210L150 265L55 210V100Z"
    body = f'<path d="M2 30L30 2H970L998 30V280L970 308H30L2 280Z" fill="{BG}" stroke="{P}" stroke-width="3"/>'
    body += f'<path d="{hexagon}" fill="{P}" fill-opacity=".2" stroke="{C}" stroke-width="4"><animate attributeName="stroke-opacity" values="1;.3;1" dur="3s" repeatCount="indefinite"/></path>'
    body += text(150, 165, "9.85", 52, "#fff", 'text-anchor="middle" font-weight="800"') + text(150, 205, "CGPA", 22, C, 'text-anchor="middle"')
    body += text(285, 76, "SCTR's Pune Institute of", 36, "#fff", 'font-weight="800"') + text(285, 120, "Computer Technology", 36, "#fff", 'font-weight="800"')
    body += text(285, 172, "B.E. in Computer Engineering", 26, C)
    body += text(285, 214, "Sept 2023 to June 2027 | Pune", 22, "#94A3B8")
    body += f'<path d="M285 238H950" stroke="{P}" stroke-dasharray="6 6"/>' + text(285, 278, "Oracle Cloud Infrastructure 2025 Foundations", 21, K)
    save(slug, 1000, 310, body)

def exp_card(slug, title, sub, points, foot=""):
    role, dates, place = [p.strip() for p in sub.split("|")]
    rows = rows_for(points, 62)
    h = 180 + 34 * len(rows)
    body = f'<path d="M40 0V{h}" stroke="{C}" stroke-width="4"/><circle cx="40" cy="56" r="14" fill="{BG}" stroke="{C}" stroke-width="5"/>'
    body += f'<circle cx="40" cy="56" r="14" fill="none" stroke="{C}"><animate attributeName="r" values="14;34" dur="2s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="2s" repeatCount="indefinite"/></circle>'
    body += f'<path d="M54 56H90" stroke="{C}" stroke-width="3"/><rect x="90" y="14" width="908" height="{h-30}" rx="4" fill="{BG}"/><rect x="90" y="14" width="8" height="{h-30}" fill="{C}"/>'
    body += text(124, 62, title, 34, "#fff", 'font-weight="800"') + text(124, 100, role, 23, C)
    body += text(124, 132, f"{dates} | {place}", 19, "#94A3B8")
    for i, (first, line) in enumerate(rows):
        y = 180 + 34 * i
        if first:
            body += text(124, y, ">", 21, C)
        body += text(150, y, line, 21)
    save(slug, 1000, h, body)

def proj_card(slug, title, sub, points, foot=""):
    rows = rows_for(points, 68)
    h = 270 + 34 * len(rows)
    body = f'<rect x="12" y="12" width="986" height="{h-14}" rx="14" fill="{P}" opacity=".5"/><rect x="2" y="2" width="986" height="{h-14}" rx="14" fill="{BG}" stroke="{K}" stroke-width="3"/>'
    body += f'<path d="M2 52H988" stroke="{K}" stroke-width="2"/>'
    body += "".join(f'<circle cx="{32+i*28}" cy="28" r="8" fill="{c}"/>' for i, c in enumerate([K, P, C]))
    body += text(960, 35, "~/projects/" + slug, 18, "#94A3B8", 'text-anchor="end"')
    body += text(40, 108, title, 40, K, 'font-weight="800"') + text(40, 144, sub, 22, "#fff")
    for i, (first, line) in enumerate(rows):
        y = 192 + 34 * i
        if first:
            body += f'<rect x="40" y="{y-13}" width="9" height="9" fill="{K}"/>'
        body += text(64, y, line, 21)
    x, y = 40, h - 76
    for chip in foot.split(" / "):
        w = int(len(chip) * 10.2) + 20
        if x + w > 960:
            x, y = 40, y + 36
        body += f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="none" stroke="{C}"/>' + text(x + w / 2, y + 21, chip, 17, C, 'text-anchor="middle"')
        x += w + 10
    save(slug, 1000, h, body)

def img(slug, alt):
    return f'<img src="./assets/{slug}.svg" width="100%" alt="{escape(alt)}" />'

def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def icons(ids):
    return f'<img src="https://skillicons.dev/icons?i={ids}&perline=10" alt="{ids}" />'

def footer():
    body = f'<rect width="1000" height="260" fill="{BG}"/><circle cx="500" cy="150" r="90" fill="url(#g)"><animate attributeName="r" values="86;94;86" dur="4s" repeatCount="indefinite"/></circle><rect y="150" width="1000" height="110" fill="{BG}"/><path d="M0 150H1000" stroke="{C}" stroke-width="2"/>'
    body += "".join(f'<path d="M500 150L{x} 260" stroke="{P}" stroke-width="2"/>' for x in range(-500, 1501, 125))
    for n in range(6):
        body += f'<path d="M0 150H1000" stroke="{K}" stroke-width="2"><animateTransform attributeName="transform" type="translate" values="0 0;0 10;0 40;0 110" keyTimes="0;0.33;0.66;1" dur="3s" begin="-{n*0.5}s" repeatCount="indefinite"/></path>'
    body += text(500, 44, "LET'S BUILD SOMETHING", 34, "#fff", 'text-anchor="middle" font-weight="800"')
    save("footer", 1000, 260, body)

def badge(name, logo):
    label = name.replace("-", "--").replace(" ", "_").replace("+", "%2B")
    return f'<img src="https://img.shields.io/badge/{label}-080C1A?style=for-the-badge&logo={logo}&logoColor=00F5D4" alt="{name}" />'

LINKS = {
    "Saraswati AI": "https://github.com/dh4wall/Saraswati-AI",
    "SyncGrid": "https://github.com/dh4wall/SyncGrid",
    "Giripremi": "https://github.com/dh4wall/GiriPremi",
}

hero()
achievements()
footer()
for slug, title in [("h-about", "WHOAMI"), ("h-edu", "EDUCATION"), ("h-exp", "EXPERIENCE"), ("h-proj", "PROJECTS"), ("h-stack", "TECH STACK"), ("h-ach", "ACHIEVEMENTS"), ("h-stats", "TELEMETRY")]:
    header(slug, title)

out = [img("hero", "Dhawal Shinde, Systems Architect, Full-Stack Engineer, Competitive Programmer")]
contacts = [("Portfolio", "https://dh4wall.vercel.app", "vercel"), ("LinkedIn", "https://linkedin.com/in/dhawalshinde", "linkedin"), ("LeetCode", "https://leetcode.com/dh4wall", "leetcode"), ("Codeforces", "https://codeforces.com/profile/dh4wall", "codeforces"), ("CodeChef", "https://www.codechef.com/users/dh4wall", "codechef"), ("X", "https://twitter.com/dhaw4l", "x"), ("Gmail", "mailto:dhawalshinde14@gmail.com", "gmail")]
out.append('<p align="center">' + " ".join(f'<a href="{u}">{badge(n, l)}</a>' for n, u, l in contacts) + "</p>")

def add(slug, title, sub, points, foot="", link=None, paint=card):
    paint(slug, title, sub, points, foot)
    tag = img(slug, f"{title}. {sub}. {' '.join(points)} {foot}")
    out.append(f'<a href="{link}">{tag}</a>' if link else tag)

out.append(img("h-about", "About me"))
add("whoami", "What I do", "Backend systems, AI pipelines and full-stack products", [
    "Event-driven backends with Kafka, GraphQL and FastAPI.",
    "AI pipelines: tool-calling agents, RAG, knowledge graphs and NLP classification.",
    "Full-stack apps with Next.js, React and PostgreSQL.",
    "Competitive programming in C++.",
])
out.append(img("h-edu", "Education"))
add("education", "Pune Institute of Computer Technology", "SCTR's PICT, Pune | B.E. in Computer Engineering", [
    "Sept 2023 to June 2027",
    "CGPA: 9.85",
    "Oracle Cloud Infrastructure 2025 Foundations certification",
], paint=edu_card)
out.append(img("h-exp", "Experience"))
for org, role, points in EXPERIENCE:
    add(slugify(org), org, role, points, paint=exp_card)
out.append(img("h-proj", "Projects"))
for name, sub, points, stack in PROJECTS:
    add(slugify(name), name, sub, points, stack, LINKS.get(name), proj_card)
out.append(img("h-stack", "Tech stack"))
S = "https://skillicons.dev/icons?i="
D = "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/"
STACK = (
    "C++:cpp,Python:py,TypeScript:ts,JavaScript:js,Java:java,Bash:bash,"
    "Next.js:nextjs,React:react,Redux:redux,Tailwind:tailwind,Three.js:threejs,Bootstrap:bootstrap,shadcn/ui:shadcn,"
    "Node.js:nodejs,Express:express,FastAPI:fastapi,GraphQL:graphql,Kafka:kafka,"
    "PostgreSQL:postgres,MySQL:mysql,SQLite:sqlite,MongoDB:mongodb,Redis:redis,Neo4j:neo4j,Supabase:supabase,Prisma:prisma,"
    "Docker:docker,Podman:podman,Azure:azure,Linux:linux,Git:git,Postman:postman,Vercel:vercel,Figma:figma"
)
SPECIAL = {"neo4j": D + "neo4j/neo4j-original.svg", "podman": D + "podman/podman-original.svg", "shadcn": "https://cdn.simpleicons.org/shadcnui/8B2CFF"}
icons_html = [
    f'<img src="{SPECIAL.get(key, S + key)}" width="60" height="60" alt="{name}" title="{name}" />'
    for name, key in (item.split(":") for item in STACK.split(","))
]
row_sizes = (9, 9, 8, 8)
rows, idx = [], 0
for size in row_sizes:
    rows.append(" ".join(icons_html[idx:idx + size]))
    idx += size
out.append('<p align="center">\n' + "<br/>\n".join(rows) + "\n</p>")
out.append(img("h-ach", "Achievements"))
out.append(img("achievements", "Meta Hacker Cup Round 2 rank 1298, LeetCode Knight 1860, CodeChef 3 star 1641, Codeforces Specialist 1426"))
out.append(img("h-stats", "GitHub stats"))
theme = "hide_border=true&background=080C1A&ring=00F5D4&fire=FF007F&currStreakLabel=00F5D4&sideLabels=E2E8F0&currStreakNum=FFFFFF&sideNums=FFFFFF&dates=94A3B8"
out.append(f'<p align="center"><img src="https://streak-stats.demolab.com?user=dh4wall&{theme}" width="100%" alt="GitHub streak" /></p>')
out.append(img("activity", "Commits and contributions over the last 30 days"))
out.append(img("contributions", "Contribution map for the last year"))
out.append(img("footer", "Let's build something"))
open("README.md", "w").write("\n\n".join(out) + "\n")
