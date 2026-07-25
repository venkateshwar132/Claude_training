export interface SIPResult {
  totalInvested: number
  estimatedReturns: number
  maturityValue: number
}

/**
 * SIP formula: M = P × [(1+r)^n − 1] / r × (1+r)
 * r = annualRate / 12 / 100 (monthly rate), n = months
 * Edge case r=0: M = P × n
 */
export function calculateSIP(
  monthlyAmount: number,
  annualRate: number,
  months: number
): SIPResult {
  const r = annualRate / 12 / 100
  const n = months

  let maturityValue: number
  if (r === 0) {
    maturityValue = monthlyAmount * n
  } else {
    maturityValue = monthlyAmount * (((Math.pow(1 + r, n) - 1) / r) * (1 + r))
  }

  const totalInvested = monthlyAmount * n
  return {
    totalInvested,
    estimatedReturns: maturityValue - totalInvested,
    maturityValue,
  }
}

/**
 * Lump sum: A = P × (1+r)^n
 * r = annualRate / 12 / 100, n = months
 */
export function calculateLumpSum(
  principal: number,
  annualRate: number,
  months: number
): SIPResult {
  const r = annualRate / 12 / 100
  const maturityValue = principal * Math.pow(1 + r, months)
  return {
    totalInvested: principal,
    estimatedReturns: maturityValue - principal,
    maturityValue,
  }
}

/** Combined lump sum + SIP investment */
export function calculateCombined(
  lumpSum: number,
  monthlyAmount: number,
  annualRate: number,
  months: number
): SIPResult {
  const ls = calculateLumpSum(lumpSum, annualRate, months)
  const sip = calculateSIP(monthlyAmount, annualRate, months)
  return {
    totalInvested: ls.totalInvested + sip.totalInvested,
    estimatedReturns: ls.estimatedReturns + sip.estimatedReturns,
    maturityValue: ls.maturityValue + sip.maturityValue,
  }
}
