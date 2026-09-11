# Data Handling Checklist — Meridian Markets

Source: [`raw/client-brief.md`](../raw/client-brief.md), "Terms of engagement" section (Dana Okafor, August 2026).

## Context

Meridian Markets' counsel requires that **customer records and employee data
never be entered into ChatGPT, Claude, Copilot, or any other AI tool** —
including excerpts. This covers the loyalty program data and labor
schedules specifically. **Sales totals by store and week, and store
attributes, are explicitly cleared** for use with AI tools. This checklist
translates that rule into per-source guidance for all four workshops.

## Data classification

| Data source | Sensitivity | Allowed in AI tools? | Notes |
|---|---|---|---|
| POS transactions (raw, line-item) | ⚠️ Unclear | **Needs clarification from Dana** | Brief clears "sales totals by store and week," not raw transaction-level data. Do not use with AI tools until confirmed. |
| Sales totals by store/week (aggregated from POS) | Low | ✅ Allowed | Explicitly cleared in the brief. |
| Loyalty program data (membership + purchase history, ~40K members) | 🚫 Restricted | **Never** | Customer records. No excerpts, no summaries derived from raw records, no pasting into any AI tool. |
| Labor scheduling and hours | 🚫 Restricted | **Never** | Employee data. Same restriction as loyalty data — no excerpts. |
| Store attributes (square footage, opening date, lease terms) | Low | ✅ Allowed | Explicitly cleared in the brief. |

## Workflow steps

1. **Keep restricted data out of any AI-tool context.** Loyalty and labor
   files (and any excerpt, screenshot, or copy-pasted row from them) never
   go into a prompt, upload, or tool call to Claude, ChatGPT, Copilot, or
   similar — this includes this project's own use of Claude Code.
2. **Aggregate before you analyze with AI.** If you need AI help on
   POS-derived numbers, first roll them up to store/week totals (or another
   cleared aggregate) in a restricted-data-only environment, save that
   aggregate as its own file, and only bring *that* file into an AI tool.
3. **Physically separate restricted files.** Keep loyalty and labor data in
   a location clearly marked restricted (e.g. a `restricted/` directory,
   never opened in the same session as an AI coding tool) so they can't be
   accidentally referenced.
4. **When unsure, don't guess:**
   - IT extract logistics / access → **Marcus** (IT).
   - Whether a specific data use is permitted → **Dana Okafor**. Log the
     question below and note her answer once received (she's slow to
     reply — don't block on it if avoidable).

## Open questions for the client

| Question | Status | Answer |
|---|---|---|
| Is raw (non-aggregated) POS transaction data OK to use with AI tools if customer/loyalty identifiers are excluded? | Open | — |

## Sign-off log

| Name | Role | Date reviewed | Notes |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
