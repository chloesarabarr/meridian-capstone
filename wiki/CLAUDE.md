# Wiki maintenance guide

This file is the schema layer for `wiki/`: the operating manual for
whoever (human or Claude session) adds to this wiki next. Read this
before ingesting anything.

## Raw-source allowlist (hard, by filename)

A file in `raw/` may be ingested into this wiki **only if it is named
below.** This is a default-deny allowlist, not a reminder — a new file
appearing in `raw/` is inert until a human adds its name here.

- `raw/client-brief.md` — ✅ ingestable now.
- A future pre-aggregated store/week sales-totals file — ingestable once
  it exists and its filename is added here explicitly.
- A future store-attributes file — same: ingestable once it exists and
  its filename is added here explicitly.

**Never add, under any circumstance:**
- Any raw POS transaction-level file.
- Any loyalty program file (membership or purchase history).
- Any labor scheduling / hours file.

If one of these appears in `raw/`, leave it un-ingested and unmentioned.
Do not open it, excerpt it, or summarize it — not even to note that it
exists. See `docs/data-handling-checklist.md` for why: customer records
and employee data must never enter an AI tool, and this wiki is built by
one.

## Page conventions

- `wiki/sources/<slug>.md` — one page per raw source. A synthesis of
  what it says and what it's useful for, not a copy. Link back to the
  original with a relative path into `raw/`.
- `wiki/entities/<slug>.md` — one page per person or organization. Cover:
  who they are, what they can speak to, how to reach them, open items to
  raise with them (link to `open-questions.md`).
- `wiki/concepts/<slug>.md` — one page per recurring theme or decision
  topic. Synthesize everything known across sources that touch it.
- `wiki/open-questions.md` — one running page, not one page per question.
  Two sections: **Interview questions** and **Hypotheses to test**. Each
  entry lists its source/rationale and a status (Open, or Answered with
  the answer once known). Never delete a resolved entry — mark it
  Answered instead.
- Pages cross-link with relative markdown links, e.g.
  `[Dana Okafor](../entities/dana-okafor.md)`.

## `index.md` format

A flat catalog, one line per page, grouped under four headings —
Sources / Entities / Concepts / Open questions — each line naming the
page (as a link) plus a one-sentence summary. Update it whenever a page
is added or its scope changes materially.

## `log.md` format

Append-only. One entry per ingest, query, or maintenance pass: date,
what happened, which pages were touched. Never edit a past entry —
only append.

## Ingest procedure (manual)

Run this by asking Claude to "ingest `<source>`" in a session with this
wiki open:

1. Confirm the source is on the allowlist above. If not, stop and ask
   the human to clear it first.
2. Read the source.
3. Create or update the relevant `sources/`, `entities/`, and
   `concepts/` pages. Cross-link between them. Flag any contradiction
   with what an existing page already claims.
4. Update `open-questions.md` if the source raises new gaps or answers
   existing ones.
5. Update `index.md` with any new or changed pages.
6. Append one entry to `log.md`.

## Maintenance / lint pass (manual, on demand)

Re-read `index.md`, skim the linked pages, and look for: orphaned pages
(nothing links to them), stale claims (contradicted by a newer source
but not updated), and `open-questions.md` entries a later source already
answered. Log the pass in `log.md` even if nothing changed.
