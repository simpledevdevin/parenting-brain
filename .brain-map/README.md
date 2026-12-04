# Brain map builder

Builds the interactive 3D "Parenting Brain Map" page from this repo and its git history.

    python3 -I .brain-map/build.py

It writes `.brain-map/dist/index.html` (not committed). The page shows only file names, links,
word counts, `##` headings, the one-line summaries in `wiki/index.md`, and the titles and
takeaways of links saved on the Resources page, so it follows the vault's privacy rules as long
as the wiki does. A scheduled task rebuilds and republishes it every Sunday evening.
