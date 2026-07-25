import { NextResponse } from 'next/server'
import { calculateCombined } from '@/lib/sip'
import { incrementCalculations, addActivity } from '@/lib/stats'

export async function POST(request: Request) {
  const body = await request.json()
  const { lumpSum = 0, monthlyAmount = 0, annualRate, months } = body

  // Validate required inputs
  if (typeof annualRate !== 'number' || typeof months !== 'number') {
    return NextResponse.json({ error: 'Invalid inputs' }, { status: 400 })
  }
  if (annualRate < 0 || annualRate > 100) {
    return NextResponse.json({ error: 'Rate must be between 0 and 100' }, { status: 400 })
  }
  if (months < 1 || months > 600) {
    return NextResponse.json({ error: 'Duration must be between 1 and 600 months' }, { status: 400 })
  }
  if (lumpSum < 0 || monthlyAmount < 0) {
    return NextResponse.json({ error: 'Amounts cannot be negative' }, { status: 400 })
  }

  const result = calculateCombined(lumpSum, monthlyAmount, annualRate, months)

  incrementCalculations()
  addActivity(
    'SIP Calculation',
    `Lump: ₹${lumpSum.toLocaleString('en-IN')}, Monthly: ₹${monthlyAmount.toLocaleString('en-IN')}, Rate: ${annualRate}%, Months: ${months} → Maturity: ₹${Math.round(result.maturityValue).toLocaleString('en-IN')}`
  )

  return NextResponse.json(result)
}
