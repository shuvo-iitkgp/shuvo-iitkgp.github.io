
"""Build the workbench and its legacy URL aliases as a GitHub Pages artifact."""

from datetime import date
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re
import shutil
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET

from jinja2 import Environment, FileSystemLoader, select_autoescape
from markdown_it import MarkdownIt
import yaml

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
OUTPUT = ROOT / "_site"
NAVIGATION = [
    ("Home", "/"), ("Research", "/research/"), ("Engineering", "/engineering/"),
    ("Publications", "/publications/"), ("Playground", "/playground/"),
    ("Notebook", "/notebook/"), ("Teaching", "/teaching/"), ("About", "/about/"),
]

markdown = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"])
env = Environment(loader=FileSystemLoader(SITE / "templates"), autoescape=select_autoescape())


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


env.filters["slug"] = slug


def read_markdown(path):
    _, header, body = re.split(r"^---[ 	]*$", path.read_text(encoding="utf-8-sig"), maxsplit=2, flags=re.MULTILINE)
    data = yaml.safe_load(header)
    data["title"] = data["title"].strip()
    # Resolve internal Liquid links retained in migrated Markdown.
    body = re.sub(r"""\{\{\s*['"](/[^'"]+)['"]\s*\|\s*relative_url\s*\}\}""",
                  lambda match: match[1], body)
    tokens = markdown.parse(body.strip() + "\n")
    anchors = set()
    for index, token in enumerate(tokens):
        if token.type == "heading_open":
            base = slug(tokens[index + 1].content) or "section"
            anchor = base
            suffix = 2
            while anchor in anchors:
                anchor = f"{base}-{suffix}"
                suffix += 1
            token.attrSet("id", anchor)
            anchors.add(anchor)
    data["body"] = markdown.renderer.render(tokens, markdown.options, {})
    data["description"] = re.sub(r"<[^>]+>", "", data.get("excerpt", "")).strip()
    return data


def read_collection(folder, parent, section):
    pages = []
    for path in sorted((ROOT / folder).glob("*.md")):
        page = read_markdown(path)
        page.setdefault("permalink", f"/{folder[1:]}/{path.stem}/")
        page.update(path=page["permalink"], key=path.stem, article=True, section=section, parent=parent)
        pages.append(page)
    return sorted(pages, key=lambda page: (page.get("date", date.min), page["key"]), reverse=True)


def write_page(route, html):
    relative = route.removeprefix("/")
    path = OUTPUT / (relative + "index.html" if route.endswith("/") else relative)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8", newline="\n")


def xml_file(name, root):
    ET.ElementTree(root).write(OUTPUT / name, encoding="utf-8", xml_declaration=True)


def write_metadata(profile, posts, routes):
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for route in sorted(routes):
        ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = profile["url"] + route
    xml_file("sitemap.xml", sitemap)

    feed = ET.Element("feed", xmlns="http://www.w3.org/2005/Atom")
    url = profile["url"]
    ET.SubElement(feed, "title").text = f"Notebook · {profile['name']}"
    ET.SubElement(feed, "id").text = url + "/notebook/"
    ET.SubElement(feed, "link", href=url + "/notebook/")
    ET.SubElement(feed, "link", href=url + "/feed.xml", rel="self")
    ET.SubElement(feed, "updated").text = f"{posts[0]['date']}T00:00:00Z"
    ET.SubElement(ET.SubElement(feed, "author"), "name").text = profile["name"]
    for post in posts:
        entry = ET.SubElement(feed, "entry")
        ET.SubElement(entry, "title").text = post["title"]
        ET.SubElement(entry, "id").text = url + post["path"]
        ET.SubElement(entry, "link", href=url + post["path"])
        ET.SubElement(entry, "updated").text = f"{post['date']}T00:00:00Z"
    xml_file("feed.xml", feed)
    (OUTPUT / "robots.txt").write_text(f"User-agent: *\nSitemap: {url}/sitemap.xml\n", encoding="utf-8")


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()
        self.anchors = set()

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if attrs.get("id"):
            self.anchors.add(attrs["id"])
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.add(attrs[key])


def verify_links(routes, canonical_url):
    """Validate generated routes, anchor targets, and shipped assets."""
    parsed = {}
    for route in routes:
        path = OUTPUT / (route[1:] + "index.html" if route.endswith("/") else route[1:])
        parser = PageLinks()
        parser.feed(path.read_text(encoding="utf-8"))
        parsed[route] = parser
    errors = []
    for route, document in parsed.items():
        for raw_link in document.links:
            link = urlsplit(raw_link)
            if link.netloc and link.netloc != urlsplit(canonical_url).netloc:
                continue
            if link.scheme and not link.netloc:
                continue
            target = unquote(link.path) or route
            if not target.startswith("/"):
                errors.append(f"{route}: relative link {raw_link}")
                continue
            file = OUTPUT / target.lstrip("/")
            if not file.is_file() and not (file / "index.html").is_file():
                errors.append(f"{route}: missing {raw_link}")
            fragment = unquote(link.fragment)
            if fragment and target in parsed and fragment not in parsed[target].anchors:
                errors.append(f"{route}: missing anchor {raw_link}")
    if errors:
        raise ValueError("\n".join(sorted(errors)))
    print(f"Verified internal links and assets across {len(routes)} HTML routes.")


def build():
    if OUTPUT.resolve() != OUTPUT:
        raise RuntimeError("The build output must be a local directory, not a link.")
    OUTPUT.mkdir(exist_ok=True)
    # Only generated content belongs in this directory. A clean output catches stale links.
    for path in OUTPUT.iterdir():
        if path.is_symlink() or not path.is_dir():
            path.unlink()
        else:
            shutil.rmtree(path)
    shutil.copytree(ROOT / "images", OUTPUT / "images",
                    ignore=shutil.ignore_patterns("waypoint-red-car-topk.png", "waypoint-center-crop-loss.png"))
    for folder in ("files", "talkmap"):
        shutil.copytree(ROOT / folder, OUTPUT / folder)
    shutil.copytree(SITE / "static", OUTPUT, dirs_exist_ok=True)
    wasm = ROOT / "playground" / "pkg"
    wasm_available = (wasm / "workbench_search.js").is_file() and (wasm / "workbench_search_bg.wasm").is_file()
    if wasm_available:
        shutil.copytree(wasm, OUTPUT / "assets" / "site" / "wasm")
    (OUTPUT / ".nojekyll").touch()

    profile = yaml.safe_load((SITE / "content/profile.yml").read_text(encoding="utf-8"))
    work = yaml.safe_load((SITE / "content/work.yml").read_text(encoding="utf-8"))
    for project in work:
        project.setdefault("path", f"/engineering/{project['id']}/")
    work_by_id = {project["id"]: project for project in work}
    featured_work = [project for project in work if project.get("featured")]
    additional_work = [project for project in work if not project.get("featured")]
    topics = yaml.safe_load((SITE / "content/topics.yml").read_text(encoding="utf-8"))
    posts = read_collection("_posts", "/notebook/", "Notebook")
    publications = read_collection("_publications", "/publications/", "Publications")
    projects = read_collection("_portfolio", "/portfolio/", "Engineering")
    hackathons = read_collection("_hackathons", "/hackathons/", "Engineering")
    for paper in publications:
        paper.update(profile["publications"][paper["key"]])

    context = dict(profile=profile, work_by_id=work_by_id, featured_work=featured_work,
                   additional_work=additional_work, topics=topics, posts=posts,
                   publications=publications, navigation=NAVIGATION)
    routes = {}
    aliases = {
        "/about.html": "/about/", "/resume": "/cv/", "/resume-json": "/cv/",
        "/cv-json/": "/cv/", "/wordpress/blog-posts/": "/notebook/",
        "/year-archive/": "/notebook/", "/files/cv.pdf": profile["cv"],
        "/page-archive/": "/sitemap/", "/collection-archive/": "/sitemap/",
        "/categories/": "/notebook/", "/tags/": "/notebook/",
        "/archive-layout-with-content/": "/sitemap/", "/non-menu-page/": "/sitemap/",
        "/markdown/": "/notebook/",
        "/posts/2025/10/hackathon-lessons/": "/notebook/",
        "/posts/2025/10/books-that-shaped-me/": "/notebook/",
        "/posts/2025/11/teaching-humanoids-twist2/": "/notebook/",
        "/posts/2025/11/why-language-models-hallucinate/": "/notebook/",
        "/posts/2025/11/llm-influence-fact-tracing/": "/notebook/",
        "/talks/": "/research/", "/talkmap.html": "/research/",
    }

    def render(page, template, **page_context):
        path = page["path"]
        if path in routes or path in aliases:
            raise ValueError(f"Duplicate route: {path}")
        routes[path] = page
        write_page(path, env.get_template(template).render(page=page, **context, **page_context))

    def listing(path, title, section, **options):
        render(dict(path=path, title=title, section=section, **options), "list.html")

    render(dict(path="/", title="Subhajit Bag · A Researcher’s Workbench", section="Home"), "home.html")
    for name in ("research", "about", "teaching"):
        page = read_markdown(SITE / f"content/{name}.md")
        page.update(path=f"/{name}/", section=page["title"], embedded_title=True)
        render(page, "article.html")

    render(dict(path="/topics/", title="Explore by topic"), "topics.html")
    render(dict(path="/playground/", title="Top-K Search Playground", section="Playground", wasm_available=wasm_available,
                description="Compare three exact search algorithms using real measurements from a Rust and WebAssembly demo."), "playground.html")
    project_paths = {project["path"] for project in projects}
    work_paths = {project["path"] for project in work}
    other_projects = [project for project in projects if project["path"] not in work_paths]
    listing("/engineering/", "Engineering", "Engineering",
            intro="I build and evaluate infrastructure, retrieval systems, and AI agents.",
            show_work=True, show_additional_work=True, items=other_projects,
            items_heading="Other projects", more=[("Hackathons", "/hackathons/"), ("CV", "/cv/")])
    for project in work:
        if project["path"] not in project_paths:
            render(dict(path=project["path"], title=project["title"], section="Engineering",
                        description=project["contribution"]), "project-detail.html", project=project)
    listing("/publications/", "Publications", "Publications", items=publications)
    listing("/notebook/", "Notebook", "Notebook",
            intro="My notes on research papers, machine learning, and engineering experiments.",
            items=posts, more=[("Browse by topic", "/topics/"), ("Atom feed", "/feed.xml")])
    listing("/portfolio/", "Projects", "Engineering", show_work=True, items=other_projects,
            items_heading="Other projects", more=[("All engineering work", "/engineering/")])
    listing("/hackathons/", "Hackathons", "Engineering", items=hackathons)
    for item in posts + publications + projects + hackathons:
        render(item, "article.html")
        for old_path in item.get("redirect_from", []):
            aliases[old_path] = item["path"]

    cv = read_markdown(SITE / "content/cv.md")
    cv.update(path="/cv/", section="CV")
    render(cv, "cv.html")
    terms = read_markdown(ROOT / "_pages/terms.md")
    terms.update(path=terms["permalink"], noindex=True)
    terms["body"] = re.sub(r"\{%.*?%\}", "", terms["body"], flags=re.DOTALL)
    render(terms, "article.html")

    not_found = dict(path="/404.html", title="Page not found", noindex=True,
                     body='<p><a href="/">Home</a> · <a href="/sitemap/">Sitemap</a></p>')
    render(not_found, "article.html")
    listing("/sitemap/", "Sitemap", "", items=[routes[path] for path in sorted(routes) if not routes[path].get("noindex")])

    # Starter-theme example talks and teaching entries are historical URLs.
    for folder, destination in (("_talks", "/research/"), ("_teaching", "/teaching/")):
        for path in (ROOT / folder).glob("*.md"):
            route = read_markdown(path)["permalink"]
            aliases[route] = destination
            aliases[route + "/"] = destination
    # A local PDF alias avoids a redirect masquerading as application/pdf.
    for name in ("cv.pdf", "SubhajitBag_CV.pdf"):
        shutil.copyfile(OUTPUT / profile["cv"].lstrip("/"), OUTPUT / "files" / name)
    aliases.pop("/files/cv.pdf")
    for path, destination in aliases.items():
        # Extensionless GitHub Pages routes are represented by directory index files.
        route = path if path.endswith(("/", ".html")) else path + "/"
        if not (OUTPUT / destination.lstrip("/") / "index.html").is_file():
            raise ValueError(f"Alias destination missing: {destination}")
        target = escape(destination, quote=True)
        canonical = escape(profile["url"] + destination, quote=True)
        write_page(route, '<!doctype html><html lang="en"><head><meta charset="utf-8">'
                   '<title>Page moved</title><meta name="robots" content="noindex">'
                   f'<link rel="canonical" href="{canonical}">'
                   '</head><body><script>location.replace('
                   f'{destination!r} + location.search + location.hash);</script>'
                   f'<p>This page has moved. <a href="{target}">Open the current page</a>.</p></body></html>')
    indexable = [path for path, page in routes.items() if not page.get("noindex")]
    write_metadata(profile, posts, indexable)
    verify_links(routes, profile["url"])
    print(f"Built {len(routes)} pages and {len(aliases)} legacy aliases in {OUTPUT}.")


if __name__ == "__main__":
    build()
