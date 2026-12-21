# decaf4j-site

The website of [decaf4j](https://github.com/mindas/decaf4j): plain static HTML and CSS, served by GitHub Pages from the
root of `main`.

| Page | File |
|---|---|
| Home | `index.html` |
| Releases | `releases.html` |
| Changelog | `changelog.html` |
| Contributors | `contributors.html` |

Every page has the same top bar and footer, written out in each file: a change to one goes into all four.

- **A release:** add a `<section class="release">` at the top of `releases.html`. A commented-out example is there.
  Its notes go in `changelog.html`: rename the "Unreleased" section to the version, with `id="vX.Y.Z"`, and start a
  new "Unreleased" above it.
- **A contributor:** save their GitHub avatar at 192 px as `images/contributors/LOGIN.png`
  (`https://avatars.githubusercontent.com/LOGIN?s=192`), and add a card to `contributors.html`, in alphabetical
  order. The site keeps its own copies of images and loads nothing from other sites.

The logo and icons come from decaf4j's `assets/logo` and `resources/decaf4j`; the screenshots are of decaf4j itself.
To see a change before pushing it, open the page in a browser.
