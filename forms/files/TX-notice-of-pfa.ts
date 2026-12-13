import { PDFDocument, StandardFonts } from 'npm:pdf-lib'
import { parseISO, format } from 'npm:date-fns'
import { drawText, drawCentered, wrapText, PAGE, CONTENT_WIDTH, VALUE_DARK } from './draw.ts'
import {
  drawLetterhead, drawWrappedAddressBlock, drawLabelledValue, drawRichParagraph, boldLead,
} from './notice-layout.ts'
import { drawPolicyTable, TITLE as SCHEDULE_TITLE } from './policy-table.ts'
import type { PolicyTableRow } from './policy-table.ts'

// Notice of Premium Finance Agreement — 28 TAC §25.64(a); Tex. Ins. Code §651.165.
//
// Tells the INSURER that a policy's premium is financed and that Bridgeline holds
// a power of attorney over the unearned premium. Must reach the insurer within 30
// days of PFA acceptance; it is what arms the direct 60-day gross-UEP return
// (§651.162, §25.10(a)) instead of the 120-day window (§25.10(b)).
//
// Layout mirrors the approved template and the two filled examples in
// ipf-portal/docs (BPF-2090044 Kinsale, BPF-7664806 Lloyd's/Beazley). Both are one
// page. The letterhead, the four-block party grid, the labelled loan fields and
// the SCHEDULE OF POLICIES all come from the shared modules the NOITC uses — the
// schedule in particular is byte-identical, down to the "Insurance Company and
// General Agent" and "Premium Financed" column headers.
//
// Unlike the NOITC (28 TAC §25.58(a)) and the NOC (§25.59(a)), no statute fixes
// this document's title string, so it renders title-case exactly as the approved
// template does rather than in caps.

export type NopfaPolicyRow = PolicyTableRow

export interface NoticeOfPfaData {
  // Party blocks. Each is a list of lines that wrap within its column, because a
  // Lloyd's carrier block runs to four lines and no fixed slot count holds it.
  insuredLines: string[]
  agentLines: string[]
  carrierLines: string[]
  generalAgentLines: string[]

  // Loan fields.
  acceptanceDate: string   // ISO
  accountNumber: string    // BPF-nnnnnnn
  premiumFinanced: string  // formatted USD — the total across this notice's policies
  premiumPayee: string

  policies: NopfaPolicyRow[]
}

export const TITLE = 'Notice of Premium Finance Agreement'

// Reproduced verbatim from the approved template. These are the conditions
// Bridgeline asks the insurer to report back on; the wording is the carrier's
// standing instruction and must not be paraphrased.
const INSURER_NOTICE_ITEMS = [
  'The policy (or policies) identified herein is not in full force and effect or if the premium has been fully earned.',
  'The details of the policy (or policies) vary from Insurer’s records or the Insurer is aware of any other discrepancies.',
  'The policy (or policies) requires more than Ten (10) days notice of cancellation by any party.',
  'A general agent or any other agent not identified herein should be notified.',
  'The policy is subject to a minimum earned premium or includes a fully earned policy fee.',
  'Any notice from the Insurer to the Insured or Agent of an additional or return premium arising under the financed policies.',
] as const

// Split from the body so it can be set in bold, as on the approved template.
const BODY_LEAD = 'PLEASE TAKE NOTICE'

const BODY = `that Bridgeline Premium Finance has entered into a Premium Finance Agreement, subject to the conditions set forth therein, with the Insured noted above under which it has agreed to advance the premiums on the policy (or policies) described in the Schedule of Policies below. Under the terms of the Premium Finance Agreement the Insured has assigned and directed payment to Bridgeline Premium Finance of any and all unearned premium under each such policy and, for commercial policies, any loss payments due under the policy that reduce unearned premium and has granted Bridgeline Premium Finance power of attorney to cancel the policies in accordance with Tex. Ins. Code § 651.160. In the event of default in payment by the Insured, Bridgeline Premium Finance will cancel the policy (or policies) in accordance with the rights granted to Bridgeline Premium Finance under the Premium Finance Agreement. All unearned premiums shall be payable to Bridgeline Premium Finance at the address above.`

const INSURER_NOTICE_LEAD = 'NOTICE BY INSURANCE COMPANY.'
const INSURER_NOTICE_INTRO =
  'Bridgeline Premium Finance requests immediate notification of any of the following:'

const BODY_SZ = 8
const BODY_LH = 11

export async function generateNoticeOfPfa(data: NoticeOfPfaData): Promise<Uint8Array> {
  const pdfDoc = await PDFDocument.create()
  // Reassigned when the policy schedule spills onto a continuation page.
  let page = pdfDoc.addPage([PAGE.width, PAGE.height])

  const reg  = await pdfDoc.embedFont(StandardFonts.Helvetica)
  const bold = await pdfDoc.embedFont(StandardFonts.HelveticaBold)

  const L   = PAGE.left
  const W   = CONTENT_WIDTH
  const MID = PAGE.mid

  // Column width for the party blocks, with a gutter so the left column cannot
  // run into the right one.
  const COL_W = MID - L - 12

  // MM/DD/YYYY. The two reference examples disagree on this (06/17/2026 vs
  // "May 12, 2026"); the numeric form matches the schedule's effective-date
  // column, so the document is internally consistent.
  const fmt = (iso: string) => iso ? format(parseISO(iso), 'MM/dd/yyyy') : ''

  drawLetterhead(page, bold)

  drawCentered(page, 690, TITLE, bold, 13)

  // ── Party blocks — two rows of two ─────────────────────────────────────────
  // The second row starts beneath whichever of the first row's blocks ran
  // longer, so a long insured name cannot collide with the carrier block.
  const row1Y = 658
  const insuredBottom = drawWrappedAddressBlock(page, L,   row1Y, 'INSURED',      data.insuredLines, COL_W, bold, reg)
  const agentBottom   = drawWrappedAddressBlock(page, MID, row1Y, 'AGENT/BROKER', data.agentLines,   COL_W, bold, reg)

  const row2Y = Math.min(insuredBottom, agentBottom) - 22
  const carrierBottom = drawWrappedAddressBlock(page, L,   row2Y, 'INSURANCE COMPANY', data.carrierLines,      COL_W, bold, reg)
  const gaBottom      = drawWrappedAddressBlock(page, MID, row2Y, 'GENERAL AGENT',     data.generalAgentLines, COL_W, bold, reg)

  // ── Loan fields — two columns, two rows ────────────────────────────────────
  const fieldsY = Math.min(carrierBottom, gaBottom) - 24
  drawLabelledValue(page, L,   fieldsY,      'Acceptance Date: ', fmt(data.acceptanceDate), bold, reg)
  drawLabelledValue(page, MID, fieldsY,      'Premium Financed: ', data.premiumFinanced,    bold, reg)
  drawLabelledValue(page, L,   fieldsY - 14, 'Account Number: ',  data.accountNumber,       bold, reg)
  drawLabelledValue(page, MID, fieldsY - 14, 'Premium Payee: ',   data.premiumPayee,        bold, reg)

  // ── Body ───────────────────────────────────────────────────────────────────
  // A bold lead-in is just a two-run paragraph. One layout engine across all
  // three notices, so the NOPFA and the NOC cannot wrap their body copy by
  // different rules while claiming to be the same form.
  const lead = (text: string) => boldLead(text, BODY_SZ, reg)

  let y = drawRichParagraph({
    page, x: L, y: fieldsY - 14 - 24,
    runs: [lead(BODY_LEAD), { text: BODY }],
    bold, reg, size: BODY_SZ, lineHeight: BODY_LH, maxWidth: W,
  })

  // ── NOTICE BY INSURANCE COMPANY ────────────────────────────────────────────
  y = drawRichParagraph({
    page, x: L, y: y - BODY_LH - 8,
    runs: [lead(INSURER_NOTICE_LEAD), { text: INSURER_NOTICE_INTRO }],
    bold, reg, size: BODY_SZ, lineHeight: BODY_LH, maxWidth: W,
  })
  y -= BODY_LH

  // Hanging indent: the number sits in the margin and continuation lines align
  // under the item text, not under the number.
  const NUM_W = 14
  for (let i = 0; i < INSURER_NOTICE_ITEMS.length; i++) {
    const label = `${i + 1}.`
    drawText(page, L, y, label, reg, BODY_SZ, VALUE_DARK)
    for (const line of wrapText(INSURER_NOTICE_ITEMS[i], reg, BODY_SZ, W - NUM_W)) {
      drawText(page, L + NUM_W, y, line, reg, BODY_SZ, VALUE_DARK)
      y -= BODY_LH
    }
  }

  // ── SCHEDULE OF POLICIES ───────────────────────────────────────────────────
  // Shared with the NOITC and the NOC: same six columns, same geometry, and the
  // pagination that keeps rows from running off the bottom of the page.
  const schedY = y - 14
  drawCentered(page, schedY, SCHEDULE_TITLE, bold, 10)

  page = drawPolicyTable({ pdfDoc, page, top: schedY - 10, rows: data.policies, reg, bold })

  return pdfDoc.save()
}
