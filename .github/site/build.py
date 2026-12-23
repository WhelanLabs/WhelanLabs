"""Makes whelanlabs.com from this repository's Markdown pages. The pages' words are theirs; only the menu, the footer
and the "Page not found" page are written here.
Usage: python3 .github/site/build.py OUTPUT_FOLDER [INDEXNOW_NOTICE_FILE]   (needs pandoc)"""
import html, json, os, re, shutil, subprocess, sys
from pathlib import Path

SITE, REPO = "https://whelanlabs.com", "https://github.com/WhelanLabs/WhelanLabs"
KEY = "7c1f0b5e94d24a6f8e3b2d6a90c75f18"  # for IndexNow, which looks for it on the site; public by design, not a secret
TERMS = SITE + "/#about-these-pages"  # the licence with its exceptions, and what each status means
HERE = Path(__file__).resolve().parent
ROOT, OUT = HERE.parent.parent, Path(sys.argv[1]).resolve()
esc = lambda s: html.escape(s, quote=True)


def address(name):
    """README.md -> /, projects/x/README.md -> /projects/x/, journal/y.md -> /journal/y/"""
    return ("/" + re.sub(r"(README)?\.md$", "", name).rstrip("/") + "/").replace("//", "/")


def plain(md):
    md = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", md)
    md = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", md)
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", md)).strip()


def summary(name, text, fields):
    """The page's own main point, led by its status when that is a caution; or the front page's words about a project;
    or whole sentences from the page's first paragraph."""
    if fields.get("Main point"):
        caution = fields["Status"].strip() + ": " if fields["Status"].strip() in ("Idea", "Speculation", "Fiction") else ""
        return caution + plain(fields["Main point"])
    front = re.search(r"^### \[[^\]]*\]\(" + re.escape(name) + r"\)\n\n(.+)$", (ROOT / "README.md").read_text(encoding="utf-8"), re.M)
    first = front.group(1) if front else next(p for p in text.split("\n\n")[1:] if p.strip() and not re.match(r"\s*(#|-|\||!|\*[^*])", p))
    out = ""
    for s in re.split(r"(?<=[.?!]) (?=[A-Z])", plain(first)):
        if out and len(out) + len(s) > 300:
            break
        out = (out + " " + s).strip()
    return out


def read(name):
    text = (ROOT / name).read_text(encoding="utf-8")
    fields = dict(re.findall(r"^- \*\*([^*:]+):\*\* *(.*)$", text.split("\n## ")[0], re.M))
    return dict(name=name, text=text, title=plain(text.split("\n", 1)[0].lstrip("# ")), url=address(name),
                date=fields.get("Date", "").strip(), status=fields.get("Status", "").strip(),
                credit=plain(fields.get("Who did what", "")), about=summary(name, text, fields))


def body(page, pages):
    pandoc = lambda text, *how: subprocess.run(["pandoc", *how], input=text, capture_output=True, text=True, check=True).stdout
    parsed = pandoc(page["text"], "-f", "gfm+tex_math_dollars", "-t", "json")
    if re.search(r'"t":"Raw(Block|Inline)"', parsed):  # GitHub would remove a script; here it would run
        sys.exit(f"{page['name']}: HTML inside the Markdown is not allowed")
    h = pandoc(parsed, "-f", "json", "-t", "html", "--mathml", "--wrap=none")
    here = os.path.dirname(page["name"])

    def link(m):
        attr, target = m.groups()
        if re.match(r"https?://|#", target):
            return m.group(0)
        path, _, mark = target.partition("#")
        path = os.path.normpath(os.path.join(here, path))
        new = pages[path]["url"] if path in pages else "/" + path
        assert path in pages or (ROOT / path).is_file(), (page["name"], target)
        return f'{attr}="{new}{"#" + mark if mark else ""}"'
    h = re.sub(r'\b(href|src)="([^"]*)"', link, h)
    h = h.replace("<table", '<div class="table"><table').replace("</table>", "</table></div>")
    if page["date"]:
        h = h.replace("<ul>", '<ul class="facts">', 1)
    return h


def trail(page, pages):
    """Where the page is: the front page, then the project or journal it belongs to."""
    parts = [("John Whelan", "/")]
    if page["url"] != "/":
        section = page["name"].split("/")[0]
        parts.append(("Projects", "/#projects") if section == "projects" else ("John's Journal", "/journal/"))
        top = os.path.dirname(page["name"]) + "/README.md"
        if section == "projects" and page["name"] != top:
            parts.append((pages[top]["title"].split(":")[0], pages[top]["url"]))
    return [p for p in parts if p[1] != page["url"]]


def facts_for_search(page):
    me = {"@type": "Person", "name": "John Whelan", "url": SITE + "/", "sameAs": ["https://github.com/WhelanLabs"]}
    d = {"@context": "https://schema.org", "@type": {"": "WebPage", "Fiction": "ShortStory"}.get(page["status"], "Article"), "headline": page["title"],
         "name": page["title"], "description": page["about"], "url": SITE + page["url"], "author": me, "inLanguage": "en",
         "license": TERMS}
    if page["date"]:
        d.update(datePublished=page["date"], genre=page["status"], creditText=page["credit"])
    return json.dumps(d, ensure_ascii=False).replace("</", "<\\/")


def write(page, pages):
    front = page["url"] == "/"
    title = page["title"] if front else page["title"] + " | John Whelan" + (", " + page["date"][:4] if page["date"] else "")
    crumbs = " <span>/</span> ".join(f'<a href="{u}">{esc(t)}</a>' for t, u in trail(page, pages))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(page['about'])}">
<meta name="author" content="John Whelan">
<link rel="canonical" href="{SITE}{page['url']}">
<link rel="alternate" type="text/markdown" href="/{page['name']}">
<link rel="license" href="{TERMS}">
<link rel="icon" type="image/svg+xml" href="/images/john.svg">
<link rel="stylesheet" href="/style.css">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(page['about'])}">
<meta property="og:url" content="{SITE}{page['url']}">
<meta property="og:type" content="{'article' if page['date'] else 'website'}">
<script type="application/ld+json">{facts_for_search(page)}</script>
</head>
<body>
<header><a class="me" href="/">John Whelan</a><nav><a href="/#projects">Projects</a> <a href="/journal/">John's Journal</a></nav></header>
<main>
{'' if front else f'<p class="trail">{crumbs}</p>'}
{body(page, pages)}</main>
<footer><p>John Whelan. <a href="/#about-these-pages">How these pages are made, and how to reuse them</a>. <a href="{REPO}/blob/main/{page['name']}">This page on GitHub</a></p></footer>
</body>
</html>
"""


def main():
    names = sorted(str(p.relative_to(ROOT)) for d in (".", "projects", "journal")
                   for p in (ROOT / d).glob("*.md" if d == "." else "**/*.md"))
    pages = {n: read(n) for n in names}
    if OUT.exists():
        if not (OUT / "sitemap.xml").is_file():
            sys.exit(f"{OUT} is not a site this script made, so it is left alone")
        shutil.rmtree(OUT)
    for p in pages.values():
        folder = OUT / p["url"].strip("/")
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(write(p, pages), encoding="utf-8")
        (OUT / p["name"]).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / p["name"], OUT / p["name"])
    shutil.copytree(ROOT / "images", OUT / "images")
    shutil.copy(HERE / "style.css", OUT / "style.css")
    # the front page's order, then anything it doesn't list
    order = [os.path.normpath(x.split("#")[0]) for x in re.findall(r"\]\(([^)\s]+)\)", pages["README.md"]["text"])]
    order = ["README.md"] + list(dict.fromkeys(x for x in order if x in pages))
    order += [n for n in names if n not in order]
    urls = [SITE + pages[n]["url"] for n in order]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                     + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    f = pages["README.md"]
    line = lambda n: (f"- [{pages[n]['title']}]({SITE}/{n})" + (f" ({pages[n]['status'].lower()})" if pages[n]["status"] else "")
                      + f": {re.sub('^(Idea|Speculation|Fiction): ', '', pages[n]['about'])}\n")
    made = f["text"].split("## About these pages\n\n")[1].strip()
    (OUT / "llms.txt").write_text(f"# {f['title']}\n\n> {f['about']}\n\n## About these pages\n\n{made}\n" + "".join(
        f"\n## {t}\n\n" + "".join(line(n) for n in order if n.startswith(d + "/")) for t, d in
        (("Projects", "projects"), ("John's Journal", "journal"))), encoding="utf-8")
    (OUT / f"{KEY}.txt").write_text(KEY, encoding="utf-8")
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(json.dumps({"host": SITE.split("//")[1], "key": KEY, "urlList": urls}), encoding="utf-8")
    lost = {"name": "README.md", "text": "# Page not found\n\nThe [front page](README.md) lists everything here.\n",
            "title": "Page not found", "url": "/404.html", "date": "", "status": "", "about": "Page not found"}
    page = re.sub(r'<link rel="(canonical|alternate|license)"[^>]*>\n|<meta (property|name="(author|description)")[^>]*>\n|<script.*?</script>\n'
                  r'|<p class="trail">.*?</p>\n| <a href="[^"]*">This page on GitHub</a>', "", write(lost, pages))
    (OUT / "404.html").write_text(page.replace("<title>", '<meta name="robots" content="noindex">\n<title>'), encoding="utf-8")
    print(len(pages), "pages in", OUT)


main()
