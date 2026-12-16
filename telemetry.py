import json, os, re, urllib.request

USER = "dh4wall"
C, P, K, BG = "#00F5D4", "#8B2CFF", "#FF007F", "#080C1A"
FONT = "font-family:Consolas,Menlo,monospace"

def fetch(token):
    query = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount weekday}}}}}}"
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": query, "variables": {"u": USER}}).encode(), {"Authorization": f"Bearer {token}"})
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)["data"]["user"]["contributionsCollection"]["contributionCalendar"]

def fetch_public():
    req = urllib.request.Request(f"https://github.com/users/{USER}/contributions", headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as res:
        html = res.read().decode("utf-8")
    counts = {}
    for cid, val in re.findall(r'<tool-tip[^>]*for="(contribution-day-component-[^"]+)"[^>]*>(No|\d+)\s+contribution', html):
        counts[cid] = 0 if val == "No" else int(val)
    weeks_map = {}
    for td in re.findall(r'<td[^>]*data-date="[^"]+"[^>]*>', html):
        d_m = re.search(r'data-date="([^"]+)"', td)
        id_m = re.search(r'id="(contribution-day-component-(\d+)-(\d+))"', td)
        if not (d_m and id_m):
            continue
        cid, wd, wk = id_m.group(1), int(id_m.group(2)), int(id_m.group(3))
        weeks_map.setdefault(wk, []).append({"date": d_m.group(1), "contributionCount": counts.get(cid, 0), "weekday": wd})
    weeks = [{"contributionDays": sorted(weeks_map[w], key=lambda d: d["weekday"])} for w in sorted(weeks_map)]
    total = sum(d["contributionCount"] for w in weeks for d in w["contributionDays"])
    return {"totalContributions": total, "weeks": weeks}

def text(x, y, s, size, fill="#E2E8F0", anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" style="{FONT}">{s}</text>'

def save(name, h, body):
    os.makedirs("assets", exist_ok=True)
    frame = f'<path d="M28 2H998V{h-28}L972 {h-2}H2V28Z" fill="{BG}" stroke="{P}" stroke-width="2"/>'
    with open(f"assets/{name}.svg", "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {h}">{frame}{body}</svg>')

def activity(days):
    last = days[-30:]
    top = max(max(d["contributionCount"] for d in last), 1)
    pts = [(60 + i * 900 / max(len(last) - 1, 1), 230 - d["contributionCount"] / top * 150) for i, d in enumerate(last)]
    line = "M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    body = text(40, 48, "LAST 30 DAYS", 26, C) + text(960, 48, f"peak {top} per day", 20, "#94A3B8", "end")
    body += "".join(f'<path d="M60 {y}H960" stroke="#1E2A45"/>' for y in (80, 130, 180, 230))
    body += f'<path d="{line}L960 230L60 230Z" fill="{P}" opacity=".25"/>'
    body += f'<path d="{line}" fill="none" stroke="{C}" stroke-width="3" pathLength="100" stroke-dasharray="100"><animate attributeName="stroke-dashoffset" values="100;0;0" keyTimes="0;0.4;1" dur="7s" repeatCount="indefinite"/></path>'
    body += "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="{K}"/>' for x, y in pts)
    body += text(60, 264, last[0]["date"], 18, "#94A3B8") + text(960, 264, last[-1]["date"], 18, "#94A3B8", "end")
    save("activity", 290, body)

def contributions(weeks, total):
    shades = ["#141C33", "#3B1C7A", "#8B2CFF", "#00B8D4", "#00F5D4"]
    top = max(max(d["contributionCount"] for w in weeks for d in w["contributionDays"]), 1)
    step = 920 / len(weeks)
    body = text(40, 48, "CONTRIBUTION GRID", 26, C) + text(960, 48, f"{total} in the last year", 20, "#94A3B8", "end")
    for i, week in enumerate(weeks):
        for d in week["contributionDays"]:
            n = d["contributionCount"]
            level = 0 if n == 0 else min(4, 1 + int(n / top * 3.99))
            body += f'<rect x="{40 + i * step:.1f}" y="{74 + d["weekday"] * step:.1f}" width="{step-4:.1f}" height="{step-4:.1f}" rx="2" fill="{shades[level]}"/>'
    h = int(74 + 7 * step + 30)
    body += f'<rect x="40" y="68" width="4" height="{7*step+8:.0f}" fill="{K}"><animate attributeName="x" values="40;956;40" dur="8s" repeatCount="indefinite"/></rect>'
    save("contributions", h, body)

token = os.environ.get("GH_TOKEN")
try:
    cal = fetch(token) if token else fetch_public()
    activity([d for w in cal["weeks"] for d in w["contributionDays"]])
    contributions(cal["weeks"], cal["totalContributions"])
except Exception:
    for name in ("activity", "contributions"):
        if not os.path.exists(f"assets/{name}.svg"):
            save(name, 160, text(500, 88, "Awaiting first sync: run the Telemetry workflow", 24, C, "middle"))
