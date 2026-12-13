import { PDFDocument, StandardFonts } from 'npm:pdf-lib'
import { addDays, parseISO, format } from 'npm:date-fns'
import { formatCityStateZip } from './address.ts'
import { drawText, drawCentered, wrapText, PAGE, CONTENT_WIDTH, VALUE_DARK } from './draw.ts'
import { drawLetterhead, drawWrappedAddressBlock, drawLabelledValue } from './notice-layout.ts'
import { drawPolicyTable, TITLE as SCHEDULE_TITLE } from './policy-table.ts'
import type { PolicyTableRow } from './policy-table.ts'

// The schedule rows are the shared table shape; re-exported under the historic
// name so existing callers keep compiling.
export type NoicPolicyRow = PolicyTableRow

export interface NoticeOfIntentData {
  insuredName: string
  insuredAddress: string
  insuredCityStateZip: string
  brokerageName: string
  brokerageAddress: string
  brokerageCityStateZip: string
  loanNumber: string
  accountBalance: string
  mailingDate: string        // ISO date
  cancellationDate: string   // ISO date
  billingDueDate: string     // ISO date
  lateFeeDeadline: string    // ISO date
  paymentDueAmount: string   // formatted USD
  latePaymentAmount: string  // formatted USD (paymentDue * 1.05)
  policies: NoicPolicyRow[]
}

// ─── Business-day mailing date ───────────────────────────────────────────────
export function getMailingDate(today: Date): Date {
  const day = today.getDay()
  if (day === 6) return addDays(today, 2) // Sat → Mon
  if (day === 0) return addDays(today, 1) // Sun → Mon
  return today
}

// ─── Main generator ───────────────────────────────────────────────────────────
export async function generateNoticeOfIntent(data: NoticeOfIntentData): Promise<Uint8Array> {
  const pdfDoc = await PDFDocument.create()
  // Reassigned when the policy schedule spills onto a continuation page.
  let page = pdfDoc.addPage([PAGE.width, PAGE.height])

  const reg  = await pdfDoc.embedFont(StandardFonts.Helvetica)
  const bold = await pdfDoc.embedFont(StandardFonts.HelveticaBold)

  const fmt      = (iso: string) => iso ? format(parseISO(iso), 'MMMM d, yyyy') : ''

  const L   = PAGE.left
  const R   = PAGE.right
  const W   = CONTENT_WIDTH
  const MID = PAGE.mid

  drawLetterhead(page, bold)

  drawCentered(page, 681, 'NOTICE OF INTENT TO CANCEL', bold, 13)

  // ── Party blocks ───────────────────────────────────────────────────────────
  // Wrapped to a column with a gutter, and everything below flows from whichever
  // block ran longer. These blocks used to be drawn as three fixed, unwrapped
  // lines, so a long insured name — "Gulf Coast Restoration & Environmental
  // Services Inc" is 235pt of a 256pt column, with no gutter at all — was drawn
  // straight over the AGENT/BROKER block beside it. Both parties are mailed a
  // certified copy, so neither addressee may be obscured.
  //
  // Same geometry as the NOC and the NOPFA. For the ordinary three-line block
  // this lands the fields and body on the baselines they have always used.
  const COL_W = MID - L - 12

  const blockY = 646
  const insuredBottom = drawWrappedAddressBlock(
    page, L,   blockY, 'INSURED',
    [data.insuredName, data.insuredAddress, data.insuredCityStateZip], COL_W, bold, reg,
  )
  const agentBottom = drawWrappedAddressBlock(
    page, MID, blockY, 'AGENT/BROKER',
    [data.brokerageName, data.brokerageAddress, data.brokerageCityStateZip], COL_W, bold, reg,
  )

  const fieldsY = Math.min(insuredBottom, agentBottom) - 30
  drawLabelledValue(page, L,   fieldsY,      'Account Number: ',    data.loanNumber,            bold, reg)
  drawLabelledValue(page, L,   fieldsY - 14, 'Account Balance: ',   data.accountBalance,        bold, reg)
  drawLabelledValue(page, MID, fieldsY,      'Mailing Date: ',      fmt(data.mailingDate),      bold, reg)
  drawLabelledValue(page, MID, fieldsY - 14, 'Cancellation Date: ', fmt(data.cancellationDate), bold, reg)

  // ── Body paragraph ─────────────────────────────────────────────────────────
  const BODY_SZ  = 9
  const BODY_LH  = 13

  const prefix  = 'TO THE INSURED: '
  const prefixW = bold.widthOfTextAtSize(prefix, BODY_SZ)
  let bodyY = fieldsY - 38
  drawText(page, L, bodyY, prefix, bold, BODY_SZ)

  const bodyText = `Your payment due ${fmt(data.billingDueDate)} on your Premium Finance Agreement has not been received. You are hereby notified that Bridgeline Premium Finance intends to cancel your policy (or policies) listed below on the Cancellation Date listed above unless payment is received by said date.`

  // Fill the first line beside the bold prefix, then wrap the rest at full width
  const firstMaxW = W - prefixW
  const words     = bodyText.split(' ')
  let firstChunk  = ''
  let wordIdx     = 0
  while (wordIdx < words.length) {
    const test = firstChunk ? `${firstChunk} ${words[wordIdx]}` : words[wordIdx]
    if (reg.widthOfTextAtSize(test, BODY_SZ) > firstMaxW) break
    firstChunk = test
    wordIdx++
  }
  if (firstChunk) drawText(page, L + prefixW, bodyY, firstChunk, reg, BODY_SZ)

  const remaining = words.slice(wordIdx).join(' ')
  if (remaining) {
    for (const line of wrapText(remaining, reg, BODY_SZ, W)) {
      bodyY -= BODY_LH
      drawText(page, L, bodyY, line, reg, BODY_SZ)
    }
  }

  // ── Bold payment lines (centered) ─────────────────────────────────────────
  const payY = bodyY - 22
  drawCentered(page, payY,           `Amount of Payment Due if received before ${fmt(data.lateFeeDeadline)}: ${data.paymentDueAmount}`,     bold, BODY_SZ)
  drawCentered(page, payY - BODY_LH, `Amount of Late Payment Due if received after ${fmt(data.lateFeeDeadline)}: ${data.latePaymentAmount}`, bold, BODY_SZ)

  // ── Disregard notice ───────────────────────────────────────────────────────
  const disregardY = payY - BODY_LH * 2 - 14
  drawText(page, L, disregardY, 'If you have already remitted the amount shown above, then please disregard this notice.', reg, BODY_SZ)

  // ── SCHEDULE OF POLICIES ───────────────────────────────────────────────────
  // Shared with the NOC: same six columns, same geometry, and the pagination
  // that keeps rows from running off the bottom of the page.
  const schedY = disregardY - 26
  drawCentered(page, schedY, SCHEDULE_TITLE, bold, 10)

  page = drawPolicyTable({ pdfDoc, page, top: schedY - 10, rows: data.policies, reg, bold })

  return pdfDoc.save()
}

// ─── Helper: build NoticeOfIntentData from scheduler context ─────────────────
export function buildNoticeOfIntentData(params: {
  insuredName: string
  insuredAddress: string | null
  insuredCity: string | null
  insuredState: string | null
  insuredZip: string | null
  brokerageName: string | null
  brokerageAddress: string | null
  brokerageCity: string | null
  brokerageState: string | null
  brokerageZip: string | null
  loanNumber: string
  payoffBalance: number | null
  today: Date
  billingDueDate: Date
  lateFeeDeadline: Date
  cancellationDeadline: Date
  totalPastDue: number | null
  policies: Array<{
    policy_number: string | null
    effective_date: string | null
    carrier_name: string | null
    mga_name: string | null
    coverage_type: string | null
    term_months: number | null
    base_premium: number | null
    earned_taxes_fees: number | null
    unearned_taxes_fees: number | null
  }>
}): NoticeOfIntentData {
  const formatUSD = (n: number | null) =>
    `$${(n ?? 0).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`

  const toISO = (d: Date) => d.toISOString().split('T')[0]

  const csz = formatCityStateZip

  const pastDue     = params.totalPastDue ?? 0
  const latePayment = Math.round(pastDue * 1.05 * 100) / 100
  const mailingDate = getMailingDate(params.today)

  return {
    insuredName:         params.insuredName || '',
    insuredAddress:      params.insuredAddress || '',
    insuredCityStateZip: csz(params.insuredCity, params.insuredState, params.insuredZip),
    brokerageName:         params.brokerageName || '',
    brokerageAddress:      params.brokerageAddress || '',
    brokerageCityStateZip: csz(params.brokerageCity, params.brokerageState, params.brokerageZip),
    loanNumber:      params.loanNumber,
    accountBalance:  formatUSD(params.payoffBalance),
    mailingDate:     toISO(mailingDate),
    cancellationDate: toISO(params.cancellationDeadline),
    billingDueDate:   toISO(params.billingDueDate),
    lateFeeDeadline:  toISO(params.lateFeeDeadline),
    paymentDueAmount:  formatUSD(pastDue),
    latePaymentAmount: formatUSD(latePayment),
    policies: params.policies.map(p => ({
      policyNumber:     p.policy_number  || '',
      effectiveDate:    p.effective_date || '',
      insuranceCompany: [p.carrier_name, p.mga_name].filter(Boolean).join(' / '),
      coverage:         p.coverage_type || '',
      termMonths:       p.term_months   ?? 12,
      premium:          formatUSD(p.base_premium),
      fees:             formatUSD(p.earned_taxes_fees),
      taxes:            formatUSD(p.unearned_taxes_fees),
    })),
  }
}
