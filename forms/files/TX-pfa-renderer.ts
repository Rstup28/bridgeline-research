/**
 * IPFA PDF Service
 *
 * Generates Premium Finance Agreement PDFs using pdf-lib. Currently a 5-page document:
 * - Page 1: Header, financials (A/B/C), LOAN DISCLOSURES, payment schedule, signatures
 * - Page 2: Appendix A - Schedule of Policies (dynamic rows)
 * - Pages 3-4: the numbered legal clauses, packed by computeClausePageRanges
 * - Page 5: Agent/Broker Representations
 *
 * The clause page count is DERIVED, and page 1's prose cites those page numbers literally, so a
 * copy change that adds a clause page also falsifies the contract - see the assertions in
 * __tests__/pfa-rendered-pdf.test.ts.
 *
 * Uses pdf-lib for PDF generation with embedded fonts.
 */

import { PDFDocument, rgb, StandardFonts, PDFFont, PDFPage } from 'pdf-lib'
import { IPFAData, PolicyRow, IPFAGenerationOptions, IPFAGenerationResult, ANCHOR_FORMATS, AnchorFormat } from './ipfa-pdf.types'
import { PricingProposalWithAggregation } from '../pfa-aggregation/aggregation.types'
import { ApplicationRecord } from '@/types/application'
import { formatCityStateZip } from '@/lib/services/application/resolve-insured'
import {
  InsuredData,
  BrokerData,
  formatDateShort,
  formatMEPPercentage,
  calculatePolicyTermMonths
} from '../agreement/agreement-parties.types'
import {
  computeFirstPaymentDate,
  dayOrdinal,
  formatPaymentDate,
} from '@/lib/dates/first-payment-date'
import { PFA_TEMPLATE } from './templates/pfa-2026-08-03'
import type { LegalClause } from './templates/pfa-2026-08-03'
import { assembleCompensationDisclosure } from './compensation-disclosure'
import { totalOfPayments } from './total-of-payments'


// =============================================================================
// DESIGN CONSTANTS
// =============================================================================

// Page dimensions (US Letter)
const PAGE_WIDTH = 612
const PAGE_HEIGHT = 792
const MARGIN = 36           // 0.5 inch margins
const CONTENT_WIDTH = PAGE_WIDTH - (MARGIN * 2)

// Colors (RGB normalized 0-1)
const COLORS = {
  black: rgb(0, 0, 0),
  white: rgb(1, 1, 1),
  gray: rgb(0.5, 0.5, 0.5),
  lightGray: rgb(0.94, 0.94, 0.94),  // #f0f0f0
  mediumGray: rgb(0.8, 0.8, 0.8),
}

// Typography sizes
const FONT_SIZES = {
  title: 14,
  subtitle: 12,
  sectionHeader: 11,
  body: 10,
  small: 9,
  tiny: 8,
  legal: 7,
  micro: 6,
}

/**
 * Page-1 geometry that SignWell's signing fields are calibrated against.
 *
 * **Exported so `signwell-coordinate-alignment.test.ts` can derive its expectations from the values
 * the generator actually draws with.** That test used to keep its own copies of these numbers — and
 * consequently stayed green while the signature block moved 8pt, because its duplicate of
 * `formHeight = 420` no longer existed in this file at all.
 *
 * SignWell overlays `IPFA_SIGNING_FIELDS` at absolute 96 DPI top-left coordinates; nothing at runtime
 * reconciles them with this layout. Changing any value here moves the printed lines out from under
 * the signing fields, so it requires re-calibrating those fields and re-checking a real SignWell
 * document. `pfa-rendered-pdf.test.ts` additionally asserts the rendered caption against the field.
 */
export const PAGE1_SIGNATURE_GEOMETRY = {
  /** Top of the bordered form box (`y = PAGE_HEIGHT - MARGIN - 48`). */
  formTop: PAGE_HEIGHT - MARGIN - 48,
  /** Floor for the box height. It may grow beyond this, which moves everything below it. */
  minFormHeight: 420,
  /** SIGNATURES heading sits this far below the box. */
  sigSectionGap: 18,
  /** Signature row starts this far below the SIGNATURES heading. */
  sigRowGap: 20,
  /** Signature/date rules are drawn this far below the row start. */
  lineOffset: 25,
  /** Captions are drawn this far below the row start (10pt under the rules). */
  captionOffset: 35,
  sigLineWidth: 160,
  dateLineWidth: 70,
  gapBetweenSigAndDate: 15,
  gapBetweenPairs: 40,
} as const

/**
 * Typography for the numbered legal clauses on PDF pages 3-5. **Unchanged values** — exported only
 * so `pfa-clause-layout.test.ts` can measure page fit against the real constants instead of
 * duplicating them, which is how a layout test silently stops testing the layout.
 *
 * These four numbers determine how much copy fits on a clause page, so changing any of them means
 * re-checking pagination — `computeClausePageRanges` and the layout tests follow from them.
 */
/** The clause whose tail carries the per-deal compensation disclosure. Identity, not ordinal. */
export const COMPENSATION_CLAUSE_TITLE = 'INSURANCE AGENT OR BROKER'

export const CLAUSE_TYPOGRAPHY = {
  fontSize: FONT_SIZES.tiny, // 8pt
  lineHeight: 10,
  indent: 15, // body is indented under the clause number
  gapAfterClause: 8,
} as const

/**
 * Greedy word wrap. **The single source of truth for wrapping** — `drawWrappedText` draws exactly
 * these lines and `computeClausePageRanges` measures exactly these lines, so pagination cannot
 * disagree with what is rendered.
 */
function wrapLines(text: string, font: PDFFont, fontSize: number, maxWidth: number): string[] {
  const lines: string[] = []
  let line = ''
  for (const word of text.split(' ')) {
    const candidate = line + (line ? ' ' : '') + word
    if (font.widthOfTextAtSize(candidate, fontSize) > maxWidth && line) {
      lines.push(line)
      line = word
    } else {
      line = candidate
    }
  }
  if (line) lines.push(line)
  return lines
}

/** Height one clause occupies: its number/title line, its wrapped body, and the gap after it. */
function clauseHeight(clause: LegalClause, font: PDFFont): number {
  const { fontSize, lineHeight, indent, gapAfterClause } = CLAUSE_TYPOGRAPHY
  const bodyLines = wrapLines(clause.content, font, fontSize, CONTENT_WIDTH - indent)
  return lineHeight + bodyLines.length * lineHeight + gapAfterClause
}

/**
 * The clause list for one specific PFA: the static template, with the deal's compensation
 * disclosure appended to the INSURANCE AGENT OR BROKER clause (BRI-289 task 2).
 *
 * Matched by clause TITLE, never by ordinal. The clause moved from #12 to #11 in this very
 * refresh, and the PRD is explicit that the logic must key on identity — `drawLegalTermsPartial`
 * numbers clauses by array position, so an ordinal here would rot the moment a clause is added.
 *
 * Everything downstream — pagination included — must use THIS list rather than PFA_TEMPLATE.clauses,
 * or a long disclosure could be measured against the wrong text and repaginate the document.
 */
export function resolveClauses(data: IPFAData): readonly LegalClause[] {
  const disclosure = data.agent_compensation_disclosure?.trim()
  if (!disclosure) return PFA_TEMPLATE.clauses

  return PFA_TEMPLATE.clauses.map((clause) =>
    clause.title === COMPENSATION_CLAUSE_TITLE
      ? { ...clause, content: `${clause.content} ${disclosure}` }
      : clause
  )
}
/**
 * Packs the numbered clauses onto as few pages as they fit on, filling each page before breaking.
 *
 * Returns 1-based inclusive `[from, to]` ranges, one per clause page. Every clause appears exactly
 * once, in order, and no page exceeds the printable height.
 *
 * `FILL_LIMIT` leaves a little headroom rather than filling to the last point: at 100% a one-word
 * change to any clause silently pushes content past the margin, and `drawWrappedText` has no bounds
 * check to stop it. The rendered-PDF tests assert both the margin and that the page numbers quoted
 * in the page-1 prose still match the pagination this produces — if a copy edit adds a page, those
 * fail loudly instead of leaving the contract citing pages that no longer hold what it claims.
 */
export function computeClausePageRanges(
  font: PDFFont,
  // Required on purpose: defaulting to PFA_TEMPLATE.clauses let callers paginate the STATIC list
  // while production paginates the RESOLVED one (with the per-deal disclosure). Two test suites
  // were doing exactly that.
  clauses: readonly LegalClause[]
): Array<readonly [number, number]> {
  const FILL_LIMIT = 0.95
  const available = (PAGE_HEIGHT - MARGIN * 2) * FILL_LIMIT

  const ranges: Array<readonly [number, number]> = []
  let from = 1
  let used = 0

  clauses.forEach((clause, index) => {
    const n = index + 1
    const height = clauseHeight(clause, font)
    if (used > 0 && used + height > available) {
      ranges.push([from, n - 1])
      from = n
      used = 0
    }
    used += height
  })
  if (from <= clauses.length) ranges.push([from, clauses.length])

  return ranges
}

// =============================================================================
// HELPER FUNCTIONS
// =============================================================================

/**
 * Format currency with $ and commas
 */
function formatCurrency(amount: number): string {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  }).format(amount)
}

/**
 * Format currency without cents for display
 */
function formatCurrencyWhole(amount: number): string {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
    minimumFractionDigits: 0,
    maximumFractionDigits: 0,
  }).format(amount)
}

/**
 * Round number to 2 decimal places
 */
function roundCurrency(value: number): number {
  return Math.round(value * 100) / 100
}

// =============================================================================
// DATA BUILDER FUNCTION
// =============================================================================

/**
 * Build IPFAData from pricing proposal and application data
 * Mirrors the field mapping logic from field-mapper.ts
 */
export function buildIPFAData(
  proposal: PricingProposalWithAggregation,
  application: ApplicationRecord,
  insured: InsuredData,
  broker: BrokerData,
  nlsLoanNumber?: string
): IPFAData {
  // Account number: Use NLS loan number if available, fallback to app ID
  const accountNumber = nlsLoanNumber || application.id.slice(0, 8)

  // Extract policies from coverage_summary (handles both old array and new object format)
  const extractPolicies = (summary: any): any[] => {
    if (!summary) return []
    if (Array.isArray(summary)) return summary
    if (summary.policies && Array.isArray(summary.policies)) return summary.policies
    return []
  }

  const rawPolicies = extractPolicies(proposal.coverage_summary)

  // Compute first payment date: use stored value or compute from policies
  const firstPaymentDateStr = (proposal as any).first_payment_date
    || computeFirstPaymentDate(rawPolicies)

  // Map to PolicyRow format
  const policies: PolicyRow[] = rawPolicies.map((p: any) => {
    const carrierName = p.carrier_name || ''
    const mgaName = p.mga_name || ''
    const fullCarrierName = mgaName && carrierName !== mgaName
      ? `${carrierName} / ${mgaName}`
      : carrierName

    return {
      policy_number: p.policy_number?.trim() || 'TBD',
      effective_date: formatDateShort(p.effective_date),
      carrier_name: fullCarrierName,
      coverage_type: p.coverage_type || '',
      mep_percentage: formatMEPPercentage(p.mep_percentage),
      term_months: p.term_months ?? calculatePolicyTermMonths(p.effective_date, p.expiration_date),
      premium: p.premium || 0,
    }
  })

  // Compensation disclosure (BRI-289 task 2). Computed here, where the proposal is already in
  // scope, so the figure is bound to the SAME finance_amount that prints in the TILA
  // AMOUNT FINANCED box and the two can never disagree on the document.
  //
  // The wholesaler channel is derived rather than passed in: pricing/generate computes
  // wholesaler_spread_amount as exactly zero unless the application is wholesaler-attributed, so
  // a non-zero figure already implies the channel. That keeps both PFA surfaces in step without a
  // caller having to remember a flag — one who forgot would silently drop the wholesaler
  // disclosure on one surface only. See PRD §8.6, which predates the field.
  const { disclosure: compensationDisclosure, dataError } = assembleCompensationDisclosure({
    financeAmount: proposal.finance_amount,
    agencySpreadAmount: proposal.agency_spread_amount,
    wholesalerSpreadAmount: proposal.wholesaler_spread_amount,
    isWholesalerChannel: (proposal.wholesaler_spread_amount ?? 0) > 0,
  })

  // Loud on purpose. A PFA that silently omits a compensation disclosure it should have carried is
  // exactly the failure PRD §5 says to escalate, and it would otherwise reach SignWell and be
  // signed with no trace anywhere. Surfacing it here covers both PFA surfaces at once.
  if (dataError) {
    console.error(
      `[ipfa-pdf] compensation disclosure omitted for application ${application.id}: ${dataError}`,
      {
        application_id: application.id,
        proposal_id: proposal.id,
        finance_amount: proposal.finance_amount,
        agency_spread_amount: proposal.agency_spread_amount,
        wholesaler_spread_amount: proposal.wholesaler_spread_amount,
      }
    )
  }
  return {
    // Account identifiers
    account_number: accountNumber,
    quote_number: accountNumber,

    // Financial - Core terms
    total_premium: roundCurrency(proposal.total_premium),
    down_payment: roundCurrency(proposal.down_payment_amount),
    principal_balance: roundCurrency(proposal.finance_amount),

    // TILA disclosures
    amount_financed: roundCurrency(proposal.finance_amount),
    finance_charge: roundCurrency(proposal.finance_charge),
    total_of_payments: totalOfPayments(proposal),
    apr: roundCurrency(proposal.apr),

    // Payment schedule
    num_payments: Math.round(proposal.term_months),
    monthly_payment: roundCurrency(proposal.monthly_payment),
    payment_day: dayOrdinal(firstPaymentDateStr),
    first_payment_date: formatPaymentDate(firstPaymentDateStr),

    // Insured
    ins_name: insured.name || '',
    ins_street: insured.street || '',
    ins_city: insured.city || '',
    ins_state: insured.state || '',
    ins_zip: insured.zip || '',
    ins_email: insured.email || '',

    // Broker
    bro_name: broker.name || '',
    bro_street: broker.street || '',
    bro_city: broker.city || '',
    bro_state: broker.state || '',
    bro_zip: broker.zip || '',
    bro_email: broker.email || '',

    // Compensation disclosure (BRI-289 task 2). Computed here, where the proposal is already in
    // scope, so the figure is bound to the SAME finance_amount that prints in the TILA
    // AMOUNT FINANCED box and the two can never disagree on the document.
    //
    // The wholesaler channel is derived rather than passed in: pricing/generate computes
    // wholesaler_spread_amount as zero unless the application is wholesaler-attributed ("Zero
    // when there’s no wholesaler attribution"), so a non-zero figure already implies the
    // channel. That keeps both PFA surfaces in step without a caller having to remember to pass
    // a flag — a caller who forgot would silently drop the wholesaler disclosure.
    agent_compensation_disclosure: compensationDisclosure,

    // Policies
    policies,
  }
}

// =============================================================================
// PDF GENERATION SERVICE
// =============================================================================

export class IPFAPdfService {
  private fonts: {
    regular: PDFFont
    bold: PDFFont
  } | null = null

  /**
   * Generate complete IPFA PDF
   */
  async generatePdf(
    data: IPFAData,
    options: IPFAGenerationOptions = {}
  ): Promise<IPFAGenerationResult> {
    const { includeSignatureAnchors = true, visibleAnchors = false, anchorFormat = 'docusign' } = options

    // Create PDF document
    const pdfDoc = await PDFDocument.create()

    // Embed fonts
    const regularFont = await pdfDoc.embedFont(StandardFonts.Helvetica)
    const boldFont = await pdfDoc.embedFont(StandardFonts.HelveticaBold)
    this.fonts = { regular: regularFont, bold: boldFont }

    // Generate all pages
    // Page 1: Header, financials, TILA, payment schedule, signatures
    this.drawPage1(pdfDoc, data, includeSignatureAnchors, visibleAnchors, anchorFormat)
    // Page 2: Appendix A - Schedule of Policies
    this.drawPage3(pdfDoc, data)
    // Pages 3+: the numbered legal clauses, packed onto as few pages as they fit
    this.drawClausePages(pdfDoc, data)
    // Final page: Agent/Broker Representations (page 5 today; it follows the clause pages)
    this.drawPage6(pdfDoc, data)

    // Serialize to buffer
    const pdfBytes = await pdfDoc.save()

    return {
      pdfBuffer: Buffer.from(pdfBytes),
      pageCount: pdfDoc.getPageCount(),
    }
  }

  // ===========================================================================
  // PAGE 1: Header, Financials, TILA, Payment Schedule
  // ===========================================================================

  private drawPage1(pdfDoc: PDFDocument, data: IPFAData, includeAnchors: boolean, visibleAnchors: boolean, anchorFormat: AnchorFormat = 'docusign'): void {
    const { regular, bold } = this.fonts!
    const page = pdfDoc.addPage([PAGE_WIDTH, PAGE_HEIGHT])
    let y = PAGE_HEIGHT - MARGIN

    // === HEADER ===
    // Left: Company info
    page.drawText('Bridgeline Premium Finance', {
      x: MARGIN,
      y: y,
      size: FONT_SIZES.small,
      font: bold,
      color: COLORS.black,
    })
    y -= 11
    page.drawText('10000 Memorial Dr, Ste 740', {
      x: MARGIN,
      y,
      size: FONT_SIZES.tiny,
      font: regular,
      color: COLORS.black,
    })
    y -= 10
    page.drawText('Houston, TX 77024', {
      x: MARGIN,
      y,
      size: FONT_SIZES.tiny,
      font: regular,
      color: COLORS.black,
    })

    // Center: Title
    const titleText = 'PREMIUM FINANCE AGREEMENT'
    const titleWidth = bold.widthOfTextAtSize(titleText, FONT_SIZES.title)
    page.drawText(titleText, {
      x: (PAGE_WIDTH - titleWidth) / 2,
      y: PAGE_HEIGHT - MARGIN - 6,
      size: FONT_SIZES.title,
      font: bold,
      color: COLORS.black,
    })

    // Right: Contact info
    const rightX = PAGE_WIDTH - MARGIN
    page.drawText('Mail: PO Box 55306, Houston, TX 77255', {
      x: rightX - regular.widthOfTextAtSize('Mail: PO Box 55306, Houston, TX 77255', FONT_SIZES.tiny),
      y: PAGE_HEIGHT - MARGIN,
      size: FONT_SIZES.tiny,
      font: regular,
      color: COLORS.black,
    })
    page.drawText('Phone: 346-214-1426', {
      x: rightX - regular.widthOfTextAtSize('Phone: 346-214-1426', FONT_SIZES.tiny),
      y: PAGE_HEIGHT - MARGIN - 11,
      size: FONT_SIZES.tiny,
      font: regular,
      color: COLORS.black,
    })
    page.drawText('Email: processing@bridgelinepf.com', {
      x: rightX - regular.widthOfTextAtSize('Email: processing@bridgelinepf.com', FONT_SIZES.tiny),
      y: PAGE_HEIGHT - MARGIN - 22,
      size: FONT_SIZES.tiny,
      font: regular,
      color: COLORS.black,
    })

    // Commercial badge (right side)
    const commercialText = 'Commercial'
    page.drawText(commercialText, {
      x: rightX - bold.widthOfTextAtSize(commercialText, FONT_SIZES.body),
      y: PAGE_HEIGHT - MARGIN - 38,
      size: FONT_SIZES.body,
      font: bold,
      color: COLORS.black,
    })

    y = PAGE1_SIGNATURE_GEOMETRY.formTop

    // === MAIN FORM SECTION (bordered box) ===
    const formTop = y
    // The outer border is drawn AFTER the content, sized to it — see "OUTER FORM BORDER" below.

    // === ROW 1: A/B/C AMOUNTS + INSURED + BROKER ===
    const row1Height = 70
    const abcWidth = 180
    const partyWidth = (CONTENT_WIDTH - abcWidth) / 2

    // A/B/C column
    this.drawABCSection(page, MARGIN, formTop, abcWidth, row1Height, data)

    // Vertical divider after A/B/C
    page.drawLine({
      start: { x: MARGIN + abcWidth, y: formTop },
      end: { x: MARGIN + abcWidth, y: formTop - row1Height },
      thickness: 1,
      color: COLORS.black,
    })

    // Insured column
    this.drawPartySection(page, MARGIN + abcWidth, formTop, partyWidth, row1Height, 'INSURED', {
      name: data.ins_name,
      street: data.ins_street,
      cityStateZip: formatCityStateZip(data.ins_city, data.ins_state, data.ins_zip) ?? '',
      email: data.ins_email,
    })

    // Vertical divider
    page.drawLine({
      start: { x: MARGIN + abcWidth + partyWidth, y: formTop },
      end: { x: MARGIN + abcWidth + partyWidth, y: formTop - row1Height },
      thickness: 1,
      color: COLORS.black,
    })

    // Broker column
    this.drawPartySection(page, MARGIN + abcWidth + partyWidth, formTop, partyWidth, row1Height, 'AGENT/BROKER', {
      name: data.bro_name,
      street: data.bro_street,
      cityStateZip: formatCityStateZip(data.bro_city, data.bro_state, data.bro_zip) ?? '',
      email: data.bro_email,
    })

    // Horizontal divider under row 1
    page.drawLine({
      start: { x: MARGIN, y: formTop - row1Height },
      end: { x: MARGIN + CONTENT_WIDTH, y: formTop - row1Height },
      thickness: 1,
      color: COLORS.black,
    })

    // === TILA HEADER ROW ===
    const tilaHeaderY = formTop - row1Height
    const tilaHeaderHeight = 18

    page.drawRectangle({
      x: MARGIN,
      y: tilaHeaderY - tilaHeaderHeight,
      width: CONTENT_WIDTH,
      height: tilaHeaderHeight,
      color: COLORS.white,
    })

    // Counsel's 2026.08.03 template titles this band "LOAN DISCLOSURES" (plural).
    const tilaHeaderText = `Account #: ${data.account_number}          LOAN DISCLOSURES          Quote #: ${data.quote_number}`
    page.drawText(tilaHeaderText, {
      x: MARGIN + 10,
      y: tilaHeaderY - 12,
      size: FONT_SIZES.tiny,
      font: bold,
      color: COLORS.black,
    })

    // Horizontal divider
    page.drawLine({
      start: { x: MARGIN, y: tilaHeaderY - tilaHeaderHeight },
      end: { x: MARGIN + CONTENT_WIDTH, y: tilaHeaderY - tilaHeaderHeight },
      thickness: 1,
      color: COLORS.black,
    })

    // === TILA DISCLOSURE BOXES ===
    const tilaBoxY = tilaHeaderY - tilaHeaderHeight
    const tilaBoxHeight = 65
    const tilaBoxWidth = CONTENT_WIDTH / 4

    this.drawTILABox(page, MARGIN, tilaBoxY, tilaBoxWidth, tilaBoxHeight, 'AMOUNT FINANCED', 'The amount of credit provided to you or on your behalf.', formatCurrency(data.amount_financed))
    this.drawTILABox(page, MARGIN + tilaBoxWidth, tilaBoxY, tilaBoxWidth, tilaBoxHeight, 'FINANCE CHARGE', 'The dollar amount the credit will cost you.', formatCurrency(data.finance_charge), true)
    this.drawTILABox(page, MARGIN + tilaBoxWidth * 2, tilaBoxY, tilaBoxWidth, tilaBoxHeight, 'TOTAL OF PAYMENTS', 'The amount you will have paid after you have made all payments as scheduled.', formatCurrency(data.total_of_payments))
    this.drawTILABox(page, MARGIN + tilaBoxWidth * 3, tilaBoxY, tilaBoxWidth, tilaBoxHeight, 'ANNUAL PERCENTAGE RATE', 'The cost of your credit as a yearly rate.', `${data.apr.toFixed(2)}%`, true)

    // Horizontal divider
    page.drawLine({
      start: { x: MARGIN, y: tilaBoxY - tilaBoxHeight },
      end: { x: MARGIN + CONTENT_WIDTH, y: tilaBoxY - tilaBoxHeight },
      thickness: 1,
      color: COLORS.black,
    })

    // === PAYMENT SCHEDULE SECTION ===
    const paymentY = tilaBoxY - tilaBoxHeight
    const paymentHeight = 55
    // Full width: the ITEMIZATION cell that used to occupy the right 35% is gone — counsel's
    // 2026.08.03 template has no itemization statement, so the payment schedule spans the band.
    const paymentLeftWidth = CONTENT_WIDTH

    // Payment schedule header
    page.drawText('YOUR PAYMENT SCHEDULE WILL BE', {
      x: MARGIN + 6,
      y: paymentY - 12,
      size: FONT_SIZES.tiny,
      font: bold,
      color: COLORS.black,
    })

    // Payment details grid (3 columns within left section)
    const payColWidth = paymentLeftWidth / 3
    const payDetailY = paymentY - 20

    // Horizontal line under header (top of column boxes)
    page.drawLine({
      start: { x: MARGIN, y: payDetailY },
      end: { x: MARGIN + paymentLeftWidth, y: payDetailY },
      thickness: 1,
      color: COLORS.black,
    })

    // Column 1: Number of Payments
    page.drawText('Number of Payments', {
      x: MARGIN + 6,
      y: payDetailY - 10,
      size: FONT_SIZES.tiny,
      font: bold,
      color: COLORS.black,
    })
    page.drawText(String(data.num_payments), {
      x: MARGIN + 6,
      y: payDetailY - 25,
      size: FONT_SIZES.body,
      font: bold,
      color: COLORS.black,
    })

    // Vertical divider
    page.drawLine({
      start: { x: MARGIN + payColWidth, y: payDetailY },
      end: { x: MARGIN + payColWidth, y: paymentY - paymentHeight },
      thickness: 1,
      color: COLORS.black,
    })

    // Column 2: Amount of Each Payment
    page.drawText('Amount of Each Payment', {
      x: MARGIN + payColWidth + 6,
      y: payDetailY - 10,
      size: FONT_SIZES.tiny,
      font: bold,
      color: COLORS.black,
    })
    page.drawText(formatCurrency(data.monthly_payment), {
      x: MARGIN + payColWidth + 6,
      y: payDetailY - 25,
      size: FONT_SIZES.body,
      font: bold,
      color: COLORS.black,
    })

    // Vertical divider
    page.drawLine({
      start: { x: MARGIN + payColWidth * 2, y: payDetailY },
      end: { x: MARGIN + payColWidth * 2, y: paymentY - paymentHeight },
      thickness: 1,
      color: COLORS.black,
    })

    // Column 3: When Payments Are Due
    page.drawText('When Payments Are Due', {
      x: MARGIN + payColWidth * 2 + 6,
      y: payDetailY - 10,
      size: FONT_SIZES.tiny,
      font: bold,
      color: COLORS.black,
    })
    const whenDueText = `On the ${data.payment_day} day of each month`
    page.drawText(whenDueText, {
      x: MARGIN + payColWidth * 2 + 6,
      y: payDetailY - 22,
      size: FONT_SIZES.tiny,
      font: regular,
      color: COLORS.black,
    })
    page.drawText(`beginning ${data.first_payment_date}.`, {
      x: MARGIN + payColWidth * 2 + 6,
      y: payDetailY - 32,
      size: FONT_SIZES.tiny,
      font: bold,
      color: COLORS.black,
    })

    // Horizontal divider
    page.drawLine({
      start: { x: MARGIN, y: paymentY - paymentHeight },
      end: { x: MARGIN + CONTENT_WIDTH, y: paymentY - paymentHeight },
      thickness: 1,
      color: COLORS.black,
    })

    // === DISCLOSURE PARAGRAPHS ===
    //
    // Flowed, not fixed. Each block advances `discY` by the height the text actually occupied
    // (drawWrappedText returns the baseline below its last line), so growing a sentence can no
    // longer overlap whatever follows. The 2026.08.03 directive paragraph is 5 wrapped lines where
    // the old one was 4, and the previous hardcoded `discY -= 50` put it straight through the top
    // border of the NOTICE box.
    const GAP_BETWEEN_DISCLOSURES = 2
    let discY = paymentY - paymentHeight - 10

    /** Bold inline label, then its sentence wrapped in the remaining width. Returns the next y. */
    const drawLabelledDisclosure = (label: string, body: string): number => {
      page.drawText(label, {
        x: MARGIN + 6,
        y: discY,
        size: FONT_SIZES.tiny,
        font: bold,
        color: COLORS.black,
      })
      const labelWidth = bold.widthOfTextAtSize(label, FONT_SIZES.tiny)
      return this.drawWrappedText(
        page,
        body,
        MARGIN + 6 + labelWidth,
        discY,
        CONTENT_WIDTH - 12 - labelWidth,
        FONT_SIZES.tiny,
        regular,
        10
      )
    }

    discY = drawLabelledDisclosure('Security: ', PFA_TEMPLATE.page1.securityDisclosure)
    discY -= GAP_BETWEEN_DISCLOSURES
    discY = drawLabelledDisclosure('Late Charges: ', PFA_TEMPLATE.page1.lateChargesDisclosure)
    discY -= GAP_BETWEEN_DISCLOSURES
    discY = drawLabelledDisclosure('Prepayment: ', PFA_TEMPLATE.page1.prepaymentDisclosure)
    discY -= 8

    // === AGREEMENT TEXT ===
    page.drawText(PFA_TEMPLATE.page1.appendixANotice, {
      x: MARGIN + 6,
      y: discY,
      size: FONT_SIZES.tiny,
      font: bold,
      color: COLORS.black,
    })

    discY -= 12
    discY = this.drawWrappedText(
      page,
      PFA_TEMPLATE.page1.directiveParagraph,
      MARGIN + 6,
      discY,
      CONTENT_WIDTH - 12,
      FONT_SIZES.tiny,
      regular,
      10
    )
    // Separator above the NOTICE band, placed below whatever height the directive paragraph took.
    discY -= 6
    page.drawLine({
      start: { x: MARGIN, y: discY + 4 },
      end: { x: MARGIN + CONTENT_WIDTH, y: discY + 4 },
      thickness: 0.5,
      color: COLORS.black,
    })

    // === NOTICE BOX ===
    const noticeY = discY
    const noticeLeftWidth = CONTENT_WIDTH * 0.65 // Wider left side for more text space

    // Left notice (bold) - micro font to fit the four-part statutory NOTICE
    const noticeEndY = this.drawWrappedText(
      page,
      PFA_TEMPLATE.page1.noticeBox,
      MARGIN + 6,
      noticeY - 5,
      noticeLeftWidth - 12,
      FONT_SIZES.micro, // 6pt font
      bold,
      7 // Tighter line height to fit all lines
    )

    // Right notice — the Agent/Broker representations pointer
    const agentNoticeEndY = this.drawWrappedText(
      page,
      PFA_TEMPLATE.page1.agentNotice,
      MARGIN + noticeLeftWidth + 6,
      noticeY - 10,
      CONTENT_WIDTH - noticeLeftWidth - 12,
      FONT_SIZES.legal,
      regular,
      10
    )

    // Height measured from whichever column ran longer, so neither can spill past the border.
    const noticeHeight = Math.max(noticeY - noticeEndY, noticeY - agentNoticeEndY) + 4

    // Vertical divider (full height of the notice box)
    page.drawLine({
      start: { x: MARGIN + noticeLeftWidth, y: noticeY },
      end: { x: MARGIN + noticeLeftWidth, y: noticeY - noticeHeight },
      thickness: 1,
      color: COLORS.black,
    })

    // === OUTER FORM BORDER ===
    // Drawn last so it can be sized to the content it encloses: previously a fixed 420pt box, and
    // any copy change that added a line — as the 2026.08.03 directive paragraph did — pushed text
    // straight through it.
    //
    // It keeps a FLOOR at the historical 420pt, though. Everything below the box (the signature
    // lines) is overlaid by SignWell using ABSOLUTE coordinates from IPFA_SIGNING_FIELDS, so letting
    // the box shrink to fit moves the lines up and leaves the signing fields hanging off them —
    // measured at 8pt when this box first became self-sizing. Growing past the floor is allowed
    // (better a taller box than text through the border) but it does move the lines, so
    // `pfa-rendered-pdf.test.ts` ties the drawn line back to the SignWell field and fails if it does.
    const MIN_FORM_HEIGHT = PAGE1_SIGNATURE_GEOMETRY.minFormHeight
    const formBottom = Math.min(noticeY - noticeHeight, formTop - MIN_FORM_HEIGHT)
    page.drawRectangle({
      x: MARGIN,
      y: formBottom,
      width: CONTENT_WIDTH,
      height: formTop - formBottom,
      borderColor: COLORS.black,
      borderWidth: 1,
    })

    // === SIGNATURE SECTION (below form box) ===
    const anchors = ANCHOR_FORMATS[anchorFormat]
    const sigSectionY = formBottom - PAGE1_SIGNATURE_GEOMETRY.sigSectionGap

    page.drawText('SIGNATURES', {
      x: MARGIN,
      y: sigSectionY,
      size: FONT_SIZES.sectionHeader,
      font: bold,
      color: COLORS.black,
    })

    const {
      sigLineWidth,
      dateLineWidth,
      gapBetweenSigAndDate,
      gapBetweenPairs,
      sigRowGap,
      lineOffset,
      captionOffset,
    } = PAGE1_SIGNATURE_GEOMETRY
    const sigY = sigSectionY - sigRowGap

    // Borrower signature
    const borrowerSigX = MARGIN
    page.drawLine({
      start: { x: borrowerSigX, y: sigY - lineOffset },
      end: { x: borrowerSigX + sigLineWidth, y: sigY - lineOffset },
      thickness: 1,
      color: COLORS.black,
    })
    page.drawText('Signature of Insured or Insured\'s Agent', {
      x: borrowerSigX,
      y: sigY - captionOffset,
      size: FONT_SIZES.tiny,
      font: regular,
      color: COLORS.black,
    })

    if (includeAnchors) {
      const anchorColor = visibleAnchors ? COLORS.black : COLORS.white
      page.drawText(anchors.borrowerSig, {
        x: borrowerSigX + 10,
        y: sigY - 20,
        size: 2,
        font: regular,
        color: anchorColor,
      })
    }

    // Borrower date
    const borrowerDateX = borrowerSigX + sigLineWidth + gapBetweenSigAndDate
    page.drawLine({
      start: { x: borrowerDateX, y: sigY - lineOffset },
      end: { x: borrowerDateX + dateLineWidth, y: sigY - lineOffset },
      thickness: 1,
      color: COLORS.black,
    })
    page.drawText('DATE', {
      x: borrowerDateX,
      y: sigY - captionOffset,
      size: FONT_SIZES.tiny,
      font: bold,
      color: COLORS.black,
    })

    if (includeAnchors) {
      const anchorColor = visibleAnchors ? COLORS.black : COLORS.white
      page.drawText(anchors.borrowerDate, {
        x: borrowerDateX + 5,
        y: sigY - 20,
        size: 2,
        font: regular,
        color: anchorColor,
      })
    }

    // Broker signature
    const brokerSigX = borrowerDateX + dateLineWidth + gapBetweenPairs
    page.drawLine({
      start: { x: brokerSigX, y: sigY - lineOffset },
      end: { x: brokerSigX + sigLineWidth, y: sigY - lineOffset },
      thickness: 1,
      color: COLORS.black,
    })
    page.drawText('Signature of Agent/Broker', {
      x: brokerSigX,
      y: sigY - captionOffset,
      size: FONT_SIZES.tiny,
      font: regular,
      color: COLORS.black,
    })

    if (includeAnchors) {
      const anchorColor = visibleAnchors ? COLORS.black : COLORS.white
      page.drawText(anchors.brokerSig, {
        x: brokerSigX + 10,
        y: sigY - 20,
        size: 2,
        font: regular,
        color: anchorColor,
      })
    }

    // Broker date
    const brokerDateX = brokerSigX + sigLineWidth + gapBetweenSigAndDate
    page.drawLine({
      start: { x: brokerDateX, y: sigY - lineOffset },
      end: { x: brokerDateX + dateLineWidth, y: sigY - lineOffset },
      thickness: 1,
      color: COLORS.black,
    })
    page.drawText('DATE', {
      x: brokerDateX,
      y: sigY - captionOffset,
      size: FONT_SIZES.tiny,
      font: bold,
      color: COLORS.black,
    })

    if (includeAnchors) {
      const anchorColor = visibleAnchors ? COLORS.black : COLORS.white
      page.drawText(anchors.brokerDate, {
        x: brokerDateX + 5,
        y: sigY - 20,
        size: 2,
        font: regular,
        color: anchorColor,
      })
    }
  }

  // ===========================================================================
  // Schedule of Policies (Appendix A) — rendered as Page 2 after reorder
  // ===========================================================================

  private drawPage3(pdfDoc: PDFDocument, data: IPFAData): void {
    const { regular, bold } = this.fonts!
    const page = pdfDoc.addPage([PAGE_WIDTH, PAGE_HEIGHT])
    let y = PAGE_HEIGHT - MARGIN

    // Title
    const titleText = 'Appendix A - Schedule of Policies'
    const titleWidth = bold.widthOfTextAtSize(titleText, FONT_SIZES.subtitle)
    page.drawText(titleText, {
      x: (PAGE_WIDTH - titleWidth) / 2,
      y,
      size: FONT_SIZES.subtitle,
      font: bold,
      color: COLORS.black,
    })
    y -= 25

    // Table configuration
    const colWidths = [80, 55, 140, 105, 50, 40, 65]  // Adjusted for better balance
    const colHeaders = ['POLICY NUMBER', 'EFFECTIVE DATE', 'INSURANCE COMPANY AND GENERAL AGENT', 'COVERAGE', 'MINIMUM EARNED PREMIUM', 'POL TERM', 'PREMIUM']
    const tableX = MARGIN
    const headerHeight = 35
    const cellPadding = 4
    const cellFontSize = FONT_SIZES.legal  // 7pt for better readability
    const cellLineHeight = 9

    // Draw header background
    page.drawRectangle({
      x: tableX,
      y: y - headerHeight,
      width: CONTENT_WIDTH,
      height: headerHeight,
      color: COLORS.lightGray,
      borderColor: COLORS.black,
      borderWidth: 1,
    })

    // Draw header text and vertical dividers
    let colX = tableX
    for (let i = 0; i < colHeaders.length; i++) {
      this.drawWrappedText(
        page,
        colHeaders[i],
        colX + cellPadding,
        y - 8,
        colWidths[i] - cellPadding * 2,
        FONT_SIZES.legal,
        bold,
        9
      )
      colX += colWidths[i]
      if (i < colHeaders.length - 1) {
        page.drawLine({
          start: { x: colX, y },
          end: { x: colX, y: y - headerHeight },
          thickness: 1,
          color: COLORS.black,
        })
      }
    }

    y -= headerHeight

    // Calculate row heights for all policies (text wrapping requires dynamic heights)
    const minRowHeight = 20
    const rowHeights: number[] = []

    for (let i = 0; i < Math.max(data.policies.length, 10); i++) {
      const policy = data.policies[i]
      if (!policy) {
        rowHeights.push(minRowHeight)
        continue
      }

      // Calculate lines needed for each wrappable column
      const cellData = [
        policy.policy_number,
        policy.effective_date,
        policy.carrier_name,
        policy.coverage_type,
        policy.mep_percentage,
        `${policy.term_months} mo`,
        formatCurrency(policy.premium),
      ]

      let maxLines = 1
      for (let j = 0; j < cellData.length; j++) {
        const text = cellData[j] || ''
        const maxWidth = colWidths[j] - cellPadding * 2
        const lines = this.countWrappedLines(text, maxWidth, cellFontSize, regular)
        maxLines = Math.max(maxLines, lines)
      }

      // Row height = lines * lineHeight + vertical padding
      const rowHeight = Math.max(minRowHeight, maxLines * cellLineHeight + cellPadding * 2)
      rowHeights.push(rowHeight)
    }

    // Draw data rows with dynamic heights
    for (let i = 0; i < rowHeights.length; i++) {
      const rowHeight = rowHeights[i]
      const policy = data.policies[i]

      // Row border
      page.drawRectangle({
        x: tableX,
        y: y - rowHeight,
        width: CONTENT_WIDTH,
        height: rowHeight,
        borderColor: COLORS.black,
        borderWidth: 0.5,
      })

      if (policy) {
        colX = tableX
        const cellData = [
          policy.policy_number,
          policy.effective_date,
          policy.carrier_name,
          policy.coverage_type,
          policy.mep_percentage,
          `${policy.term_months} mo`,
          formatCurrency(policy.premium),
        ]

        for (let j = 0; j < cellData.length; j++) {
          const text = cellData[j] || ''
          const maxWidth = colWidths[j] - cellPadding * 2

          // Draw wrapped text, vertically aligned to top of cell
          this.drawWrappedText(
            page,
            text,
            colX + cellPadding,
            y - cellPadding - 5,  // Start from top with padding
            maxWidth,
            cellFontSize,
            regular,
            cellLineHeight
          )

          colX += colWidths[j]
          if (j < cellData.length - 1) {
            page.drawLine({
              start: { x: colX, y },
              end: { x: colX, y: y - rowHeight },
              thickness: 0.5,
              color: COLORS.black,
            })
          }
        }
      }

      y -= rowHeight
    }

    // Total row
    const totalRowHeight = 22
    page.drawRectangle({
      x: tableX,
      y: y - totalRowHeight,
      width: CONTENT_WIDTH,
      height: totalRowHeight,
      color: COLORS.lightGray,
      borderColor: COLORS.black,
      borderWidth: 1,
    })

    page.drawText('TOTAL', {
      x: tableX + cellPadding,
      y: y - 14,
      size: FONT_SIZES.small,
      font: bold,
      color: COLORS.black,
    })

    const totalPremium = data.policies.reduce((sum, p) => sum + (p.premium || 0), 0)
    const totalX = tableX + colWidths.slice(0, -1).reduce((a, b) => a + b, 0)
    page.drawText(formatCurrency(totalPremium), {
      x: totalX + cellPadding,
      y: y - 14,
      size: FONT_SIZES.small,
      font: bold,
      color: COLORS.black,
    })
  }

  /**
   * Count how many lines text will wrap to without drawing
   */
  private countWrappedLines(text: string, maxWidth: number, fontSize: number, font: PDFFont): number {
    if (!text) return 1

    const words = text.split(' ')
    let line = ''
    let lineCount = 1

    for (const word of words) {
      const testLine = line + (line ? ' ' : '') + word
      const testWidth = font.widthOfTextAtSize(testLine, fontSize)

      if (testWidth > maxWidth && line) {
        lineCount++
        line = word
      } else {
        line = testLine
      }
    }

    return lineCount
  }

  // ===========================================================================
  // PAGE 6: Agent/Broker Representations
  // ===========================================================================

  /**
   * Draws the numbered clauses across as many pages as they need, filling each before breaking.
   * Returns how many pages it added, so the caller can reason about the document's shape.
   */
  private drawClausePages(pdfDoc: PDFDocument, data: IPFAData): number {
    const { regular } = this.fonts!
    // Resolve once, then paginate and draw the SAME list — measuring one list and drawing
    // another is how a dynamic clause silently lands on the wrong page.
    const clauses = resolveClauses(data)
    const ranges = computeClausePageRanges(regular, clauses)

    for (const [from, to] of ranges) {
      const page = pdfDoc.addPage([PAGE_WIDTH, PAGE_HEIGHT])
      this.drawLegalTermsPartial(page, PAGE_HEIGHT - MARGIN, from, to, clauses)
    }

    return ranges.length
  }

  private drawPage6(pdfDoc: PDFDocument, data: IPFAData): void {
    const { regular, bold } = this.fonts!
    const page = pdfDoc.addPage([PAGE_WIDTH, PAGE_HEIGHT])
    let y = PAGE_HEIGHT - MARGIN

    // Title
    const titleText = 'AGENT/BROKER REPRESENTATIONS'
    const titleWidth = bold.widthOfTextAtSize(titleText, FONT_SIZES.body)
    page.drawText(titleText, {
      x: (PAGE_WIDTH - titleWidth) / 2,
      y,
      size: FONT_SIZES.body,
      font: bold,
      color: COLORS.black,
    })
    y -= 20

    const brokerRepsText = PFA_TEMPLATE.representations

    this.drawWrappedText(
      page,
      brokerRepsText,
      MARGIN,
      y,
      CONTENT_WIDTH,
      FONT_SIZES.tiny,
      regular,
      12
    )
  }

  // ===========================================================================
  // HELPER METHODS
  // ===========================================================================

  private drawABCSection(page: PDFPage, x: number, y: number, width: number, height: number, data: IPFAData): void {
    const { regular, bold } = this.fonts!
    const rowHeight = height / 3
    const labelWidth = 18
    const valueWidth = 75
    const descWidth = width - labelWidth - valueWidth - 6  // Available width for description

    const rows = [
      // Counsel's wording, and the accurate one: this figure is the extraction's `total_premium`,
      // documented as "Total premium including taxes/fees", so "premiums" alone understated it.
      { label: 'A', desc: 'TOTAL PREMIUMS, TAXES, AND FEES', value: formatCurrency(data.total_premium) },
      { label: 'B', desc: 'DOWN PAYMENT', value: formatCurrency(data.down_payment) },
      { label: 'C', desc: 'PRINCIPAL BALANCE (A MINUS B)', value: formatCurrency(data.principal_balance) },
    ]

    for (let i = 0; i < rows.length; i++) {
      const rowY = y - (i * rowHeight)
      const row = rows[i]

      // Label cell
      page.drawText(row.label, {
        x: x + 5,
        y: rowY - 15,
        size: FONT_SIZES.small,
        font: bold,
        color: COLORS.black,
      })

      // Vertical divider after label
      page.drawLine({
        start: { x: x + labelWidth, y: rowY },
        end: { x: x + labelWidth, y: rowY - rowHeight },
        thickness: 0.5,
        color: COLORS.black,
      })

      // Description - use smaller font and wrap if needed
      const descFontSize = FONT_SIZES.micro  // 6pt to ensure it fits
      const descTextWidth = bold.widthOfTextAtSize(row.desc, descFontSize)
      if (descTextWidth <= descWidth - 4) {
        // Fits on one line
        page.drawText(row.desc, {
          x: x + labelWidth + 3,
          y: rowY - 15,
          size: descFontSize,
          font: bold,
          color: COLORS.black,
        })
      } else {
        // Wrap to two lines
        const words = row.desc.split(' ')
        let line1 = ''
        let line2 = ''
        for (const word of words) {
          const test = line1 + (line1 ? ' ' : '') + word
          if (bold.widthOfTextAtSize(test, descFontSize) <= descWidth - 4) {
            line1 = test
          } else {
            line2 += (line2 ? ' ' : '') + word
          }
        }
        page.drawText(line1, {
          x: x + labelWidth + 3,
          y: rowY - 10,
          size: descFontSize,
          font: bold,
          color: COLORS.black,
        })
        page.drawText(line2, {
          x: x + labelWidth + 3,
          y: rowY - 18,
          size: descFontSize,
          font: bold,
          color: COLORS.black,
        })
      }

      // Vertical divider before value
      page.drawLine({
        start: { x: x + width - valueWidth, y: rowY },
        end: { x: x + width - valueWidth, y: rowY - rowHeight },
        thickness: 0.5,
        color: COLORS.black,
      })

      // Value (right-aligned)
      const valTextWidth = regular.widthOfTextAtSize(row.value, FONT_SIZES.small)
      page.drawText(row.value, {
        x: x + width - 5 - valTextWidth,
        y: rowY - 15,
        size: FONT_SIZES.small,
        font: regular,
        color: COLORS.black,
      })

      // Horizontal divider
      if (i < rows.length - 1) {
        page.drawLine({
          start: { x, y: rowY - rowHeight },
          end: { x: x + width, y: rowY - rowHeight },
          thickness: 0.5,
          color: COLORS.black,
        })
      }
    }
  }

  private drawPartySection(
    page: PDFPage,
    x: number,
    y: number,
    width: number,
    height: number,
    title: string,
    info: { name: string; street: string; cityStateZip: string; email: string }
  ): void {
    const { regular, bold } = this.fonts!

    // Header background
    const headerHeight = 16
    page.drawRectangle({
      x,
      y: y - headerHeight,
      width,
      height: headerHeight,
      color: COLORS.lightGray,
    })

    // Header text
    const titleWidth = bold.widthOfTextAtSize(title, FONT_SIZES.tiny)
    page.drawText(title, {
      x: x + (width - titleWidth) / 2,
      y: y - 11,
      size: FONT_SIZES.tiny,
      font: bold,
      color: COLORS.black,
    })

    // Horizontal divider under header
    page.drawLine({
      start: { x, y: y - headerHeight },
      end: { x: x + width, y: y - headerHeight },
      thickness: 0.5,
      color: COLORS.black,
    })

    // Content
    let contentY = y - headerHeight - 12
    const lineHeight = 11

    page.drawText(info.name, {
      x: x + 6,
      y: contentY,
      size: FONT_SIZES.small,
      font: regular,
      color: COLORS.black,
    })
    contentY -= lineHeight

    page.drawText(info.street, {
      x: x + 6,
      y: contentY,
      size: FONT_SIZES.small,
      font: regular,
      color: COLORS.black,
    })
    contentY -= lineHeight

    page.drawText(info.cityStateZip, {
      x: x + 6,
      y: contentY,
      size: FONT_SIZES.small,
      font: regular,
      color: COLORS.black,
    })
    // Email is deliberately NOT drawn. The INSURED and AGENT/BROKER boxes are name and address
    // only, matching counsel's template; `IPFAData.ins_email` / `bro_email` stay on the type because
    // other consumers read them, they simply do not belong on the printed agreement.
  }

  private drawTILABox(
    page: PDFPage,
    x: number,
    y: number,
    width: number,
    height: number,
    title: string,
    description: string,
    value: string,
    underlineTitle: boolean = false
  ): void {
    const { regular, bold } = this.fonts!

    // Vertical divider on left (except first box)
    if (x > MARGIN + 1) {
      page.drawLine({
        start: { x, y },
        end: { x, y: y - height },
        thickness: 1,
        color: COLORS.black,
      })
    }

    // Title (centered, bold)
    const titleY = y - 12
    const titleWidth = bold.widthOfTextAtSize(title, FONT_SIZES.tiny)
    page.drawText(title, {
      x: x + (width - titleWidth) / 2,
      y: titleY,
      size: FONT_SIZES.tiny,
      font: bold,
      color: COLORS.black,
    })

    // Underline if specified
    if (underlineTitle) {
      page.drawLine({
        start: { x: x + (width - titleWidth) / 2, y: titleY - 2 },
        end: { x: x + (width + titleWidth) / 2, y: titleY - 2 },
        thickness: 0.5,
        color: COLORS.black,
      })
    }

    // Description (centered, small)
    this.drawWrappedText(
      page,
      description,
      x + 4,
      y - 24,
      width - 8,
      FONT_SIZES.legal,
      regular,
      8,
      true  // center
    )

    // Value (centered, large bold)
    const valueWidth = bold.widthOfTextAtSize(value, FONT_SIZES.subtitle)
    page.drawText(value, {
      x: x + (width - valueWidth) / 2,
      y: y - height + 12,
      size: FONT_SIZES.subtitle,
      font: bold,
      color: COLORS.black,
    })
  }

  private drawWrappedText(
    page: PDFPage,
    text: string,
    x: number,
    y: number,
    maxWidth: number,
    fontSize: number,
    font: PDFFont,
    lineHeight: number,
    center: boolean = false
  ): number {
    let currentY = y

    for (const line of wrapLines(text, font, fontSize, maxWidth)) {
      const lineWidth = font.widthOfTextAtSize(line, fontSize)
      page.drawText(line, {
        x: center ? x + (maxWidth - lineWidth) / 2 : x,
        y: currentY,
        size: fontSize,
        font,
        color: COLORS.black,
      })
      currentY -= lineHeight
    }

    return currentY
  }

  /**
   * Draw a range of the numbered legal clauses from PFA_TEMPLATE.clauses.
   * Numbering is POSITIONAL — the printed number is the array index, so the page ranges at the
   * call sites must be re-cut whenever a clause is added or removed.
   */
  private drawLegalTermsPartial(
    page: PDFPage,
    startY: number,
    fromTerm: number,
    toTerm: number,
    clauses: readonly LegalClause[]
  ): number {
    const { regular, bold } = this.fonts!
    const { fontSize, lineHeight, indent, gapAfterClause } = CLAUSE_TYPOGRAPHY
    let y = startY

    const legalTerms = clauses

    for (let i = fromTerm; i <= toTerm && i <= legalTerms.length; i++) {
      const term = legalTerms[i - 1]
      if (!term) continue

      // Clause number and title (bold), on their own line
      const numberText = `${i}. `
      page.drawText(numberText, {
        x: MARGIN,
        y,
        size: fontSize,
        font: bold,
        color: COLORS.black,
      })
      page.drawText(`${term.title}: `, {
        x: MARGIN + bold.widthOfTextAtSize(numberText, fontSize),
        y,
        size: fontSize,
        font: bold,
        color: COLORS.black,
      })

      // Body, indented and wrapped
      y -= lineHeight
      y = this.drawWrappedText(
        page,
        term.content,
        MARGIN + indent,
        y,
        CONTENT_WIDTH - indent,
        fontSize,
        regular,
        lineHeight
      )
      y -= gapAfterClause
    }

    return y
  }
}

// Export singleton
export const ipfaPdfService = new IPFAPdfService()
