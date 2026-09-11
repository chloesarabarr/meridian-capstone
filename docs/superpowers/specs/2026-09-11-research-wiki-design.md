# Research wiki design — Meridian Markets capstone

Status: approved (design), pending implementation plan
Date: 2026-09-11

## Purpose

Prepare for the Meridian Markets stakeholder interview (Dana Okafor) and
serve as the persistent knowledge base for the full four-workshop capstone.
Follows the LLM-wiki pattern (raw sources → wiki layer → schema layer,
with `index.md` and `log.md`) described at
https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f, adapted
to this project's NDA constraints.

The wiki is not a one-time interview-prep artifact. It's ingested from now
through the end of the engagement: new sources (a cleared data extract,
industry research, later interview notes/transcripts) get folded in as
they arrive, using the same manual process each time.

## Constraint this design must satisfy

Per `docs/data-handling-checklist.md`, loyalty program data and labor
scheduling data must never be entered into an AI tool, including
excerpts. Because this wiki is built and maintained by an AI tool (Claude
Code), **the wiki's raw-source intake must make it structurally difficult
to violate that rule by accident** — not just documented as a reminder.

## Architecture

Three layers, per the wiki pattern:

1. **Raw sources layer** — `raw/`. Already exists (`raw/client-brief.md`).
   Immutable; the wiki reads these but never edits them. Only files
   explicitly named in `wiki/CLAUDE.md`'s allowlist (see below) may be
   ingested.
2. **Wiki layer** — `wiki/sources/`, `wiki/entities/`, `wiki/concepts/`,
   `wiki/open-questions.md`. LLM-generated and maintained; the working
   knowledge base.
3. **Schema layer** — `wiki/CLAUDE.md`. Documents the allowlist, page
   conventions, and the ingest/query/maintenance procedures for whoever
   (human or Claude session) works on the wiki next.

## Directory structure

```
wiki/
  CLAUDE.md
  index.md
  log.md
  sources/
    client-brief.md
  entities/
    dana-okafor.md
    marcus-it.md
    meridian-markets.md
  concepts/
    expansion-strategy-pasadena.md
    loyalty-program.md
    cost-pressures.md
    pos-migration.md
  open-questions.md
```

Each wiki content file (`sources/`, `entities/`, `concepts/`,
`open-questions.md`) is a self-contained page in this LLM-wiki-pattern
sense: it can be read on its own, but links to related pages using
relative markdown links (e.g. `[Dana Okafor](../entities/dana-okafor.md)`)
so the wiki stays cross-referenced rather than siloed.

## `wiki/CLAUDE.md` — schema layer contents

This file is the operating manual for maintaining the wiki. It must
cover:

**Raw-source allowlist (hard, by filename).** A file in `raw/` may be
ingested into the wiki only if it is explicitly named here. Starting
list:
- `raw/client-brief.md` — ✅ ingestable now.
- A future pre-aggregated store/week sales-totals file — ingestable once
  it exists and is named here explicitly (filename TBD when Marcus
  delivers the extract).
- A future store-attributes file — same: ingestable once it exists and is
  named here explicitly.
- **Never add:** any raw POS transaction-level file, any loyalty program
  file, any labor scheduling file. If such a file appears in `raw/`,
  it stays un-ingested and unmentioned — do not open it, excerpt it, or
  summarize it, even to note that it exists in more than a filename.

This mirrors `docs/data-handling-checklist.md`'s classification table but
is enforced here as an allowlist (default-deny) rather than a denylist, so
a new file dropped into `raw/` is inert until a human explicitly clears it
by adding its name.

**Page conventions:**
- `wiki/sources/<slug>.md` — one page per raw source, summarizing what it
  says and what it's useful for. Not a copy of the source; a synthesis
  with pointers back to the original (`raw/client-brief.md`).
- `wiki/entities/<slug>.md` — one page per person or organization
  (stakeholders, IT contact, the client company itself). Covers: who they
  are, what they can speak to, how to reach them, open items to raise
  with them.
- `wiki/concepts/<slug>.md` — one page per recurring theme or decision
  topic (e.g. the Pasadena expansion, the loyalty program as a business
  asset, cost pressures, the POS migration). Synthesizes what's known
  across all sources that touch the topic.
- `wiki/open-questions.md` — a single running page, not one page per
  question. Two sections: **Interview questions** (gaps/ambiguities to
  raise with Dana or other stakeholders) and **Hypotheses to test**
  (working guesses the team is making, to be confirmed or killed in the
  interview). Each entry lists its source/rationale and status
  (open / answered, with the answer once known).

**`index.md` format** — a flat catalog, one line per page, grouped by the
four categories above (sources / entities / concepts / open questions),
each line naming the page and a one-sentence summary of what it covers.
Rebuilt/appended whenever a page is added or its scope changes materially.

**`log.md` format** — append-only. One entry per ingest, query, or
maintenance pass: date, what happened (source ingested / question asked /
health check run), and which pages were touched. Never edited
retroactively, only appended to.

**Ingest procedure** (manual, run by asking Claude to "ingest `<source>`"
in a session with this wiki open):
1. Confirm the source file is on the allowlist. If not, stop and ask the
   human to clear it first.
2. Read the source.
3. Create or update the relevant `sources/`, `entities/`, and `concepts/`
   pages — cross-link between them and flag any contradiction with what
   an existing page already claims.
4. Update `open-questions.md` if the source raises new gaps or resolves
   existing ones (move resolved questions to an "Answered" state with the
   answer, don't delete them).
5. Update `index.md` with any new/changed pages.
6. Append one entry to `log.md`.

**Maintenance / lint pass** (manual, on demand — no fixed cadence given
the project's current size): re-read `index.md` and skim linked pages for
orphaned pages (nothing links to them), stale claims (contradicted by a
newer source but not updated), and questions in `open-questions.md` that
later sources already answered. Log the pass in `log.md` even if nothing
changed.

## First ingest pass (this spec's deliverable, scoped to this task)

Ingest `raw/client-brief.md` only, producing:
- `wiki/sources/client-brief.md`
- `wiki/entities/dana-okafor.md`, `wiki/entities/marcus-it.md`,
  `wiki/entities/meridian-markets.md`
- `wiki/concepts/expansion-strategy-pasadena.md`,
  `wiki/concepts/loyalty-program.md`, `wiki/concepts/cost-pressures.md`,
  `wiki/concepts/pos-migration.md`
- `wiki/open-questions.md`, seeded with at least the raw-POS-data
  ambiguity already logged in `docs/data-handling-checklist.md`'s open
  questions table, plus any further gaps/hypotheses worth raising with
  Dana that surface while writing the concept pages.
- `wiki/index.md` cataloging all of the above.
- `wiki/log.md` with one entry for this ingest.

`wiki/CLAUDE.md` itself is written once, as part of this same pass, since
the schema layer must exist before the first ingest can follow it.

## Non-goals

- No automation/skill/slash-command for ingest in this pass — the
  procedure is manual and documented, per the approved design.
- No ingestion of any data file (POS, loyalty, labor, store attributes)
  in this pass — none exist in the repo yet; this pass covers the brief
  only.
- No changes to `docs/data-handling-checklist.md` — this spec treats it
  as the upstream source of truth for the classification tiers and only
  restates the relevant rule inside `wiki/CLAUDE.md`.
