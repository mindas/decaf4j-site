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
    ("editing", "Writing Java", "An editor that understands Java 28, with the keys you know.", [
        ("editor", "Java 28, preview features on",
         "Value records, sealed types and pattern switches are understood as you type, because javac itself analyses the code."),
        ("errors", "Errors as you type",
         "Each file is checked in the background. Errors are underlined, counted in the status bar, and explained when you point at them."),
        ("completion", "Code completion",
         "Completion knows the types: it offers the members of what comes before the dot, with their parameters and return types."),
        ("search-everywhere", "Search Everywhere",
         "Press Shift twice to find a class or a file by name. Other worktrees' copies are left out unless you ask for them."),
        ("keymap", "IntelliJ IDEA's keys",
         "Every action has the keys IntelliJ IDEA gives it on your system, and you can change any of them."),
        ("settings-colours", "Colour schemes",
         "decaf4j's own colour schemes, with a preview of the editor, the console and git's colours. Copy one to make your own."),
    ]),
    ("git", "Git", "Git through the git and gh you have installed: nothing is reimplemented.", [
        ("git-menu", "Everything in the Git menu",
         "Commit, push, pull, branches, stashes, worktrees, pull requests, history and blame."),
        ("git-log", "Log",
         "The commits of one branch or all of them, each with its changes, and Squash for a run of commits."),
        ("diff", "Side-by-side diff",
         "Changed lines and the words within them. The side you can change is the file itself, so you edit and save in place."),
        ("merge", "Three-way merge",
         "Yours on the left, theirs on the right and the result between. Changes that don't conflict are applied in one click."),
    ]),
    ("agents", "Worktrees and agents", "Several coding agents at once, each in its own worktree and terminal.", [
        ("worktrees", "Worktrees and their agents",
         "Every worktree with its branch, base, changes and agent. An agent that asks something shows as Needs you, in the list and in "
         "the status bar."),
        ("terminal", "A terminal of its own",
         "xterm-compatible, with 256 colours and true colour. Terminal tabs come back when the project opens again."),
    ]),
    ("run", "Run and debug",
     "Run a file as it is or in its project's build, and debug it with the JDK's own debugger interface.", [
        ("debugger", "Debugger",
         "Breakpoints, stepping, the stack and variables, with records shown field by field, and expressions to evaluate."),
    ]),
    ("databases", "Databases", "PostgreSQL, MySQL and MariaDB, through the JDBC driver you choose.", [
        ("connection", "Connections",
         "decaf4j comes with no drivers: it points to the download and finds driver jars in Maven's cache. Passwords stay out of the "
         "project."),
        ("db-query", "SQL consoles",
         "Run SQL against a connection and browse its tables. Results say how long the server took."),
        ("db-plan", "Query plans",
         "EXPLAIN and EXPLAIN ANALYZE drawn as a diagram, coloured by how each table is read. Choose a step to see what the server said "
         "of it."),
    ]),
    ("tools", "Previews and monitoring",
     "Previews for the documents next to your code, and a view of where decaf4j's CPU goes.", [
        ("markdown-preview", "Markdown and HTML previews",
         "Live previews of Markdown and HTML, with Mermaid diagrams drawn as GitHub draws them."),
        ("activity-monitor", "Activity Monitor",
         "What decaf4j spends CPU on, by kind of work and project. Background work you don't need can be switched off."),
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
        f'          <a href="#{area_id}"><span>{e(title)}</span><span class="count">{len(shots)}</span></a>'
        for area_id, title, _, shots in AREAS
    )
    areas = "\n".join(area(*a) for a in AREAS)
    body = f'''    <h1>Features</h1>
    <p class="lead-left">What decaf4j does, with screenshots. Choose an area; click a screenshot to see it full size.</p>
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
