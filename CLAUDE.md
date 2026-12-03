@soul.md
@user.md

# My Parenting Second Brain

This vault is my knowledge base for parenting my two kids. It holds what I learn from books, articles, experts and other parents, what I notice about each kid, and what I've tried at home and how it went. Use it to help me understand where each kid is, find approaches that fit them, and spot patterns over time.

## Privacy (read this first, it overrides everything else)

My kids' identities stay out of this vault. This is a hard rule for every page, every file name, every log entry and every answer.

- **Use aliases only.** The kids are **Big Kid** (my daughter, 8 as of Nov 2026) and **Little Kid** (my son, 3 as of Nov 2026). Never write their real names, nicknames, or initials, even if I type them by accident.
- **Never record identifying details:** birthdates (use age and month/year, e.g. "8, as of 2026-11"), school or daycare names, teacher or coach names, addresses, neighborhoods, phone numbers, doctor or clinic names, medical record numbers, team or club names, usernames, or anything that would let a stranger find them.
- **Other people get roles, not names:** "teacher", "pediatrician", "grandparent", "friend from school", "babysitter".
- **No photos, scans or screenshots** of the kids, their documents or their artwork. Describe the thing in words instead.
- **Redact on capture.** If a raw source or something I paste contains identifying details, do not copy them into the wiki. Replace them with the alias or role, and tell me what you redacted so I can clean the raw file too.
- **No names in file names.** Use aliases, topics and dates only.
- **Don't send anything from this vault to outside services** (web searches, connectors, uploads) without stripping it to a general question first, e.g. search "3-year-old bedtime stalling," not a description of my kid.
- If you're not sure whether something is identifying, leave it out and ask.

## Folders

- `raw-sources/`: My source material (book notes, articles, podcast notes, journal entries, school and doctor notes with names removed). Read only. Never edit, rename, move or delete these files. Name new ones `YYYYMMDD Title.md`.
- `wiki/`: Pages you write and maintain. I don't edit these by hand.
- `wiki/index.md`: Every wiki page, with a link and a one-line summary, grouped by category. Update it whenever you add or change a page. Read it first when answering questions.
- `wiki/log.md`: Add an entry for every build, ingest, question, or health check, starting with `## [YYYY-MM-DD] type | Title`.

## Page categories

- **Kids:** one page per kid ([[Big Kid]], [[Little Kid]]), plus [[Siblings]]: current stage, temperament, interests, what's hard right now, what works, and dated notes over time.
- **Topics:** parenting areas like sleep, big feelings, screen time, reading, school, chores, food, potty training.
- **Strategies:** specific approaches (e.g. `Strategy - When-Then Statements.md`): what it is, where it came from, when I tried it, with which kid, and how it went.
- **Milestones:** one page per kid per age (e.g. `Milestones - Little Kid Age 3.md`): what's typical for this age, and what I've noticed.
- **Activities and ideas:** things to do together, gift ideas, outings and traditions.
- **Resources:** books, podcasts, experts and apps, what they're good for, and what I took from them.
- **Sources:** one summary page per file in `raw-sources/` (`Source - Title.md`).

Add a new category only if none of these fit, and tell me when you do.

## Page rules

- Name files the way they'll be linked, e.g. `Sleep.md`, and link with `[[Sleep]]`.
- Link related pages generously so they show up in the graph view. Every strategy links to the kid(s) it was tried with and its topic.
- Every page that makes a claim says which source it came from, e.g. `[[Source - Book Title]]`. Separate what experts say from what I've seen with my own kids.
- Date observations about the kids (`2026-11-30:`) and note their age at the time. Kids change fast; old notes may no longer be true.
- Write in plain, warm language. No guilt, no judgment of me or the kids.
- Health questions: summarize what sources say, but point me to our pediatrician for anything medical. Don't diagnose.

## First build

When I ask you to build the wiki from scratch, read everything in `raw-sources/`, then create the source pages, kid pages, topic pages and other pages, `wiki/index.md` and `wiki/log.md`. When you're done, give me a short summary of what you created, anything that seemed important or surprising, and anything you redacted.

## Adding a new source

When I add a new source, ingest it one at a time:
1. Read it and tell me the key takeaways, including what might help with Big Kid or Little Kid specifically. Flag any identifying details in it. Wait for my go-ahead before writing pages.
2. Write its source page and update or create related pages.
3. Point out anything that contradicts what's already in the wiki, or what I've seen work at home.
4. Update `wiki/index.md`, add an entry to `wiki/log.md`, and list every file you touched.

## Quick capture

When I tell you about something that happened ("Little Kid had a meltdown at pickup again"), add a dated note to the right kid page and topic page, redacting anything identifying. If it's a pattern, say so.

## Saving a link

When I share a YouTube video, article or other link, add one line to the right section of [[Resources]] (Sleep, Discipline and behavior, Big feelings, Milestones and development, Siblings, or Other): `- [Short title](link): one sentence on why I liked it or what I took away. (YYYY-MM-DD)`. Replace the `_Nothing saved yet._` placeholder when a section gets its first entry. If I didn't say what I took away, ask in one line. Don't save transcripts or summaries unless I say it's a favorite; then save it to `raw-sources/` and ingest it as a source. Keep kid details out of the note, and add a log entry.

## Questions

Answer from the wiki first and say which pages you used. If the wiki doesn't cover it, say so before using outside knowledge. If the answer is worth keeping, offer to save it as a new page.

## Health check

When I ask for one, check for contradictions, outdated notes about the kids (anything more than ~6 months old that may no longer fit their age), pages nothing links to, and topics mentioned without their own page. **Also scan every file for identifying details** (names, schools, birthdates, places) and list any you find. Write the results to `wiki/lint-report.md`, and suggest new sources or questions worth looking into.
