# Run: python build.py   -> regenerates every page, sitemap.xml and robots.txt
import html, json, base64, os
EMBED = True  # True = put the news photos inside the HTML pages, so they show even if image files are missing
def asset(f):
    if not EMBED or not os.path.exists(f): return f
    return "data:image/jpeg;base64," + base64.b64encode(open(f, "rb").read()).decode()
e = html.escape
SITE = dict(name="Shaj News", tag="India and the world, every day", email="contact@yourdomain.com", url="https://yourdomain.com")
CATS = ["India", "World", "Sports", "Entertainment", "Politics", "Business", "Tech"]
# Newest first. Add your own posts here. slug = file name (letters, numbers, hyphens).
POSTS = [
 dict(slug="nyc-subway-attack-chef-liang-jie-cai", img="liang-jie-cai.jpg", thumb="liang-jie-cai-wide.jpg", alt="Portrait of Liang Jie Cai", cap="Liang Jie Cai, 42, a chef from Brooklyn. File photo.", img3="hospital-blurred.jpg", alt3="Blurred photo of a man in a hospital bed", cap3="Liang Jie Cai in hospital after the attack. Image blurred.", img2="suspects-blurred.jpg", alt2="Three blurred images of people wanted in connection with the attack", cap2="Images of the people sought in connection with the attack. Faces are blurred because the suspects are minors.", cat="World", title="Teens Charged With Murder After Fatal Attack on Chef in New York City Subway", date="2026-12-09", author="Shaj News Desk", summary="A 42-year-old Chinese immigrant chef died on 4 December, nine days after he was beaten on a Brooklyn subway platform. Two minors now face murder charges.", body=["Liang Jie Cai, a 42-year-old Chinese immigrant who worked as a chef in New York City, died on 4 December after being attacked on the subway on the night before Thanksgiving. He is also named in some reports as Jie Cai Liang.", "According to the New York Police Department, Liang was on his way home from work on 25 November when he was attacked on a D train in Sunset Park, Brooklyn. The assault carried on to the station platform, where he was punched, kicked and stomped on, and the attackers then left. He suffered severe head injuries and was taken to hospital in critical condition.", "Police arrested a 12-year-old boy and a 17-year-old boy, and later a teenage girl. After Liang's death, prosecutors raised the charges against the two boys to second-degree murder. The boy, who is now 13, faces his case in Family Court, and prosecutors have said they want the 17-year-old tried as an adult. The girl's attempted-murder charge was dropped after police said she was a bystander, and she now faces assault, gang assault and false impersonation charges. Police have not released the suspects' names because they are minors.", "Brooklyn's district attorney said the suspects were the aggressors and that Liang acted in self-defence. Officials have said the case is not being investigated as a hate crime, although some local leaders have called for that to be looked at.", "The killing has drawn strong public reaction. Vigils and demonstrations were held in several US cities, with marchers crossing the Brooklyn Bridge in New York, and the family has received public support. The case has also renewed debate about safety on the subway, which has seen a rise in felony assaults since 2019, and about how the justice system should handle very young suspects.", "The legal proceedings are continuing. This report is based on statements from the NYPD and the Brooklyn district attorney as reported by ABC News, CBS News and the Associated Press."]),
 dict(slug="bengaluru-spa-inspections", img="bengaluru-spa.jpg", thumb="bengaluru-spa-wide.jpg", imgwide=True, alt="Illustration of police officers speaking to a spa receptionist", cap="Representative image (AI-generated illustration). Not a photograph of the inspections.", cat="India", title="Bengaluru Police Inspect 1,154 Spas and Massage Parlours, Find 11 Safety Violations", date="2026-12-09", author="Shaj News Desk", summary="Police checked 1,154 spas and massage centres in a citywide drive. They found 11 violations of the Public Safety Act and issued notices to 91 establishments.", body=["Bengaluru City Police inspected 1,154 massage parlours and spas across the city in a special verification drive that began on Saturday, 28 November. Police said in a statement on Sunday that they found 11 violations of the Karnataka Public Safety (Measures) Enforcement Act and issued notices to 91 establishments.", "The checks covered all five police commissionerates in the city. According to reports, officers looked at licences and safety compliance, and at the status of foreign nationals working at the centres. Police also said they wanted to identify any organised criminal activity operating under the cover of spas.", "Reports break down part of the figures. The Central Division inspected 112 establishments, found four violations and issued four notices. The Anti-Rowdy Squad's separate checks reportedly found seven violations but did not issue notices. Together, these make up the 11 violations.", "Violations of the Act were found at about 1 per cent of the establishments inspected, while notices went to about 8 per cent. The reports published so far do not name the establishments or explain in detail what the notices cover.", "Legitimate centres that hold the required licences and follow the safety rules are not affected by such checks. Any establishment found operating illegally can face further action under the law.", "This report is based on a Bengaluru City Police statement as reported by Deccan Herald, The News Minute, The Hans India and Deccan Chronicle."]),
 dict(slug="india-top-story-sample", cat="India", title="Sample headline: write your top India story here", date="2026-12-05", author="Editorial Desk", summary="A one or two line summary that tells readers what happened and why it matters.", body=["Start with the most important fact: who, what, where and when. Keep the first paragraph short and clear.", "Add context in the second paragraph. Explain why the event matters and what happens next.", "Name your sources, such as an official statement, and keep quotes short and accurate."]),
 dict(slug="world-story-sample", cat="World", title="Sample headline: a global story that matters to Indian readers", date="2026-12-05", author="Editorial Desk", summary="Connect world events to what they mean for India, such as trade, jobs or travel.", body=["Global stories perform best when you explain the India angle early.", "Replace this sample text with your own reporting, in your own words."]),
 dict(slug="cricket-report-sample", cat="Sports", title="Sample headline: cricket match report or preview", date="2026-12-04", author="Sports Desk", summary="Scores, key moments and what the result means for the series or table.", body=["Lead with the result, then describe the turning point of the match.", "Add the key numbers and the next fixture so readers know what to watch."]),
 dict(slug="film-release-sample", cat="Entertainment", title="Sample headline: new film or OTT release", date="2026-12-04", author="Entertainment Desk", summary="Release date, cast, platform and what viewers can expect.", body=["Give the release date and platform first, then the cast and director.", "Use official posters or free images only."]),
 dict(slug="politics-explained-sample", cat="Politics", title="Sample headline: a political development explained simply", date="2026-12-03", author="Politics Desk", summary="Report facts, attribute claims to the person who made them, and keep opinion separate.", body=["Stick to verified facts and attribute every claim.", "Label any analysis clearly as opinion."]),
 dict(slug="business-update-sample", cat="Business", title="Sample headline: markets, prices or a company announcement", date="2026-12-03", author="Business Desk", summary="Explain numbers in plain language and say who is affected.", body=["Open with the number or decision that changed, then explain the impact on ordinary readers."]),
 dict(slug="tech-update-sample", cat="Tech", title="Sample headline: a gadget, app or AI update", date="2026-12-02", author="Tech Desk", summary="What is new, who can use it and how much it costs in India.", body=["Say what is new in the first line, then list price, availability and main features."]),
 dict(slug="local-update-sample", cat="India", title="Sample headline: a state or city news update", date="2026-12-02", author="Editorial Desk", summary="Local stories bring loyal readers. Cover your own state or city well.", body=["Local reporting is where a new site can beat bigger outlets. Add place names and official sources."]),
]
N = SITE["name"]
# ---- GOOGLE ADSENSE: leave empty until AdSense approves your site, then fill in and run build.py ----
ADS = dict(client="",            # your publisher ID, for example "ca-pub-1234567890123456"
           slot_home="",         # ad unit ID for homepage and category pages (numbers from AdSense)
           slot_article="",      # ad unit ID for inside articles
           slot_article_end="")  # optional second ad unit for the end of articles (falls back to slot_article)
def ad_script():
    return f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADS["client"]}" crossorigin="anonymous"></script>' if ADS["client"] else ""
def ad(slot):
    if not (ADS["client"] and slot): return ""
    return f'<div class="ad"><small>Advertisement</small><ins class="adsbygoogle" style="display:block" data-ad-client="{ADS["client"]}" data-ad-slot="{slot}" data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({{}});</script></div>'
PAGES = {
 "about": ("About us", f"<p>{N} brings you news from India and around the world, covering politics, sports, entertainment, business and technology. Every article is written by our team in our own words, with sources named.</p><p>Edit this page to say who runs the site and why you started it.</p>"),
 "editorial": ("Editorial policy", f"<h3>Accuracy</h3><p>We verify facts before publishing and name our sources.</p><h3>Original writing</h3><p>We do not copy content from other websites.</p><h3>Corrections</h3><p>If we get something wrong, we correct it and note the change. Write to {SITE['email']}.</p><h3>Opinion</h3><p>Opinion pieces are labelled clearly and kept separate from news.</p>"),
 "contact": ("Contact us", f"<p>For news tips, corrections, advertising or any other query, email <strong>{SITE['email']}</strong>.</p>"),
 "privacy": ("Privacy policy", "<p>This site may collect basic usage data through analytics tools and may show ads from third-party networks such as Google AdSense, which use cookies to serve ads based on your visits. You can manage ad personalisation in your Google account settings.</p><p>We do not sell personal information. If you contact us by email, we use your details only to reply. Replace this text with a policy that matches the tools you actually use.</p>"),
 "disclaimer": ("Disclaimer", "<p>The content on this site is for general information. We work to keep it accurate, but we make no guarantee that it is complete or current. Opinions in opinion pieces belong to their authors.</p>"),
}
slug = lambda c: c.lower()
hue = lambda c: (CATS.index(c) * 47 + 215) % 360
from datetime import date as D
fmt = lambda d: D.fromisoformat(d).strftime("%d %b %Y").lstrip("0")
def th(p):
    if p.get("img"): return f'<div class="thumb pt" style="background:url({asset(p.get("thumb",p["img"]))}) center/cover no-repeat;background-color:#1b0a42" role="img" aria-label="{e(p["alt"])}"></div>'
    return f'<div class="thumb" style="background:linear-gradient(135deg,hsl({hue(p["cat"])} 55% 38%),hsl({hue(p["cat"])} 60% 18%))" aria-hidden="true">{e(p["cat"])}</div>'
def figure(p):
    if p.get("img"): return f'<figure class="ph{" wide" if p.get("imgwide") else ""}"><img src="{asset(p["img"])}" alt="{e(p["alt"])}"><figcaption>{e(p["cap"])}</figcaption></figure>'
    return th(p)
def meta(p): return f'<span class="meta">{e(p["author"])}, {fmt(p["date"])}</span>'
def card(p): return f'<a class="card" href="{p["slug"]}.html">{th(p)}<div class="b"><span class="chip">{e(p["cat"])}</span><h3>{e(p["title"])}</h3><p>{e(p["summary"])}</p>{meta(p)}</div></a>'
def layout(fname, title, desc, body, active="", head="", script=""):
    full = N + " – India and world news" if fname == "index" else f"{title} – {N}"
    nav = "".join(f'<a href="{slug(c)}.html"{" class=on" if active == c else ""}>{c}</a>' for c in CATS)
    tick = "   |   ".join(e(p["title"]) for p in POSTS[:5])
    url = f'{SITE["url"]}/{"" if fname == "index" else fname + ".html"}'
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:site_name" content="{e(N)}"><meta property="og:image" content="{SITE["url"]}/logo.png">
<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="manifest" href="site.webmanifest"><meta name="theme-color" content="#1b0a42">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Source+Serif+4:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">{ad_script()}{head}</head><body>
<header class="top"><div class="wrap bar"><a class="brand" href="index.html" aria-label="{e(N)} home"><img src="logo-header.png" alt="{e(N)}" width="276" height="140"><small>{e(SITE["tag"])}</small></a>
<form class="s" action="search.html" role="search"><input name="q" type="search" placeholder="Search news" aria-label="Search news"><button type="submit">Search</button></form></div>
<nav class="cats" aria-label="Categories"><div class="wrap">{nav}</div></nav></header>
<div class="ticker"><div class="wrap"><b>LATEST</b><div class="m"><span>{tick}</span></div></div></div>
<main><div class="wrap">{body}</div></main>
<footer><div class="wrap"><div>© {D.today().year} {e(N)}. All rights reserved.</div><nav aria-label="Site pages"><a href="about.html">About</a><a href="editorial.html">Editorial policy</a><a href="contact.html">Contact</a><a href="privacy.html">Privacy policy</a><a href="disclaimer.html">Disclaimer</a></nav></div></footer>{script}</body></html>'''
def write(name, txt): open(name, "w", encoding="utf-8").write(txt)
# home
a, r = POSTS[0], POSTS[1:]
side = "".join(f'<a href="{p["slug"]}.html"><span class="chip">{e(p["cat"])}</span><h3>{e(p["title"])}</h3>{meta(p)}</a>' for p in r[:3])
secs = ""
for c in CATS[:4]:
    l = [p for p in POSTS if p["cat"] == c][:3]
    if l: secs += f'<h2 class="sec"><a href="{slug(c)}.html">{c}</a></h2><div class="grid">{"".join(map(card, l))}</div>'
home = f'<section class="hero"><a class="main" href="{a["slug"]}.html">{th(a)}<span class="chip" style="margin-top:12px;display:inline-block">{e(a["cat"])}</span><h2>{e(a["title"])}</h2><p>{e(a["summary"])}</p>{meta(a)}</a><div class="side">{side}</div></section><h2 class="sec">Latest news</h2><div class="grid">{"".join(map(card, r[3:]))}</div>{ad(ADS["slot_home"])}{secs}'
write("index.html", layout("index", "", "Latest news from India and around the world: sports, entertainment, politics, business and technology.", home))
# categories
for c in CATS:
    l = [p for p in POSTS if p["cat"] == c]
    b = f'<h1 style="font:800 34px var(--ui)">{c}</h1>' + (f'<div class="grid" style="margin-top:16px">{"".join(map(card, l))}</div>' if l else f'<p class="empty">No stories in {c} yet.</p>')
    b += ad(ADS["slot_home"])
    write(slug(c) + ".html", layout(slug(c), c + " news", f"Latest {c} news from {N}.", b, c))
# articles
for p in POSTS:
    rel = [x for x in POSTS if x["cat"] == p["cat"] and x is not p][:3]
    paras = [f"<p>{e(t)}</p>" for t in p["body"]]
    if p.get("img2"): paras.insert(3, f'<figure class="ph wide"><img src="{asset(p["img2"])}" alt="{e(p["alt2"])}"><figcaption>{e(p["cap2"])}</figcaption></figure>')
    if p.get("img3"): paras.insert(2, f'<figure class="ph"><img src="{asset(p["img3"])}" alt="{e(p["alt3"])}"><figcaption>{e(p["cap3"])}</figcaption></figure>')
    if len(paras) > 4: paras.insert(len(paras) - 1, ad(ADS["slot_article"]))
    b = f'<article class="art"><a class="chip" href="{slug(p["cat"])}.html">{e(p["cat"])}</a><h1>{e(p["title"])}</h1>{meta(p)}{figure(p)}<p class="lead">{e(p["summary"])}</p>{"".join(paras)}</article>{ad(ADS["slot_article_end"] or ADS["slot_article"])}'
    if rel: b += f'<h2 class="sec">More in {e(p["cat"])}</h2><div class="grid">{"".join(map(card, rel))}</div>'
    ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": p["title"], "datePublished": p["date"], "dateModified": p["date"], "author": {"@type": "Person", "name": p["author"]}, "publisher": {"@type": "Organization", "name": N, "logo": {"@type": "ImageObject", "url": SITE["url"] + "/icon-512.png"}}, "mainEntityOfPage": f'{SITE["url"]}/{p["slug"]}.html'}
    write(p["slug"] + ".html", layout(p["slug"], p["title"], p["summary"], b, p["cat"], f'<script type="application/ld+json">{json.dumps(ld)}</script>'))
# static pages
for k, (t, h) in PAGES.items():
    write(k + ".html", layout(k, t, f"{t} – {N}", f'<div class="page"><h1>{t}</h1>{h}</div>'))
# search (works offline, no server)
data = json.dumps([dict(u=p["slug"] + ".html", t=p["title"], s=p["summary"], c=p["cat"], x=" ".join(p["body"])) for p in POSTS])
js = '''<script>const D=%s;const q=(new URLSearchParams(location.search).get("q")||"").trim(),k=q.toLowerCase(),o=document.getElementById("out"),h=document.getElementById("sq");
const m=D.filter(p=>k&&(p.t+" "+p.s+" "+p.x).toLowerCase().includes(k));h.textContent=k?m.length+" result(s) for \\u201c"+q+"\\u201d":"Type a word in the search box.";
m.forEach(p=>{const a=document.createElement("a");a.href=p.u;a.innerHTML='<span class="chip"></span><h3></h3><p></p>';a.children[0].textContent=p.c;a.children[1].textContent=p.t;a.children[2].textContent=p.s;o.appendChild(a)});
if(k&&!m.length)o.innerHTML='<p class="empty">No stories match that search. Try a different word.</p>';</script>''' % data
write("search.html", layout("search", "Search", "Search news.", '<h1 style="font:800 30px var(--ui)">Search results</h1><p class="meta" id="sq"></p><div class="side" id="out"></div>', script=js).replace("<head>", '<head><meta name="robots" content="noindex">', 1))
# sitemap + robots
urls = [("", POSTS[0]["date"])] + [(slug(c) + ".html", POSTS[0]["date"]) for c in CATS] + [(p["slug"] + ".html", p["date"]) for p in POSTS] + [(k + ".html", POSTS[0]["date"]) for k in PAGES]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f'<url><loc>{SITE["url"]}/{u}</loc><lastmod>{d}</lastmod></url>\n' for u, d in urls) + "</urlset>\n")
write("robots.txt", f'User-agent: *\nAllow: /\n\nSitemap: {SITE["url"]}/sitemap.xml\n')
write("site.webmanifest", json.dumps({"name": N, "short_name": N, "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"}], "theme_color": "#1b0a42", "background_color": "#1b0a42", "display": "browser"}))
if ADS["client"]: write("ads.txt", "google.com, " + ADS["client"].replace("ca-", "") + ", DIRECT, f08c47fec0942fa0\n")
print("built", len(POSTS), "posts")
