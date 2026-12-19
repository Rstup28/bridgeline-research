# PR 606 revision Implementation Plan

**Goal:** Revise ipf-portal PR 606 (branch `orig-1-schema`, migrations 0322 to 0326) in place so the database rule
for when money may leave a signed loan matches the signing-to-funded design: decisions S101 to S106 and gaps G7, G9,
G10 and G13 in `bridgeline-research/workflows/signing-to-funded/pr606-gap-2026-12-17.md`.

**Architecture:** Keep PR 606's shape: requirements computed when read (S101), money claimed under one lock,
append-only waivers and holds, actions that each write their activity row in their own transaction. Change what is
computed (two rows per policy), store the agency's figure pick on the hold, and build nothing for gross as a payout row until Grant answers (S106).

**Tech Stack:** Postgres 17 (plpgsql, SECURITY DEFINER, `search_path ''`), Supabase migrations, TypeScript contract
(`src/lib/origination/contract.ts`) with its SQL drift test, Vitest, the `scripts/test-origination-*.sql` and
`*-race.ts` suites.

---

## Why (the plain English rationale; this opens the PR description)

PR 606 puts "may this loan's money go out?" in one place in the database, so the payout sweeper, the ops queue and
the agency's page can never disagree. It was written on 12-14, before the payout design was finished. Since then
Tripp decided how each condition works, who answers a figure that doesn't match, and how the binder check reaches
agencies. Shipping PR 606 as written would mean:

- policies and documents tracked as one check, so an agency told "waiting on your policy" couldn't tell whether we
  need a document or an answer;
- ops typing every figure decision, when the agency is the one who knows which figure is right;
- an agency setting that turns the binder check on for agencies with no way to send a binder.

This revision fixes those before anything calls PR 606, so nothing is built on the old shape.

## Decisions this plan carries out

| Id | What it means here |
|---|---|
| S101 | Keep `loan_requirements` computed on read; no `loan_conditions` table, no triggers, no sweeper re-derivation |
| S102 | Each policy gets two rows, `documents_collected` and `policy_confirmed`; the invoice counts as a document on a split loan; `payees_confirmed` applies to gross too; `record_live` becomes a precondition, `notice_mailed` stays and holds up nothing |
| S103 | The agency (or a super admin) answers an amount difference by picking one of the figures that exist, never free text; picking the financed figure clears it; a higher or lower pick stays on hold for ops; `pay_bound_return_shortfall` can no longer be chosen (S42) |
| S104 | An agency's policies and documents checks are on only while its upload panel and documents request are on (`features.payout_uploads`); the seed stays; new agencies start on |
| S105 | `loan_milestones`: deferred to ipf-borrower PR 5b (S110) |
| S106 | Gross as one payout row: **not built here**. A callout for Grant in the PR description (T20) |
| G7 | A second agency setting for documents (S76); off also skips the comparison for missing documents (S97) |
| G9 | Waiver requests: deferred to the agency's request screen (S110) |
| G10 | Acceptance and expiry: deferred to the expiry flow (S110) |
| G13 | Each requirement row carries `waiting_on` and `agency_visible`; the `action` and `detail` codes come with T17 (S110) |

## Points Tripp confirmed (2026-12-18)

- **P1 (S107): one waiver, W3, for documents.** Waiving documents collected also waives policy confirmed for each
  policy whose documents are missing (its figures can't be confirmed yet). A policy whose documents arrived and
  whose figures don't match is never waived: the agency's pick or ops' hold answers it. There is no separate policies
  waiver, and a waiver request is on documents only.
- **P2 (S108): gross payouts confirmed only for agencies that are on.** The agency confirms each policy's payout as it
  sends that policy's documents, then one quick final "confirm payouts" before gate 4 opens; the condition reads that
  final confirmation. Split is unchanged. The agency flow is designed in the experience review (T17).
- **P3 to P6 (S109), as recommended:** a new agency's settings turn its upload panel on; SQL returns a detail code and
  the screens write the words; milestones 1 and 3 are backfilled from `agreements.borrower_signed_at` and
  `broker_signed_at`, nothing guessed; the changes go into the unapplied 0322 to 0326.

## Plan review outcomes (S110, Tripp 2026-12-18)

Three reviewers (flows, simplicity, migrations) read this plan before code. What changed:

1. **Gross payouts confirmed is not built here.** Nothing can record a gross confirmation yet, so every gross loan at
   an agency that is on would wait forever. It ships with the agency's confirm action (T17). Gross keeps today's rows.
2. **Loans countersigned before `PAYOUT_DOCS_REQUEST_START`** (the documents request's start date) don't wait on the
   documents check: nobody asks them for documents.
3. **The agency's pick lives on the hold record** (`reconciliation_records`), not a new table, and replaces the panel's
   `loan_invoices.total_answer`, so the panel and the gate can't disagree. Until O31 and O32 are designed, ops may
   close any hold with `settled_outside` and the amount, recorded. This is temporary.
4. **Out of PR 606, each to the PR that first uses it:** `loan_milestones` (with ipf-borrower PR 5b), `accepted_at`,
   `expires_at` and the per-state days (with the expiry flow), waiver requests (with the agency's request screen), and
   the screen-facing `action` and `detail` codes (with T17). `waiting_on` and `agency_visible` stay. Tasks 5, 6 and 7
   are removed below.
5. **A split loan whose invoice is waived:** the agency enters the split by hand, as S58.
6. **A new agency's upload panel** is turned on as its own step at rollout, never by this migration. P3 is dropped
   from this PR.

Mechanical fixes from the review, applied in the tasks:
- **No binder-check seed.** The 0323 seed writes `false` for most agencies, and that stored `false` would block S104's
  waves. A missing key reads on, `features.payout_uploads` is the only rollout switch, and the per-agency keys only
  ever turn a check off.
- **One helper,** `_gate_on(p_brokerage_id uuid, p_key text) RETURNS boolean`, replacing two near-copies.
- **Rename `policies_verified` to `documents_collected` everywhere.** The CHECK (0323), the key-shape CASE, the
  comments, `_counting_waiver`, `record_gate_override` and `contract.ts` all change. Gate on
  `grep -rn policies_verified supabase/migrations/032* src scripts` returning nothing. No rows exist (0323 is
  unapplied), so the CHECK is added plainly.
- **Any new activity action is added to 0323's `valid_action` list,** or its insert fails with 23514.
- **Pre-flight additions:**
  - `select version from supabase_migrations.schema_migrations where version between '0322' and '0326'` returns 0
    rows;
  - `to_regprocedure('public.loan_requirements(uuid)')` is NULL;
  - 0328 is held by no open PR;
  - refresh 0322's MIGRATION NUMBER CHECK.
- **Locally,** files numbered below the stack's highest need `supabase migration up --include-all`. The local stack is
  shared across worktrees: one agent at a time.
- **Ordering:** any `agreements` ALTER goes last in 0323's transaction (none remains after item 4).
- **A test** that `_record_payout_ready` still refuses a closed record once the `record_live` row is gone.

### Considered alternatives

| Choice | Alternative | Why this one |
|---|---|---|
| Computed requirements (S101) | Stored `loan_conditions` with triggers | Can't drift; already built and race-tested |
| Pick on the hold record | A `policy_figure_picks` table | One hold per policy already; a new binder makes a new record; no second store beside `total_answer` |
| `payout_uploads` as the only rollout switch | Seeding per-agency keys | One flip per agency per wave; keys stay opt-outs (S76) |
| Defer milestones, acceptance, expiry, waiver requests | Ship them now | No caller yet; fewer lines on a PR with 50 review rounds; backfill would block force delete today |
| No gross confirm row now | Read `payouts_released_at` | No writer for gross, and it is ops' release column (S102) |

---

### Task 0: Bring the branch up to date

**Files:**
- Modify: whatever conflicts in the merge (expect `CLAUDE.md`, `docs/activity-log-contract.md`)

**Step 1:** `git fetch origin && git merge origin/main` on `orig-1-schema`. Resolve conflicts keeping both sides.

**Step 2:** Confirm no file on main is numbered 0322 to 0326, and that no open PR holds them:
`gh api "repos/crosstimbers-capital/ipf-portal/pulls?state=open&per_page=100"` then each PR's files.
Expected: main's highest is 0329, and 0322 to 0326 are free.

**Step 3:** `npm run test:run` and `npm run build`. Expected: green before any change.

**Step 4:** Commit the merge.

### Task 1: The documents waiver (S107)

**Files:**
- Modify: `supabase/migrations/0323_origination_columns.sql` (attestations `waived_requirement` CHECK, the key-shape CHECK)
- Modify: `supabase/migrations/0324_loan_requirements.sql` (`_counting_waiver`, the waiver's reach in `_loan_requirement_rows`)
- Modify: `supabase/migrations/0326_origination_actions.sql` (`record_gate_override`, `withdraw_gate_override`)
- Modify: `src/lib/origination/contract.ts` (`WAIVABLE_REQUIREMENTS`)
- Test: `scripts/test-origination-schema.sql`, `scripts/test-origination-actions.sql`, `src/lib/origination/__tests__/contract-sql-drift.test.ts`

**Contracts:**

```ts
export const WAIVABLE_REQUIREMENTS = ['down_payment_cleared', 'draw_settled', 'documents_collected'] as const
// 'policies_verified' is renamed 'documents_collected'; there is no policy_confirmed waiver
```

- Stored on the agreement, as `policies_verified` was: it carries across a bounce, never to another agreement.
- Its reach, per policy:
  - its `documents_collected` row reads waived;
  - its `policy_confirmed` row reads waived only while its documents are missing;
  - a policy whose documents arrived is compared as usual, and a held policy is never covered, whatever the reason
    (narrower than PR 606 today, which covers held policies except a lower total);
  - a document that arrives after the waiver ends the waiver's reach for that policy (PR 606's L8 rule, kept).
- `already_done`: every policy's documents are collected.
- `refused_total_lower` goes: no held policy is ever covered, so the waiver can't pay past a lower total.

**Step 1:** Add rows to the SQL tests:
- the waiver turns a missing-documents policy's two rows to waived;
- a policy with documents and a figures-differ hold stays held;
- a binder arriving after the waiver is compared;
- `policies_verified` is refused as a requirement name.

Run: `psql -f scripts/test-origination-actions.sql` against the local stack. Expected: FAIL.

**Step 2:** Implement. **Step 3:** Run the SQL tests and the drift test. Expected: PASS. **Step 4:** Commit.

### Task 2: The two agency settings and the S104 tie (G7, S104, P3)

**Files:**
- Modify: `0323_origination_columns.sql` (seed), `0324_loan_requirements.sql` (`_recon_gates_payout`, new `_docs_gate_payout`)
- Modify: `src/lib/origination/contract.ts` (`RECON_GATES_PAYOUT_FEATURE`, new `DOCS_GATE_PAYOUT_FEATURE = 'docs_gate_payout'`)
- Reference: `src/lib/flexible-pricing-status.ts` (how admin screens read a paired setting)

**Contracts:**

```sql
-- true only when the agency's own setting is not literally false AND features.payout_uploads is literally true (S104)
public._gate_on(p_brokerage_id uuid, p_key text) RETURNS boolean
-- p_key 'recon_gates_payout' (policies, S75) or 'docs_gate_payout' (documents, S76)
```

- No seed (S110): remove 0323's `recon_gates_payout` seed; a missing key reads on, `payout_uploads` does the gating.
- Not here: turning a new agency's upload panel on (S110 item 6).
- Loans countersigned before `PAYOUT_DOCS_REQUEST_START` don't wait on `documents_collected` (S110 item 2); the date is a
  constant in the function, matching ipf-servicing's, with a test.
- S97: with documents off, a policy whose documents are missing reads `policy_confirmed` done with release basis
  `agency_gate_off`; once its documents arrive, it is compared.

**Step 1:** Add tests: setting on + uploads off reads off; setting missing + uploads on reads on; a loan countersigned before the start date doesn't wait on documents; documents off skips the comparison for missing documents only. Expected: FAIL.

**Steps 2 to 4:** Implement, run, commit.

### Task 3: The requirement rows (S102, P2, G13)

**Files:**
- Modify: `0324_loan_requirements.sql` (`_loan_requirement_rows`, `_record_payout_ready`, `loan_requirements`)
- Modify: `src/lib/origination/contract.ts` (`REQUIREMENT_KEYS`, `LoanRequirement`)
- Test: `scripts/test-loan-requirements.sql`, the drift test
- Reference: today's `policy_verified` block (0324, `req_ord := 7`): its rules move, not change

**Contracts:**

```ts
export const REQUIREMENT_KEYS = [
  'countersigned', 'down_payment_cleared', 'draw_settled', 'payees_confirmed', 'payee_account_verified',
  'documents_collected', 'policy_confirmed', 'notice_mailed',
] as const

export type LoanRequirement = {
  key: RequirementKey
  subject_id: string | null
  state: RequirementState              // waiting | done | held | waived
  holds_up: RequirementHoldsUp[]
  waiver_attestation_id: string | null
  hold_reasons: HoldReason[] | null
  waiting_on: 'agency' | 'ops' | 'insured' | 'lender' | null   // null when done or waived
  agency_visible: boolean
  // action and detail codes: later, with T17 (S110 item 4)
}

// loan_requirements gains: live: boolean (was the record_live row); outbox_id stays
```

- **`documents_collected`**, one row per financed policy:
  - Done when the policy needs no binder (D32's rule, unchanged), or a finished binder check exists for it.
  - On a split record, the policy also needs a live `loan_invoice_policies` row (`superseded_at` null) whose
    `loan_invoices.agreement_id` is this agreement.
  - Holds up the payout while `_docs_gate_payout`.
- **`policy_confirmed`**, one row per financed policy: today's `policy_verified` rules (newest finished check decides,
  an open hold reads held, lower total always holds up), plus the agency's pick (Task 4).
  - Waiting while its documents are missing, unless documents are off (S97).
  - Holds up the payout while `_recon_gates_payout`, and always for an open lower-total hold.
- **`payees_confirmed`:** unchanged (split only). The gross row waits for the agency's confirm action (S110 item 1).
- **`record_live`:** no longer a row. `loan_requirements` returns `live`, and `_record_payout_ready` keeps refusing a
  record that is not live.
- `waiting_on` and `agency_visible` are computed in this one function, per key (S101: no screen
  re-derives them). Ops-only facts (hold reasons the agency doesn't answer, the draw) are `agency_visible = false`.

**Step 1:** Add `it.each`-style rows to `scripts/test-loan-requirements.sql`:
- a split loan missing only its invoice: documents waiting, policy waiting;
- a binder-financed gross policy: both done;
- a split loan whose invoice is waived reads documents waived (the agency enters the split by hand, S58);
- an open lower total at an off agency still holds up;
- `waiting_on` for each state, including a hold the agency has answered (ops) and one it hasn't (agency).

Expected: FAIL.

**Steps 2 to 4:** Implement, run `scripts/test-loan-requirements.sql`, `scripts/test-origination-claims.sql`, and both race
tests (`npx tsx scripts/test-origination-claims-race.ts`, `npx tsx scripts/test-origination-actions-race.ts`).
Expected: PASS. Commit.

### Task 4: The agency's figure pick (S103, S110 item 3)

> **Deferred to T17 (S111, Tripp 2026-12-19, option B).** The pick lives on a binder hold (one policy), but the panel's
> answer (`loan_invoices.total_answer`) is per invoice, an invoice can cover several policies, and an invoice total
> that differs doesn't always open a hold. The pick, `figure_picked`, settled outside on any hold and removing
> `pay_bound_return_shortfall` (S42) move to T17. PR 606 shipped without them.

**Files:**
- Modify: `0323_origination_columns.sql` (columns on `reconciliation_records`; `valid_action` adds `figure_picked`),
  `0326_origination_actions.sql` (`pick_policy_figure`, `_policy_figure_options`, `resolve_reconciliation_hold`)
- Modify: `src/lib/origination/contract.ts` (outcomes, `FigureChoice`)
- Modify: `src/lib/services/payouts/agency/agency-actions.ts` `answerTotal` and `panel-model.ts`: write and read the pick
  through `pick_policy_figure` in place of `loan_invoices.total_answer` (the column stays, unread, until a later
  migration drops it)
- Test: `scripts/test-origination-actions.sql`, `scripts/test-origination-actions-race.ts` (a pick racing a claim), the
  agency-actions tests

**Contracts:**

```sql
ALTER TABLE public.reconciliation_records
  ADD COLUMN agency_pick text CHECK (agency_pick IN ('financed','binder','invoice')),
  ADD COLUMN agency_pick_cents bigint, ADD COLUMN agency_pick_document_id uuid,
  ADD COLUMN agency_pick_by uuid, ADD COLUMN agency_pick_actor_type text CHECK (agency_pick_actor_type IN ('broker','super_admin')),
  ADD COLUMN agency_pick_at timestamptz;
-- all set together or all NULL (CHECK); set only on a 'held' record carrying total_higher or total_lower;
-- the held guard (0326) allows exactly this NULL -> value write, once, and nothing else on an open hold

_policy_figure_options(p_record_id uuid) RETURNS TABLE (choice text, amount_cents bigint, document_id uuid)  -- internal

pick_policy_figure(p_record_id uuid, p_choice text, p_expected_amount_cents bigint, p_actor_type text, p_actor uuid)
  RETURNS jsonb
  -- not_held | no_amount_reason | already_picked | stale | not_an_option | confirmed | on_hold_higher | on_hold_lower
```

- **Options only, never free text:** the pick must equal one of `_policy_figure_options`, by choice and amount.
- **Who:** a broker at the deal's agency, or a super admin.
- **Scope:** the pick belongs to that hold record. A new binder makes a new record, so an old pick never resolves new
  figures.
- **`confirmed`** (the financed figure) answers the amount reasons. With no other reason, the hold is resolved through
  the same internal routine as `resolve_reconciliation_hold`. Otherwise it stays open for ops, and `waiting_on` reads
  ops.
- **`on_hold_higher` / `on_hold_lower`:** the hold stays open, the pick is shown to ops, and `waiting_on` reads ops.
- **`resolve_reconciliation_hold`:**
  - Refuses an ops answer to an amount reason unless the pick is `confirmed`, or the answer is `settled_outside`.
  - `settled_outside` (amount required) is allowed on any record. This is temporary, until O31 and O32 (S110 item 3).
  - `pay_bound_return_shortfall` answers `not_an_option` (S42).
  - The lower-total hold-up reads the hold as resolved once it is reviewed, as today.
- **Locks:** as `resolve_reconciliation_hold` (agreement, outbox, record).

**Step 1:** Add tests:
- a pick off the options is `not_an_option`, and a stale amount is `stale`;
- `confirmed` on an amount-only hold resolves it;
- `confirmed` on a hold with a carrier reason stays open, with `waiting_on` ops;
- higher and lower stay held, with `waiting_on` ops;
- ops' `settled_outside` closes a split lower-total hold;
- `pay_bound_return_shortfall` is refused;
- a second pick is `already_picked`;
- the panel's total answer now reads the pick;
- a pick racing a claim.

Expected: FAIL.

**Steps 2 to 4:** Implement, run, commit.

### Task 5: Contract, drift test and the full gate

**Files:**
- Modify: `src/lib/origination/contract.ts`, `src/lib/origination/__tests__/contract-sql-drift.test.ts`,
  `src/lib/origination/__tests__/internal-activity.test.ts` (new activity rows carry `metadata.internal`)
- Modify: `docs/activity-log-contract.md` (new action: `figure_picked`)

**Step 1:** Run `npm run test:run -- src/lib/origination` and every `scripts/test-origination-*.sql`,
`scripts/test-loan-requirements.sql` and both race scripts against a fresh local stack (`supabase db reset`, then
`supabase migration up`). Expected: PASS.

**Step 2:** Run `npm run test:run` and `npm run build`. Expected: green.

**Step 3:** Re-run each migration file a second time against the same database. Expected: no change (the files are
re-runnable today; keep them so).

**Step 4:** Update each migration header (WHAT THIS DOES, PRE-FLIGHT, POST-APPLY) for what changed. Commit.

### Task 6: The PR description

**Files:** the PR body (`gh api -X PATCH repos/crosstimbers-capital/ipf-portal/pulls/606 -f body=...`)

The description is in this order:
1. **The plain English rationale** (the "Why" above).
2. **Callouts for Grant**, each with its own rationale:
   - **S106 / T20, gross as one payout row:** today a failed or denied gross credit fails the whole funding record
     and has no Send again, which is where BPF-6336208 and the 12 refused gross credits came from. One payout row
     gives gross and split one path for S51, S100 and M1. The cost is in ipf-borrower (`createCreditPO`, the gross
     webhook branches, the sweeper, the release gate) and the Payouts card. New loans only. Confirm or redirect
     before the gross pieces are built.
   - **T15, PFA expiry:** the expiry rule (S82, S83) versus today's other clocks (finance links 7 days after pricing;
     the API price check at 168 hours or day 30; DEC-0013's 30 days, not built; nothing voids a sent PFA).
   - **S104, rollout in waves:** what turning an agency on changes for ops.
   - **S42:** `pay_bound_return_shortfall` disabled.
3. The existing Summary, Changes and apply notes, updated.

Then push to `orig-1-schema` (Tripp approved revising PR 606 in place, 2026-12-18).

## After the PR

- `bridgeline-research`: point each action's `where` at the new functions, and mark G7, G9, G10 and G13 done in
  `pr606-gap-2026-12-17.md`.
- Out of this PR, each in its own:
  - G11 (ending a signed loan);
  - G15 (the cancel paths, with `nls-pressure-test` for the NLS close, T18);
  - `loan_milestones` with ipf-borrower PR 5b;
  - acceptance and expiry with the expiry flow;
  - waiver requests with the agency's request screen;
  - the gross payouts confirmed row and the `action` and `detail` codes with T17;
  - turning on new agencies' upload panels at rollout;
  - S106, once Grant answers.
