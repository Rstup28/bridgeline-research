# PR 606 revision Implementation Plan

**Goal:** Revise ipf-portal PR 606 (branch `orig-1-schema`, migrations 0322 to 0326) in place so the database rule
for when money may leave a signed loan matches the signing-to-funded design: decisions S101 to S106 and gaps G7, G9,
G10 and G13 in `bridgeline-research/workflows/signing-to-funded/pr606-gap-2026-12-17.md`.

**Architecture:** Keep PR 606's shape: requirements computed when read (S101), money claimed under one lock,
append-only waivers and holds, actions that each write their activity row in their own transaction. Change what is
computed (two rows per policy, gross payouts confirmed), add four small stores (milestones, the agency's figure pick,
waiver requests, acceptance and expiry), and build nothing for gross as a payout row until Grant answers (S106).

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
- no record of when a loan was countersigned, paid out or funded as milestones, which the stage, the error cases
  and reporting need;
- an agency setting that turns the binder check on for agencies with no way to send a binder.

This revision fixes those before anything calls PR 606, so nothing is built on the old shape.

## Decisions this plan carries out

| Id | What it means here |
|---|---|
| S101 | Keep `loan_requirements` computed on read; no `loan_conditions` table, no triggers, no sweeper re-derivation |
| S102 | Each policy gets two rows, `documents_collected` and `policy_confirmed`; the invoice counts as a document on a split loan; `payees_confirmed` applies to gross too; `record_live` becomes a precondition, `notice_mailed` stays and holds up nothing |
| S103 | The agency (or a super admin) answers an amount difference by picking one of the figures that exist, never free text; picking the financed figure clears it; a higher or lower pick stays on hold for ops; `pay_bound_return_shortfall` can no longer be chosen (S42) |
| S104 | An agency's policies and documents checks are on only while its upload panel and documents request are on (`features.payout_uploads`); the seed stays; new agencies start on |
| S105 | `loan_milestones`: one row per milestone met, written once, never changed |
| S106 | Gross as one payout row: **not built here**. A callout for Grant in the PR description (T20) |
| G7 | A second agency setting for documents (S76); off also skips the comparison for missing documents (S97) |
| G9 | Waiver requests from the agency, on documents and policies only, behind an agency setting, default off (S99) |
| G10 | `agreements.accepted_at`, `agreements.expires_at`, and the per-state acceptance working days (S80, S82, DEC-0020) |
| G13 | Each requirement row carries `waiting_on`, an `action` key, `agency_visible` and a detail code (T16, S98) |

## Points for Tripp to confirm before code (each is a recommendation)

- **P1. Two waivers or one.** S102 gives documents and policies their own waivers. BR-0065's W3 was one waiver for
  both. **Recommended:** two (`documents_collected`, `policy_confirmed`) replacing `policies_verified`, so a super
  admin can waive "no binder yet" without also waiving "the figures don't match".
- **P2. Gross payouts confirmed follows S104.** Nothing writes a gross confirmation today, so requiring it for every
  agency would stop every gross payout. **Recommended:** `payees_confirmed` holds up a gross payout only for an agency
  that is on (its upload panel carries the confirmation); split stays as today.
- **P3. New agencies start on (S104).** `payout_uploads` is off by default today. **Recommended:** the brokerage
  settings row created for a new agency sets `payout_uploads` true (the `create_brokerage_settings` trigger), in this
  PR, so the rule "a new agency starts on" is true from the day it ships.
- **P4. The detail words.** **Recommended:** SQL returns a detail code and its parameters (for example
  `binder_missing`, `figures_differ` with the policy); the screens turn them into words, so copy changes never need
  a migration.
- **P5. Milestones for loans already signed.** **Recommended:** backfill milestones 1 and 3 from facts we hold
  (`agreements.borrower_signed_at`, `broker_signed_at`); leave 2, 4, 5 and 6 for writers in later PRs. No guessed times.
- **P6. Migration files.** Nothing in 0322 to 0326 is applied. **Recommended:** fold the changes into those five files
  (main skipped those numbers for this PR), so the apply set stays five files and the reviewers' notes still point at
  the right file.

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

### Task 1: Waivable requirements split in two (P1)

**Files:**
- Modify: `supabase/migrations/0323_origination_columns.sql` (attestations `waived_requirement` CHECK, the key-shape CHECK)
- Modify: `supabase/migrations/0324_loan_requirements.sql` (`_counting_waiver`)
- Modify: `supabase/migrations/0326_origination_actions.sql` (`record_gate_override`, `withdraw_gate_override`)
- Modify: `src/lib/origination/contract.ts` (`WAIVABLE_REQUIREMENTS`)
- Test: `scripts/test-origination-schema.sql`, `scripts/test-origination-actions.sql`, `src/lib/origination/__tests__/contract-sql-drift.test.ts`

**Contracts:**

```ts
export const WAIVABLE_REQUIREMENTS = ['down_payment_cleared', 'draw_settled', 'documents_collected', 'policy_confirmed'] as const
```

- Both new waivers are stored on the agreement (as `policies_verified` was): they carry across a bounce, never to
  another agreement.
- Each keeps `policies_verified`'s rules: it covers the state it judged, a binder check finished after it reopens that
  policy, and no waiver covers an open lower-total hold.
- `already_done` is judged per requirement: documents all collected, or every policy confirmed.

**Step 1:** Add rows to the SQL tests:
- each waiver turns only its own rows to waived;
- a documents waiver leaves a figures-differ row held;
- a policies waiver leaves a missing invoice waiting.

Run: `psql -f scripts/test-origination-actions.sql` against the local stack. Expected: FAIL.

**Step 2:** Implement. **Step 3:** Run the SQL tests and the drift test. Expected: PASS. **Step 4:** Commit.

### Task 2: The two agency settings and the S104 tie (G7, S104, P3)

**Files:**
- Modify: `0323_origination_columns.sql` (seed), `0324_loan_requirements.sql` (`_recon_gates_payout`, new `_docs_gate_payout`)
- Modify: the `create_brokerage_settings` trigger function (restated in 0323) for P3
- Modify: `src/lib/origination/contract.ts` (`RECON_GATES_PAYOUT_FEATURE`, new `DOCS_GATE_PAYOUT_FEATURE = 'docs_gate_payout'`)
- Reference: `src/lib/flexible-pricing-status.ts` (how admin screens read a paired setting)

**Contracts:**

```sql
-- true only when the agency's own setting is not literally false AND features.payout_uploads is literally true (S104)
public._recon_gates_payout(p_brokerage_id uuid) RETURNS boolean   -- policies (S75)
public._docs_gate_payout(p_brokerage_id uuid)  RETURNS boolean    -- documents (S76)
```

- Seed: both keys go where `payout_uploads` is true (IPG, Internal Demo Brokerage), as today's seed does.
- A new agency's settings row gets `payout_uploads: true`, so both checks start on (P3).
- S97: with documents off, a policy whose documents are missing reads `policy_confirmed` done with release basis
  `agency_gate_off`; once its documents arrive, it is compared.

**Step 1:** Add tests: setting on + uploads off reads off; setting missing + uploads on reads on; a new brokerage gets
`payout_uploads` true; documents off skips the comparison for missing documents only. Expected: FAIL.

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
  action: RequirementAction | null     // the key of what resolves it, e.g. 'upload_binder', 'pick_figure'
  agency_visible: boolean
  detail: { code: DetailCode; params: Record<string, string | number> } | null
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
- **`payees_confirmed`:** split as today. Gross reads `payouts_released_at` as the agency's confirmation and holds up
  the payout only while `_recon_gates_payout` for the deal's agency (P2).
- **`record_live`:** no longer a row. `loan_requirements` returns `live`, and `_record_payout_ready` keeps refusing a
  record that is not live.
- `waiting_on`, `action`, `agency_visible` and `detail` are computed in this one function, per key (S101: no screen
  re-derives them). Ops-only facts (hold reasons the agency doesn't answer, the draw) are `agency_visible = false`.

**Step 1:** Add `it.each`-style rows to `scripts/test-loan-requirements.sql`:
- a split loan missing only its invoice: documents waiting, policy waiting;
- a binder-financed gross policy: both done;
- a gross loan at an agency that is off: `payees_confirmed` holds up nothing;
- an open lower total at an off agency still holds up;
- `waiting_on` and `action` for each state.

Expected: FAIL.

**Steps 2 to 4:** Implement, run `scripts/test-loan-requirements.sql`, `scripts/test-origination-claims.sql`, and both race
tests (`npx tsx scripts/test-origination-claims-race.ts`, `npx tsx scripts/test-origination-actions-race.ts`).
Expected: PASS. Commit.

### Task 4: The agency's figure pick (S103)

**Files:**
- Modify: `0323_origination_columns.sql` (new table), `0326_origination_actions.sql` (two functions;
  `resolve_reconciliation_hold`)
- Modify: `src/lib/origination/contract.ts` (outcomes, `FigureChoice`)
- Reference: `src/lib/services/payouts/agency/agency-actions.ts` `answerTotal` (the panel's existing "which total" answer
  and its `STALE` check: follow its expected-figures pattern)
- Test: `scripts/test-origination-actions.sql`, `scripts/test-origination-actions-race.ts` (a pick racing a claim)

**Contracts:**

```sql
-- service role only, append-only (a new pick supersedes, never updates)
CREATE TABLE public.policy_figure_picks (
  id uuid PRIMARY KEY, agreement_id uuid NOT NULL REFERENCES agreements ON DELETE RESTRICT,
  extraction_id uuid NOT NULL REFERENCES extractions ON DELETE RESTRICT,
  choice text NOT NULL CHECK (choice IN ('financed','binder','invoice')),
  amount_cents bigint NOT NULL, source_document_id uuid,       -- the binder or invoice the figure came from
  outcome text NOT NULL CHECK (outcome IN ('confirmed','higher','lower')),
  actor_type text NOT NULL CHECK (actor_type IN ('broker','super_admin')), actor_id uuid NOT NULL,
  picked_at timestamptz NOT NULL, superseded_at timestamptz
);  -- one live pick per (agreement_id, extraction_id)

policy_figure_options(p_agreement_id uuid, p_extraction_id uuid)
  RETURNS TABLE (choice text, amount_cents bigint, source_document_id uuid)
  -- one row per figure that exists; never a row for a figure we don't hold

pick_policy_figure(p_agreement_id uuid, p_extraction_id uuid, p_choice text, p_expected_amount_cents bigint,
                   p_actor_type text, p_actor uuid) RETURNS jsonb
  -- outcomes: not_live | no_difference | stale (the expected amount no longer matches the option) |
  --           not_an_option | confirmed | on_hold_higher | on_hold_lower
```

- **Options only, never free text:** the pick must equal one row of `policy_figure_options`, matched by choice and
  amount.
- A broker actor must belong to the deal's agency; a super admin goes through `_require_super_admin`.
- **`confirmed`** (picking the financed figure) answers the hold's amount reasons (`total_higher`, `total_lower`). If
  they were the hold's only reasons, the hold is resolved exactly as `resolve_reconciliation_hold` resolves it (one
  shared internal routine, same activity row, `actor_type` of the picker). If other reasons remain, the hold stays
  open for ops on those.
- **`on_hold_higher` / `on_hold_lower`:** the hold stays open, and the pick is recorded and shown to ops, who handle
  it by hand until O31 and O32 are designed.
- `resolve_reconciliation_hold`:
  - It no longer accepts an answer to `total_higher` or `total_lower` from ops unless a live pick is `confirmed`.
  - It no longer accepts `pay_bound_return_shortfall` (S42): that value stays in the code, but the function answers
    `not_an_option` for it.
  - `settled_outside` stays for a gross credit recorded outside.
- Takes the same locks as `resolve_reconciliation_hold` (agreement, outbox, record).

**Step 1:** Add tests:
- the options list only figures that exist;
- a pick off the list is `not_an_option`;
- a stale amount is `stale`;
- `confirmed` on an amount-only hold resolves it;
- `confirmed` on a hold with a carrier reason leaves it open;
- higher and lower stay held;
- ops can't answer an amount reason without a confirmed pick;
- `pay_bound_return_shortfall` is refused;
- a pick racing a claim: the claim sees it, or the pick waits.

Expected: FAIL.

**Steps 2 to 4:** Implement, run, commit.

### Task 5: `loan_milestones` (S105, P5)

**Files:**
- Modify: `0323_origination_columns.sql` (table, guard, backfill), `0326_origination_actions.sql` (writer)
- Modify: `src/lib/origination/contract.ts` (`MILESTONES`)
- Test: `scripts/test-origination-schema.sql`, `scripts/test-origination-actions.sql`

**Contracts:**

```sql
CREATE TABLE public.loan_milestones (
  agreement_id uuid NOT NULL REFERENCES agreements ON DELETE RESTRICT,
  milestone smallint NOT NULL CHECK (milestone BETWEEN 1 AND 6),
  met_at timestamptz NOT NULL,
  met_by text NOT NULL,          -- what met it: 'insured_signed', 'gate_4_opened', ... (closed set in contract.ts)
  source_id uuid,                -- the row that met it (payment, outbox, payout), when there is one
  PRIMARY KEY (agreement_id, milestone)
);  -- service role only; BEFORE UPDATE OR DELETE trigger raises (written once, never changed)

record_milestone(p_agreement_id uuid, p_milestone smallint, p_met_by text, p_source_id uuid, p_met_at timestamptz)
  RETURNS jsonb   -- outcomes: recorded | already_met (the first time stands)
```

- Backfill (P5): milestone 1 from `agreements.borrower_signed_at`, milestone 3 from `broker_signed_at`, for every live,
  non-test agreement. Nothing else is backfilled.
- No caller in this PR: ipf-borrower PR 5b writes 2, 4, 5 and 6, and the portal writes 1 and 3.

**Step 1:** Tests: written once; a second call is `already_met` and keeps the first time; update and delete raise;
the backfill writes only 1 and 3. Expected: FAIL. **Steps 2 to 4:** Implement, run, commit.

### Task 6: Acceptance and expiry columns (G10)

**Files:**
- Modify: `0323_origination_columns.sql`
- Modify: `src/lib/origination/contract.ts`
- Test: `scripts/test-origination-schema.sql`

**Contracts:**

```sql
ALTER TABLE public.agreements ADD COLUMN accepted_at timestamptz, ADD COLUMN expires_at timestamptz;
-- accepted_at: written once (a guard refuses clearing or changing it: S5)
CREATE TABLE public.jurisdiction_settings (state text PRIMARY KEY CHECK (state ~ '^[A-Z]{2}$'),
  acceptance_working_days smallint NOT NULL CHECK (acceptance_working_days BETWEEN 0 AND 30));
-- seed: ('TX', 3). Service role only.
```

- Nothing writes `accepted_at` or `expires_at` in this PR. Their writers (acceptance at the earlier of the down payment
  settling and N working days after countersignature, S80; expiry at the later of the earliest policy effective date
  plus 10 days and sent plus 7 days, S82) come with the PRs that build those flows.

**Steps 1 to 4:** Test the shape and the write-once guard, implement, run, commit.

### Task 7: Waiver requests (G9, S99)

**Files:**
- Modify: `0323_origination_columns.sql` (table, the `waiver_requests` feature key: no seed, absent reads off),
  `0326_origination_actions.sql` (two functions)
- Modify: `src/lib/origination/contract.ts`
- Test: `scripts/test-origination-actions.sql`

**Contracts:**

```sql
CREATE TABLE public.waiver_requests (
  id uuid PRIMARY KEY, agreement_id uuid NOT NULL REFERENCES agreements ON DELETE RESTRICT,
  requirement text NOT NULL CHECK (requirement IN ('documents_collected','policy_confirmed')),
  reason text NOT NULL CHECK (char_length(btrim(reason)) BETWEEN 10 AND 2000),
  requested_by uuid NOT NULL, requested_at timestamptz NOT NULL,
  decision text CHECK (decision IN ('approved','declined')), decided_by uuid, decided_at timestamptz,
  decision_reason text, attestation_id uuid REFERENCES attestations ON DELETE RESTRICT
);  -- one open request per (agreement_id, requirement); service role only

request_waiver(p_agreement_id uuid, p_requirement text, p_reason text, p_broker uuid) RETURNS jsonb
  -- not_enabled (the deal's agency has features.waiver_requests not literally true) | not_live | not_signed |
  -- already_done | already_open | requested
decide_waiver_request(p_request_id uuid, p_decision text, p_reason text, p_actor uuid) RETURNS jsonb
  -- not_found | already_decided | approved (calls record_gate_override's routine; stores attestation_id) | declined
```

- The broker must belong to the deal's agency. Deciding needs `_require_super_admin`.
- Telling the agency the outcome is a later PR (an email); this PR writes the activity row only.

**Steps 1 to 4:** Test each outcome, implement, run, commit.

### Task 8: Contract, drift test and the full gate

**Files:**
- Modify: `src/lib/origination/contract.ts`, `src/lib/origination/__tests__/contract-sql-drift.test.ts`,
  `src/lib/origination/__tests__/internal-activity.test.ts` (new activity rows carry `metadata.internal`)
- Modify: `docs/activity-log-contract.md` (new actions: figure picked, waiver requested, waiver request decided,
  milestone met if logged)

**Step 1:** Run `npm run test:run -- src/lib/origination` and every `scripts/test-origination-*.sql`,
`scripts/test-loan-requirements.sql` and both race scripts against a fresh local stack (`supabase db reset`, then
`supabase migration up`). Expected: PASS.

**Step 2:** Run `npm run test:run` and `npm run build`. Expected: green.

**Step 3:** Re-run each migration file a second time against the same database. Expected: no change (the files are
re-runnable today; keep them so).

**Step 4:** Update each migration header (WHAT THIS DOES, PRE-FLIGHT, POST-APPLY) for what changed. Commit.

### Task 9: The PR description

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
- Out of this PR, each in its own: G11 (ending a signed loan), G15 (the cancel paths, with `nls-pressure-test` for the
  NLS close, T18), the writers of `accepted_at`, `expires_at` and the milestones, the agency's pick screen, and S106 once
  Grant answers.
