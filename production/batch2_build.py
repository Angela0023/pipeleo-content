"""Build descriptions (with chapters from the render timeline) for batch 2 and write meta_batch2.json."""
import sys, json
sys.path.insert(0, "/home/claude/pv"); sys.path.insert(0, "/home/claude/hub")
from make import make_film, VIDEOS
import scripts_text as S
from batch2_meta import V, LINKS, OFFER, ABOUT, TAGLINE, fit_tags, ytlen

def mmss(t): t = int(t); return f"{t // 60}:{t % 60:02d}"

out = {}
for k, m in V.items():
    film = make_film(k, "long"); tl = film.tl
    keys = [sc for sc, _ in getattr(S, k + "_LONG")]
    first = {}
    for si, txt, p, a, b in tl.sent:
        first.setdefault(si, a)
    chapters = []
    for si, key in enumerate(keys):
        t = 0 if si == 0 else first[si] - 0.3
        chapters.append(f"{mmss(t)} {m['chapters'][key]}")
    tags = fit_tags(k)
    learn = "\n".join("✅ " + x for x in m["learn"])
    desc = f"""{m['hook']}

{m['body']}

👉 Book a call: https://pipeleo.com

WHAT YOU'LL LEARN:

{learn}

CHAPTERS:

{chr(10).join(chapters)}

{ABOUT}

{OFFER}

{LINKS}

{TAGLINE}

💬 {m['question']}

{m['hashtags']}"""
    h = m["hashtags"].split()
    sdesc = f"""{m['short_desc']}

👉 https://pipeleo.com

{TAGLINE}

#Shorts {' '.join(h[:4])}"""
    fs = make_film(k, "short").tl.total
    out[k] = dict(id=m["id"], name=m["name"], title=m["title"], short_title=m["short_title"], desc=desc, short_desc=sdesc,
                  tags=", ".join(tags), taglen=ytlen(tags), kw=m["kw"], dur=mmss(tl.total), sdur=mmss(fs))
    assert "—" not in desc + sdesc + m["title"] + m["short_title"], k
json.dump(out, open("/home/claude/hub/meta_batch2.json", "w"), ensure_ascii=False, indent=1)
for k, v in out.items(): print(k, v["dur"], v["sdur"], v["taglen"], len(v["title"]), v["title"])
