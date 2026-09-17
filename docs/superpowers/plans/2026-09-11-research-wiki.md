# Research Wiki Implementation Plan

**Status: Complete.** All 7 tasks below were executed and committed on
2026-09-11 (`8108c0c`). Checkboxes reflect that. This plan's scope was
always limited to the first ingest (the client brief) — later ingests
(ICSC, two JLL trackers, a Hoodline article, and one cross-source
synthesis page) happened in subsequent sessions without a new spec/plan
cycle, following the manual ingest procedure `wiki/CLAUDE.md` documents.
Those are tracked in `wiki/log.md`, not as tasks here.

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Stand up `wiki/` (schema layer + first content pass ingesting `raw/client-brief.md`) so it's ready to use for Meridian stakeholder-interview prep and to keep growing across the remaining three workshops.

**Architecture:** Three-layer LLM-wiki pattern — `raw/` (existing, untouched), `wiki/{sources,entities,concepts}/` + `wiki/open-questions.md` (the wiki layer), `wiki/CLAUDE.md` (schema layer: allowlist + conventions + procedures), plus `wiki/index.md` and `wiki/log.md`.

**Tech Stack:** Plain markdown files, no code, no build step, no tests to run.

**Spec:** `docs/superpowers/specs/2026-09-11-research-wiki-design.md`

## Global Constraints

- Raw-source allowlist is hard and by filename: only `raw/client-brief.md` is ingestable right now. Never add a raw POS transaction file, loyalty file, or labor file to the allowlist, ever — even to note it exists.
- No ingest automation (skill/slash-command) in this pass — the procedure is documented manually in `wiki/CLAUDE.md`.
- No data files are ingested in this pass — only `raw/client-brief.md` exists to ingest.
- Do not modify `docs/data-handling-checklist.md` — `wiki/CLAUDE.md` restates its relevant rule but that file stays the upstream source of truth.
- One commit at the end covering the whole wiki (not per-task) — per explicit user instruction, overriding this skill's usual per-task commit default.

---

### Task 1: Schema layer — `wiki/CLAUDE.md`

**Files:**
- Create: `wiki/CLAUDE.md`

**Interfaces:**
- Produces: the allowlist and page/index/log conventions every later task (and every future ingest) must follow. No other task depends on any symbol from this one beyond "the rules exist and are readable."

- [x] **Step 1: Write the file**

```markdown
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
```

- [x] **Step 2: Verify the allowlist and forbidden list are both present**

Run: `grep -c "raw/client-brief.md" wiki/CLAUDE.md && grep -c "Never add" wiki/CLAUDE.md`
Expected: both commands print a number ≥ 1 (no error, no empty output).

- [x] **Step 3: How you check it**

Open `wiki/CLAUDE.md` and confirm: the allowlist names only
`raw/client-brief.md` as ingestable today, the forbidden list names raw
POS/loyalty/labor files explicitly, and the ingest procedure matches the
steps in the spec's "Ingest procedure" section.

---

### Task 2: Source summary — `wiki/sources/client-brief.md`

**Files:**
- Create: `wiki/sources/client-brief.md`

**Interfaces:**
- Consumes: `raw/client-brief.md` (read-only).
- Produces: the page later tasks link to as `../sources/client-brief.md`.

- [x] **Step 1: Write the file**

```markdown
# Source: Client brief (Meridian Markets)

Original: [`raw/client-brief.md`](../../raw/client-brief.md)
From: Dana Okafor, VP of Operations, Meridian Markets — August 2026

## What it is

The engagement's founding document. Sent by the client sponsor to frame
the four-workshop capstone: who Meridian Markets is, what they want
built, what data exists, and the non-negotiable data-handling terms.

## Key facts

- Specialty grocery chain, 14 stores across LA, Orange, and Ventura
  counties. ~$78M annual revenue, ~620 employees.
- Competes on prepared foods, local sourcing, and a smaller footprint
  than national chains.
- Grew from 6 to 14 stores in 5 years, mostly by taking over leases from
  chains that exited neighborhoods Meridian judged underserved.
- Ask: a dashboard showing sales performance by store and category, to
  decide the next store location. Pasadena is the leadership-favored
  site, but they want data before committing.
- Growth has been uneven — some stores succeeded quickly, others slower
  — and decisions have historically been made on instinct plus a
  spreadsheet, not rigorous analysis.
- Wants better use of the ~40,000-member loyalty program, which Dana
  says has gone largely unused analytically.
- Success = increase revenue, reduce operating costs, improve customer
  experience.
- Data available: ~3 years of POS transactions, loyalty
  membership/purchase history, labor scheduling/hours, store attributes
  (square footage, opening date, lease terms).
- Migrated to a new POS system last spring (2026); the ~3-year POS
  history spans that migration.
- Data-handling terms: customer records and employee data (loyalty,
  labor) never enter an AI tool, no exceptions, no excerpts. Sales
  totals by store/week and store attributes are cleared for AI-tool use.
- Timeline: ~8 weeks total; a preliminary board update is wanted in 3
  weeks.
- Contact: Dana prefers email, travels Tuesdays/Wednesdays, is slow to
  reply. Her assistant can schedule time but can't answer analytics
  questions. IT contact for the data extract (post-NDA) is Marcus.

## Related pages

- [Dana Okafor](../entities/dana-okafor.md)
- [Marcus (IT)](../entities/marcus-it.md)
- [Meridian Markets](../entities/meridian-markets.md)
- [Expansion strategy & Pasadena](../concepts/expansion-strategy-pasadena.md)
- [Loyalty program](../concepts/loyalty-program.md)
- [Cost pressures](../concepts/cost-pressures.md)
- [POS migration](../concepts/pos-migration.md)
- [Open questions](../open-questions.md)
```

- [x] **Step 2: Verify the file links back to the raw source and forward to every entity/concept page**

Run: `grep -c "raw/client-brief.md" wiki/sources/client-brief.md && for f in dana-okafor marcus-it meridian-markets; do test -f wiki/entities/$f.md || echo "MISSING entities/$f.md (created in Task 3)"; done`
Expected: the grep prints a count ≥ 1; the loop prints nothing yet (those files don't exist until Task 3 — that's expected at this point, just confirming the target names match).

- [x] **Step 3: How you check it**

Read the page against `raw/client-brief.md` — every bullet under "Key
facts" should be traceable to a specific line in the brief, with nothing
invented.

---

### Task 3: Entity pages

**Files:**
- Create: `wiki/entities/dana-okafor.md`
- Create: `wiki/entities/marcus-it.md`
- Create: `wiki/entities/meridian-markets.md`

**Interfaces:**
- Consumes: `raw/client-brief.md`; links to `../concepts/*.md` (created in Task 4) and `../open-questions.md` (created in Task 5).
- Produces: pages later linked from `index.md` (Task 6) as `entities/dana-okafor.md`, `entities/marcus-it.md`, `entities/meridian-markets.md`.

- [x] **Step 1: Write `wiki/entities/dana-okafor.md`**

```markdown
# Dana Okafor

**Role:** VP of Operations, Meridian Markets. Client sponsor for this
engagement — wrote the founding brief and is the primary point of
contact.

## What she can speak to

- Overall business strategy and why Pasadena is the leadership-favored
  next site.
- What "success" means to leadership beyond the brief's headline goals
  (revenue, cost, customer experience).
- The history and rationale behind the 6→14 store growth.
- The loyalty program as a business asset, and what she'd consider a
  good use of it.
- Priorities for the preliminary board update in 3 weeks.

## What to redirect elsewhere

- Data extract logistics and technical POS/system questions →
  [Marcus (IT)](marcus-it.md).
- Day-to-day analytics questions — her assistant can schedule meetings
  but explicitly cannot answer these.

## Reaching her

Email is best. She travels Tuesdays and Wednesdays and is slow to
reply — silence isn't a sign of a problem. If anything is unclear, she
has said to ask.

## Open items to raise with her

See [Open questions](../open-questions.md) — most entries there are
addressed to her.

## Related pages

- [Meridian Markets](meridian-markets.md)
- [Expansion strategy & Pasadena](../concepts/expansion-strategy-pasadena.md)
- [Loyalty program](../concepts/loyalty-program.md)
```

- [x] **Step 2: Write `wiki/entities/marcus-it.md`**

```markdown
# Marcus (IT)

**Role:** IT contact at Meridian Markets. Named in the brief as the
person who pulls the data extract once the NDA is signed.

## What he can likely speak to

Not stated directly in the brief, but implied by his role: data extract
logistics, the new POS system (migrated last spring 2026), and data
availability/format for POS, loyalty, labor, and store-attribute
sources.

## What's unknown

The brief gives no last name, title, or contact details beyond "ask for
Marcus." Confirm these directly when reaching out.

## Status

Not yet contacted — per the brief, IT can pull the extract "once the NDA
is signed," so this is gated on the NDA being executed first.

## Related pages

- [Meridian Markets](meridian-markets.md)
- [POS migration](../concepts/pos-migration.md)
```

- [x] **Step 3: Write `wiki/entities/meridian-markets.md`**

```markdown
# Meridian Markets

**What it is:** A specialty grocery chain — 14 stores across Los
Angeles, Orange, and Ventura counties. ~$78M annual revenue, ~620
employees.

## Business model

Competes on prepared foods, local sourcing, and a smaller footprint
than national grocery chains.

## Growth story

Grew from 6 stores to 14 over five years, mostly by taking over leases
from chains that pulled out of neighborhoods Meridian judged
underserved — an opportunistic, real-estate-driven growth pattern
rather than a purely data-driven one.

## Current initiative

Commissioned this capstone to build a sales-performance dashboard (by
store and category) to decide the next location — Pasadena is the
leadership-favored candidate, pending data support.

## Related pages

- [Dana Okafor](dana-okafor.md)
- [Marcus (IT)](marcus-it.md)
- [Expansion strategy & Pasadena](../concepts/expansion-strategy-pasadena.md)
- [Loyalty program](../concepts/loyalty-program.md)
- [Cost pressures](../concepts/cost-pressures.md)
```

- [x] **Step 4: Verify all three files exist and cross-link correctly**

Run: `for f in dana-okafor marcus-it meridian-markets; do test -f wiki/entities/$f.md && echo "OK $f"; done`
Expected: prints `OK dana-okafor`, `OK marcus-it`, `OK meridian-markets`.

- [x] **Step 5: How you check it**

Open each file and confirm every claim traces to the brief (nothing
about Marcus is invented beyond what "ask for Marcus" implies), and that
"What to redirect elsewhere" on Dana's page correctly points to Marcus's
page.

---

### Task 4: Concept pages

**Files:**
- Create: `wiki/concepts/expansion-strategy-pasadena.md`
- Create: `wiki/concepts/loyalty-program.md`
- Create: `wiki/concepts/cost-pressures.md`
- Create: `wiki/concepts/pos-migration.md`

**Interfaces:**
- Consumes: `raw/client-brief.md`, `docs/data-handling-checklist.md` (read-only, cited not modified); links to `../entities/*.md` (Task 3) and `../open-questions.md` (Task 5).
- Produces: pages later linked from `index.md` (Task 6) as `concepts/<slug>.md`.

- [x] **Step 1: Write `wiki/concepts/expansion-strategy-pasadena.md`**

```markdown
# Expansion strategy & the Pasadena decision

## Core ask

Build a dashboard showing sales performance by store and category so
leadership can decide where to open the next location.

## The Pasadena question

Leadership already considers Pasadena the "obvious" next site, but
wants data to back that call up before committing — the dashboard's
real job is to validate or challenge a decision that's already
leaning one way.

## Why now

Growth has been good but uneven: some stores took off immediately,
others have been slower to find their footing. Leadership has been
making expansion calls on instinct and a spreadsheet and wants a
clearer, evidence-based picture before the next round.

## A tension worth naming

Meridian's growth to date has been opportunistic — taking over leases
vacated by other chains in neighborhoods judged underserved — rather
than driven by the kind of store/category performance data this
engagement is meant to produce. Worth probing whether "data-backed"
means validating instinct or genuinely being willing to reconsider
Pasadena.

## Related pages

- [Meridian Markets](../entities/meridian-markets.md)
- [Dana Okafor](../entities/dana-okafor.md)
- [Cost pressures](cost-pressures.md)
- [POS migration](pos-migration.md)
- [Open questions](../open-questions.md)
```

- [x] **Step 2: Write `wiki/concepts/loyalty-program.md`**

```markdown
# Loyalty program

## What's known

Roughly 40,000 members. Dana: "I don't think we've ever really used
that data" — described as an underexploited asset, not a new
initiative.

## NDA constraint

Loyalty program data — membership and purchase history — must never be
entered into any AI tool (ChatGPT, Claude, Copilot, or similar),
including excerpts. This is explicit and non-negotiable per Meridian's
counsel. See
[`docs/data-handling-checklist.md`](../../docs/data-handling-checklist.md)
for the full classification.

## What this means for the engagement

Any customer-behavior analysis has to happen in a workflow that never
routes loyalty data through an AI tool. Nothing in this wiki should ever
summarize, excerpt, or quote from the loyalty dataset itself — only from
what the client says about it in cleared documents like the brief.

## Related pages

- [Meridian Markets](../entities/meridian-markets.md)
- [Dana Okafor](../entities/dana-okafor.md)
- [Open questions](../open-questions.md)
```

- [x] **Step 3: Write `wiki/concepts/cost-pressures.md`**

```markdown
# Cost pressures

## What's known

Stated success criteria: increase revenue, reduce operating costs, and
improve customer experience. The brief does not name specific cost
drivers.

## What's available to analyze them

- Labor scheduling and hours data exists, but is NDA-restricted from
  any AI tool (employee data — see
  [`docs/data-handling-checklist.md`](../../docs/data-handling-checklist.md)).
- Store attributes — square footage, opening date, lease terms — are
  cleared for AI-tool use and plausibly relate to cost structure (e.g.
  lease terms against store performance).

## Related pages

- [Meridian Markets](../entities/meridian-markets.md)
- [Expansion strategy & Pasadena](expansion-strategy-pasadena.md)
- [Open questions](../open-questions.md)
```

- [x] **Step 4: Write `wiki/concepts/pos-migration.md`**

```markdown
# POS migration

## What's known

Meridian migrated to a new POS system last spring (2026), which Dana
describes as "an improvement." The ~3 years of POS transaction history
Meridian holds spans this migration, implying two systems/formats are
represented across that history.

## Data-clearance nuance

Store/week sales totals (an aggregate presumably derivable from POS
data) are explicitly cleared for AI-tool use. Raw, line-item POS
transactions are not explicitly cleared by the brief — see the "Hold"
tier in
[`docs/data-handling-checklist.md`](../../docs/data-handling-checklist.md).

## Related pages

- [Marcus (IT)](../entities/marcus-it.md)
- [Expansion strategy & Pasadena](expansion-strategy-pasadena.md)
- [Open questions](../open-questions.md)
```

- [x] **Step 5: Verify all four files exist**

Run: `for f in expansion-strategy-pasadena loyalty-program cost-pressures pos-migration; do test -f wiki/concepts/$f.md && echo "OK $f"; done`
Expected: prints `OK` for all four slugs.

- [x] **Step 6: Verify the NDA-restricted pages actually cite the checklist**

Run: `grep -l "data-handling-checklist.md" wiki/concepts/loyalty-program.md wiki/concepts/cost-pressures.md wiki/concepts/pos-migration.md`
Expected: lists all three filenames, one per line.

- [x] **Step 7: How you check it**

Open each page and confirm no page states or implies specific loyalty
or labor data values (only that such data exists and is restricted) —
that would violate the constraint this whole design exists to satisfy.

---

### Task 5: Open questions — `wiki/open-questions.md`

**Files:**
- Create: `wiki/open-questions.md`

**Interfaces:**
- Consumes: `raw/client-brief.md`, `docs/data-handling-checklist.md` (for the existing raw-POS open question).
- Produces: the page every entity/concept page above links to as `../open-questions.md`; this is the interview question list.

- [x] **Step 1: Write the file**

```markdown
# Open questions

Two lists: questions to raise with a stakeholder (mainly Dana Okafor),
and hypotheses the team is working from that the interview should
confirm or kill. Never delete a resolved entry — mark it Answered with
the answer instead.

## Interview questions

1. **Status: Open.** Is raw (non-aggregated) POS transaction data okay
   to use with AI tools if customer/loyalty identifiers are excluded?
   (Carried over from
   [`docs/data-handling-checklist.md`](../docs/data-handling-checklist.md)'s
   open-questions table — the brief clears "sales totals by store and
   week," not raw transaction rows.)
2. **Status: Open.** What specifically makes Pasadena the "obvious"
   next site — proximity to existing stores, demographics, lease
   availability, something else? See
   [Expansion strategy & Pasadena](concepts/expansion-strategy-pasadena.md).
3. **Status: Open.** What does "uneven" store performance concretely
   look like — revenue, foot traffic, prepared-foods mix, something
   store-specific?
4. **Status: Open.** Given loyalty data itself can never be processed
   by an AI tool, what human-reviewed outputs from that data would
   actually be useful to Dana (retention analysis, personalization,
   informing new-store product mix, something else)? See
   [Loyalty program](concepts/loyalty-program.md).
5. **Status: Open.** What specific operating costs is leadership most
   focused on reducing — labor, lease terms, food waste, something
   else? See [Cost pressures](concepts/cost-pressures.md).
6. **Status: Open.** Does the ~3-year POS history span the spring 2026
   migration cleanly, or are there known gaps or format differences
   before vs. after? See [POS migration](concepts/pos-migration.md).
7. **Status: Open.** Marcus's full name, title, and best contact method
   once the NDA is signed. See [Marcus (IT)](entities/marcus-it.md).
8. **Status: Open.** Beyond the 3-week preliminary board update, what
   does Dana want to see at each stage of the 8-week engagement?

## Hypotheses to test

1. **Status: Open.** Uneven store performance correlates with store age
   (newer stores still ramping up) more than with location quality.
2. **Status: Open.** Favorable lease terms from taking over vacated
   chain sites are a meaningful driver of per-store profitability,
   independent of sales volume.
3. **Status: Open.** The ~40,000 loyalty members are concentrated in a
   subset of stores, which could bias customer-behavior conclusions if
   not accounted for.
```

- [x] **Step 2: Verify both sections exist and every question/hypothesis is marked with a status**

Run: `grep -c "^## Interview questions" wiki/open-questions.md && grep -c "^## Hypotheses to test" wiki/open-questions.md && grep -c "Status: Open" wiki/open-questions.md`
Expected: first two commands print `1`; the third prints `11` (8 questions + 3 hypotheses).

- [x] **Step 3: How you check it**

Read through the list as if you were about to walk into the interview —
each entry should be something you'd genuinely want answered, not
filler. Add, remove, or reword entries now if any don't hold up before
this page gets linked from everywhere else.

---

### Task 6: Catalog — `wiki/index.md`

**Files:**
- Create: `wiki/index.md`

**Interfaces:**
- Consumes: every page created in Tasks 1–5 (needs them all to exist first).
- Produces: the single entry point for browsing the wiki.

- [x] **Step 1: Write the file**

```markdown
# Wiki index

Catalog of every page in this wiki, grouped by category. See
[`CLAUDE.md`](CLAUDE.md) for how this wiki is maintained.

## Sources

- [Client brief](sources/client-brief.md) — the engagement's founding
  document: who Meridian is, what they want, what data exists, and the
  NDA terms.

## Entities

- [Dana Okafor](entities/dana-okafor.md) — VP of Operations, client
  sponsor and primary point of contact.
- [Marcus (IT)](entities/marcus-it.md) — IT contact who pulls the data
  extract once the NDA is signed.
- [Meridian Markets](entities/meridian-markets.md) — the client company:
  14-store specialty grocery chain, LA/Orange/Ventura counties.

## Concepts

- [Expansion strategy & Pasadena](concepts/expansion-strategy-pasadena.md)
  — the core ask, and the tension between an already-favored site and a
  data-backed decision.
- [Loyalty program](concepts/loyalty-program.md) — ~40K members,
  underused data, hard NDA restriction on AI-tool use.
- [Cost pressures](concepts/cost-pressures.md) — stated cost-reduction
  goal against what data is actually available to analyze it.
- [POS migration](concepts/pos-migration.md) — the spring 2026 system
  change and its implications for the 3-year transaction history.

## Open questions

- [Open questions](open-questions.md) — the interview question list and
  working hypotheses to confirm or kill.
```

- [x] **Step 2: Verify every linked file actually exists**

Run:
```bash
cd wiki
for link in $(grep -oE '\]\([a-zA-Z0-9_/.-]+\.md\)' index.md | sed -E 's/^\]\(//; s/\)$//'); do
  test -f "$link" && echo "OK $link" || echo "MISSING $link"
done
cd ..
```
Expected: every line prints `OK <path>` — no `MISSING` lines. If any
print `MISSING`, the earlier task that was supposed to create that file
didn't, or the link path/slug doesn't match — fix before continuing.

- [x] **Step 3: How you check it**

Open `wiki/index.md` and click through every link (or just eyeball
against the `wiki/` directory listing) — confirm the one-sentence
summaries match what each page actually says.

---

### Task 7: Log the ingest — `wiki/log.md` and final commit

**Files:**
- Create: `wiki/log.md`

**Interfaces:**
- Consumes: nothing new — this records that Tasks 1–6 happened.
- Produces: nothing further downstream; this is the last task.

- [x] **Step 1: Write the file**

```markdown
# Wiki log

Append-only. Never edit a past entry — only add new ones below.

## 2026-09-11 — Initial ingest: client brief

Ingested `raw/client-brief.md` for the first time. Created:

- `wiki/CLAUDE.md` (schema layer)
- `wiki/sources/client-brief.md`
- `wiki/entities/dana-okafor.md`, `marcus-it.md`, `meridian-markets.md`
- `wiki/concepts/expansion-strategy-pasadena.md`, `loyalty-program.md`,
  `cost-pressures.md`, `pos-migration.md`
- `wiki/open-questions.md` (8 interview questions, 3 hypotheses)
- `wiki/index.md`

No data files were ingested — none exist in the repo yet. Purpose:
prepare for the Meridian stakeholder interview and seed the persistent
capstone knowledge base per
`docs/superpowers/specs/2026-09-11-research-wiki-design.md`.
```

- [x] **Step 2: Verify the log has exactly one entry so far**

Run: `grep -c "^## " wiki/log.md`
Expected: `1`.

- [x] **Step 3: How you check it**

Confirm the date matches today and the file list matches what Tasks 1–6
actually created (run `find wiki -type f | sort` and compare).

- [x] **Step 4: Stage and commit everything at once**

```bash
git add wiki/ docs/superpowers/specs/2026-09-11-research-wiki-design.md docs/superpowers/plans/2026-09-11-research-wiki.md
git status
```
Confirm the staged file list is exactly: the 12 new files under `wiki/`,
the spec, and this plan — nothing from `raw/` or `docs/data-handling-checklist.md`
(those are pre-existing and untouched).

```bash
git commit -m "$(cat <<'EOF'
Add research wiki with first ingest of the client brief

Seeds wiki/ per the LLM-wiki pattern (schema layer, sources/entities/
concepts pages, index, log) to prepare for the Meridian stakeholder
interview and serve as the capstone's persistent knowledge base.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_019Zd8yczXHmDDtRPsaoQqtH
EOF
)"
git status
```
Expected: commit succeeds; final `git status` shows a clean working
tree.

---

## Self-review notes

- **Spec coverage:** every section of the spec has a task — schema
  layer (Task 1), source page (Task 2), entity pages (Task 3), concept
  pages (Task 4), open-questions page (Task 5), index (Task 6), log
  (Task 7). The spec's "non-goals" (no automation, no data ingestion, no
  edits to the checklist) are respected throughout and called out in
  Global Constraints.
- **Placeholder scan:** all page content is written out in full above;
  no "TBD"/"fill in" steps. The one legitimate deferred item (future
  sales-totals/store-attributes filenames) is explicitly marked as
  deferred in the spec itself, not a gap in this plan.
- **Type/link consistency:** checked every relative link path against
  the actual directory structure (`sources/`, `entities/`, `concepts/`
  are siblings under `wiki/`; `open-questions.md` and `index.md` sit at
  `wiki/` root) and against the exact filenames each task creates.

## Review notes

### Task 2 — Source summary (`wiki/sources/client-brief.md`)

1. **What I asked for, what came back:** asked for a synthesis of
   `raw/client-brief.md` — not a copy — covering what the brief says
   and what it's useful for, per Task 2's brief. Got back
   `wiki/sources/client-brief.md`: a "Key facts" bullet list plus links
   to the entity/concept pages it would seed.
2. **How I checked it, what I found:** per Task 2 Step 3, read the page
   side-by-side against `raw/client-brief.md`, line by line. Every
   bullet under "Key facts" traces to a specific line in the brief
   (store count, revenue, employee count, the Pasadena ask, the NDA
   terms, the timeline, the Dana/Marcus contact details) — nothing
   invented, nothing from outside the brief.
3. **What I accepted/changed/rejected:** accepted as written, no
   changes. The synthesis stays close enough to the source that I could
   verify every claim in one pass, which is what I wanted from this
   page.

### Task 4 — Concept pages (NDA-restricted pages)

1. **What I asked for, what came back:** asked for concept pages on
   the loyalty program, cost pressures, and the POS migration — all
   three touch data classes the NDA restricts (loyalty and labor data
   can never enter an AI tool). Got back `loyalty-program.md`,
   `cost-pressures.md`, and `pos-migration.md`, each citing
   `docs/data-handling-checklist.md` for the restriction.
2. **How I checked it, what I found:** per Task 4 Step 7, read all
   three pages specifically looking for any stated or implied loyalty
   or labor data *value* — not just a mention that the data exists.
   Found none: the pages describe the restriction and its
   implications for the engagement, but never a number, name, or
   record drawn from the restricted data itself.
3. **What I accepted/changed/rejected:** accepted as written. This was
   the one check in the whole plan I wasn't willing to let slide on
   trust, since a leak here would violate the NDA — glad it held up
   without needing a rewrite.

### Post-plan ingest — JLL grocery tracker, 2025 data (`wiki/sources/jll-grocery-winners-2026.md`)

1. **What I asked for, what came back:** this source was ingested
   after the plan above was already complete (see `wiki/log.md`,
   2026-09-17 entry), following the manual procedure in
   `wiki/CLAUDE.md` rather than a new task list. What came back was
   `wiki/sources/jll-grocery-winners-2026.md`, summarizing the JLL
   article at the linked URL.
2. **How I checked it, what I found:** checked the "Southeast captured
   215 of 400 new store openings in 2025" claim against the original
   JLL article directly. It matches what the article states — no
   discrepancy.
3. **What I accepted/changed/rejected:** accepted as written. This was
   the check I picked to make sure at least one claim from an
   externally-sourced (non-client) article got verified against its
   original rather than taken on faith from the ingest summary.
