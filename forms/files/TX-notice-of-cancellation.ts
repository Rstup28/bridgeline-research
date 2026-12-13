import { PDFDocument, StandardFonts } from 'npm:pdf-lib'
import { parseISO, format } from 'npm:date-fns'
import { drawCentered, PAGE, CONTENT_WIDTH } from './draw.ts'
import {
  drawLetterhead, drawWrappedAddressBlock, drawLabelledValue, drawRichParagraph, boldLead,
} from './notice-layout.ts'
import { drawPolicyTable, TITLE as SCHEDULE_TITLE } from './policy-table.ts'
import type { PolicyTableRow } from './policy-table.ts'

// Notice of Cancellation — Tex. Ins. Code §651.161(d)-(e); 28 TAC §25.59(a).
//
// The document that actually cancels the financed policies once the NOITC's cure
// window has run unpaid. Mailed certified to the CARRIER (the statutory
// addressee) and, concurrently, to the insured and the agent — §25.59(a) makes
// those copies required rather than courtesy, and omitting one can render the
// cancellation defective.
//
// Layout is the NOPFA's: the same letterhead, the same four-block party grid, the
// same labelled loan fields and the same SCHEDULE OF POLICIES. That is not a
// coincidence to be tidied away later — both documents address the insurer about
// the same placement, and a carrier reading them side by side should see one
// form, not two.
//
// One NOC per carrier, covering every policy that carrier wrote on this loan. The
// grouping lives in _shared/mail/instances.ts, shared with the NOPFA.

export type NocPolicyRow = PolicyTableRow

export interface NoticeOfCancellationData {
  // Party blocks. Lists of lines rather than fixed slots, because a Lloyd's
  // carrier block runs to four lines — see drawWrappedAddressBlock.
  insuredLines: string[]
  agentLines: string[]
  carrierLines: string[]
  generalAgentLines: string[]

  accountNumber: string    // BPF-nnnnnnn
  accountBalance: string   // formatted USD — the payoff balance
  mailingDate: string      // ISO
  cancellationDate: string // ISO

  policies: NocPolicyRow[]
}

// 28 TAC §25.59(a) requires this exact title on the document. registry.test.ts
// pins it.
export const TITLE = 'Notice of Cancellation'

// Rendered in caps on the page, as the approved template does. The statutory
// requirement is the wording, not the case.
const DISPLAY_TITLE = 'NOTICE OF CANCELLATION'

// Reproduced verbatim from the approved template. Both paragraphs are operative
// text — the first is the insured's notice that coverage has ended, the second is
// the instruction the carrier acts on — so neither may be paraphrased.
const INSURED_LEAD = 'TO THE INSURED:'

const INSURED_BODY = `You are hereby notified that the policy (or policies) identified below are cancelled due to your failure to pay installments in accordance with the terms and conditions of your Premium Finance Agreement. This cancellation is effective on the Cancellation Date noted above. Any payments made by you on or after the Cancellation Date will be credited to your account balance. Neither the tender nor the acceptance of such funds by Bridgeline Premium Finance shall constitute a reinstatement of the scheduled policies. Any return premiums received from the insurer will be credited to your account balance and you will be required to pay to Bridgeline Premium Finance any remaining balance due.`

const INSURER_LEAD = 'TO THE INSURER:'

// Split into runs so "HEREBY CANCELED" can be set in bold mid-sentence, as the
// approved template does — it is the operative phrase, and the emphasis is part
// of the form. (Note the template's own spelling: "cancelled" in the paragraph
// above, "CANCELED" here. Verbatim, both.)
//
// The 60-day return of gross unearned premium is the §25.63(a) advisory that
// attaches to the cancellation notice (Notice_Routing_Logic §3.5.4). Counsel
// treats it as strongly recommended rather than strictly required; it is included
// deliberately, so do not trim it as boilerplate.
const INSURER_BODY_BEFORE = `The policy (or policies) identified below are`

const INSURER_EMPHASIS = `HEREBY CANCELED`

const INSURER_BODY_AFTER = `by Bridgeline Premium Finance on behalf of the Insured pursuant to the authority granted to Bridgeline Premium Finance to cancel such policies upon the Insured’s default in payments owed to Bridgeline Premium Finance. A copy of this Notice has been mailed to the Insured and the Agent(s) identified above. Any and all unearned premiums (including unearned commission) shall be paid to Bridgeline Premium Finance within 60 days from the Cancellation Date, at the address shown above, for credit to the Insured’s account.`

const BODY_SZ = 9
const BODY_LH = 13

export async function generateNoticeOfCancellation(data: NoticeOfCancellationData): Promise<Uint8Array> {
  const pdfDoc = await PDFDocument.create()
  // Reassigned when the policy schedule spills onto a continuation page.
  let page = pdfDoc.addPage([PAGE.width, PAGE.height])

  const reg  = await pdfDoc.embedFont(StandardFonts.Helvetica)
  const bold = await pdfDoc.embedFont(StandardFonts.HelveticaBold)

  const L   = PAGE.left
  const W   = CONTENT_WIDTH
  const MID = PAGE.mid

  // Gutter, so a long insured name cannot run into the right-hand column.
  const COL_W = MID - L - 12

  // Long form, matching the NOITC. These two documents state the SAME
  // cancellation date to the same reader, so they must not disagree on how it is
  // written.
  const fmt = (iso: string) => iso ? format(parseISO(iso), 'MMMM d, yyyy') : ''

  drawLetterhead(page, bold)

  // Matches the NOITC's title baseline rather than the NOPFA's — this document
  // sits beside the NOITC in a borrower's file, and the pair should look alike.
  drawCentered(page, 681, DISPLAY_TITLE, bold, 13)

  // ── Party blocks — two rows of two ───────────────────────────────────────────
  // The second row starts beneath whichever of the first row's blocks ran longer,
  // so a long insured name cannot collide with the carrier block.
  const row1Y = 646
  const insuredBottom = drawWrappedAddressBlock(page, L,   row1Y, 'INSURED',      data.insuredLines, COL_W, bold, reg)
  const agentBottom   = drawWrappedAddressBlock(page, MID, row1Y, 'AGENT/BROKER', data.agentLines,   COL_W, bold, reg)

  const row2Y = Math.min(insuredBottom, agentBottom) - 22
  const carrierBottom = drawWrappedAddressBlock(page, L,   row2Y, 'INSURANCE COMPANY', data.carrierLines,      COL_W, bold, reg)
  const gaBottom      = drawWrappedAddressBlock(page, MID, row2Y, 'GENERAL AGENT',     data.generalAgentLines, COL_W, bold, reg)

  // ── Loan fields — two columns, two rows ──────────────────────────────────────
  const fieldsY = Math.min(carrierBottom, gaBottom) - 24
  drawLabelledValue(page, L,   fieldsY,      'Account Number: ',    data.accountNumber,         bold, reg)
  drawLabelledValue(page, MID, fieldsY,      'MAILING DATE: ',      fmt(data.mailingDate),      bold, reg)
  drawLabelledValue(page, L,   fieldsY - 14, 'Account Balance: ',   data.accountBalance,        bold, reg)
  drawLabelledValue(page, MID, fieldsY - 14, 'CANCELLATION DATE: ', fmt(data.cancellationDate), bold, reg)

  // ── Body ─────────────────────────────────────────────────────────────────────
  // Both paragraphs flow through drawRichParagraph, the same engine the NOPFA
  // uses — these two documents are the same form to a carrier reading them side
  // by side, so their body copy must not wrap by different rules.
  const lead = (text: string) => boldLead(text, BODY_SZ, reg)

  let y = drawRichParagraph({
    page, x: L, y: fieldsY - 14 - 28,
    runs: [lead(INSURED_LEAD), { text: INSURED_BODY }],
    bold, reg, size: BODY_SZ, lineHeight: BODY_LH, maxWidth: W,
  })

  y = drawRichParagraph({
    page, x: L, y: y - BODY_LH - 8,
    runs: [
      lead(INSURER_LEAD),
      { text: INSURER_BODY_BEFORE },
      { text: INSURER_EMPHASIS, bold: true },
      { text: INSURER_BODY_AFTER },
    ],
    bold, reg, size: BODY_SZ, lineHeight: BODY_LH, maxWidth: W,
  })

  // ── SCHEDULE OF POLICIES ─────────────────────────────────────────────────────
  // Shared with the NOITC and the NOPFA: same six columns, same geometry, and the
  // pagination that keeps rows from running off the bottom of the page.
  const schedY = y - 26
  drawCentered(page, schedY, SCHEDULE_TITLE, bold, 10)

  page = drawPolicyTable({ pdfDoc, page, top: schedY - 10, rows: data.policies, reg, bold })

  return pdfDoc.save()
}
