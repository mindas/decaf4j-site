#!/usr/bin/env python3
"""
Writes features.html from the list of areas and screenshots below.

Each screenshot is images/features/NAME.png, 1440x900. Add or change one here, then run:

    python3 tools/features.py

The page's top bar and footer are taken from releases.html, so they stay the same as the other pages'.
"""
import html
from pathlib import Path

AREAS = [
    ("editing", "Writing Java", "The editor, and what it knows about your code.", [
        ("editor", "Java 28 with preview features",
         "decaf4j runs javac on your code as you type, so new syntax like value records just works."),
        ("errors", "Errors as you type",
         "Mistakes get a red underline. Hover over one to read javac's message."),
        ("completion", "Code completion",
         "Type a dot and pick from the methods that type actually has."),
        ("search-everywhere", "Search Everywhere",
         "Press Shift twice and type part of a class or file name."),
        ("keymap", "IntelliJ IDEA's keys",
         "The shortcuts are the ones IntelliJ IDEA uses. Change any of them in Settings."),
        ("settings-colours", "Colour schemes",
         "Pick a colour scheme, or copy one and change it."),
    ]),
    ("builds", "Projects and builds", "Open a Maven, Gradle or sbt project and its libraries come with it.", [
        ("build-import-ask", "Import a build",
         "Open a folder with a pom.xml, build.gradle or build.sbt and decaf4j offers to import it. Importing runs the "
         "project's build, so it asks first."),
        ("build-import", "Libraries",
         "decaf4j asks Maven, Gradle or sbt for the libraries, so it sees what your build sees. They are listed under "
         "External Libraries, and it reimports when a build file changes."),
        ("library-outline", "Library classes",
         "Ctrl+click into a library to read its source. A library without sources opens as an outline of its classes."),
    ]),
    ("git", "Git", "decaf4j uses the git and gh already on your machine.", [
        ("git-menu", "Git menu",
         "Commit, push, pull, switch branches, stash and open pull requests from here."),
        ("git-log", "Log",
         "Browse the history of one branch or all of them. Select commits to see what changed, or to squash them."),
        ("diff", "Diff",
         "Two versions side by side, with the changed words highlighted. When one side is your working copy, you can edit it "
         "right there."),
        ("merge", "Merge conflicts",
         "Yours on the left, theirs on the right, the result in the middle. Changes that don't clash go in with one click."),
    ]),
    ("agents", "Worktrees and agents", "Run several coding agents side by side, each in its own worktree.", [
        ("worktrees", "Worktrees",
         "One row per worktree: its branch, its changes and the agent running in it. When an agent is waiting for an answer, "
         "it says so here and in the status bar."),
        ("terminal", "Terminal",
         "A built-in terminal with full colour. Your tabs reopen with the project."),
    ]),
    ("run", "Run and debug", "Run a file on its own or through Maven or Gradle, and debug it.", [
        ("debugger", "Debugger",
         "Set breakpoints, step through the code and look inside variables. Type an expression to evaluate it."),
    ]),
    ("databases", "Databases", "A SQL client for PostgreSQL, MySQL and MariaDB.", [
        ("connection", "Connections",
         "decaf4j doesn't ship database drivers. It finds the ones already in your Maven cache, or you add the jar yourself."),
        ("db-query", "SQL console",
         "Write a query, press Ctrl+Enter, get a table of results."),
        ("db-plan", "Query plans",
         "See how the database runs a query. Red boxes are full table scans."),
    ]),
    ("tools", "Previews and monitoring", "Markdown and HTML previews, and a look at decaf4j's own CPU use.", [
        ("markdown-preview", "Markdown preview",
         "Switch a Markdown or HTML file to Preview to see it rendered, Mermaid diagrams included."),
        ("activity-monitor", "Activity Monitor",
         "Shows what is using CPU inside decaf4j. Untick background work you don't need."),
    ]),
]

SITE = Path(__file__).resolve().parent.parent
e = html.escape


def area(area_id, title, intro, shots):
    cards = []
    boxes = []
    for i, (name, heading, text) in enumerate(shots):
        if i > 0:
            previous = f'<a class="lb-prev" href="#shot-{shots[i - 1][0]}" aria-label="Previous screenshot">‹</a>'
        else:
            previous = '<span class="lb-prev"></span>'
        if i < len(shots) - 1:
            following = f'<a class="lb-next" href="#shot-{shots[i + 1][0]}" aria-label="Next screenshot">›</a>'
        else:
            following = '<span class="lb-next"></span>'
        image = f'<img src="images/features/{name}.png" alt="{e(heading)}" width="1440" height="900" loading="lazy">'
        cards.append(f'''          <figure class="feature" id="{name}">
            <a class="thumb" href="#shot-{name}">{image}</a>
            <figcaption><h3>{e(heading)}</h3><p>{e(text)}</p></figcaption>
          </figure>''')
        boxes.append(f'''        <div class="lightbox" id="shot-{name}" role="dialog" aria-label="{e(heading)}">
          <a class="lb-backdrop" href="#{name}" aria-label="Close"></a>
          {previous}
          <figure>
            {image}
            <figcaption><strong>{e(heading)}</strong> · {i + 1} of {len(shots)} in {e(title)}</figcaption>
          </figure>
          {following}
          <a class="lb-close" href="#{name}" aria-label="Close">×</a>
        </div>''')
    newline = "\n"
    return f'''      <section class="feature-cat" id="{area_id}">
        <h2>{e(title)}</h2>
        <p class="lead-left">{e(intro)}</p>
        <div class="feature-grid">
{newline.join(cards)}
        </div>
{newline.join(boxes)}
      </section>'''


def main():
    missing = [name for _, _, _, shots in AREAS for name, _, _ in shots if not (SITE / "images/features" / f"{name}.png").exists()]
    if missing:
        raise SystemExit("No screenshot for: " + ", ".join(missing))
    links = "\n".join(
        f'          <a href="#{area_id}">{e(title)}</a>'
        for area_id, title, _, _ in AREAS
    )
    areas = "\n".join(area(*a) for a in AREAS)
    body = f'''    <h1>Features</h1>
    <div class="features-layout">
      <nav class="cat-nav" aria-label="Feature areas">
{links}
      </nav>
      <div class="feature-cats">
{areas}
      </div>
    </div>
'''
    template = (SITE / "releases.html").read_text()
    start = template.index('  <main class="wrap page">\n') + len('  <main class="wrap page">\n')
    end = template.index("  </main>")
    page = template[:start] + body + template[end:]
    page = page.replace("</body>", '  <script src="features.js" defer></script>\n</body>')
    page = page.replace("<title>Releases · decaf4j</title>", "<title>Features · decaf4j</title>")
    page = page.replace(
        'content="decaf4j releases and downloads."',
        'content="What decaf4j does, with screenshots: Java editing, git, worktrees and agents, debugging, databases and more."',
    )
    page = page.replace('<a href="releases.html" aria-current="page">', '<a href="releases.html">')
    page = page.replace('<a href="features.html">', '<a href="features.html" aria-current="page">')
    (SITE / "features.html").write_text(page)
    rules = ",\n".join(f'.features-layout:has(#{a}:target, #{a} :target) .cat-nav a[href="#{a}"]' for a, *_ in AREAS)
    css = (SITE / "style.css").read_text()
    if rules not in css:
        print("style.css marks the chosen area's link per area; update those two rules to:\n" + rules)


if __name__ == "__main__":
    main()
