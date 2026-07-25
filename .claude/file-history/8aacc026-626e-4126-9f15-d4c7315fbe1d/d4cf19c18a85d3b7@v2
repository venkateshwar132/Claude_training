'use client'

import { useState, useEffect, useCallback } from 'react'

interface CalcResult {
  totalInvested: number
  estimatedReturns: number
  maturityValue: number
}

// Client-side SIP calculation (mirrors server lib/sip.ts formulas)
function computeResult(
  lumpSum: number,
  monthlyAmount: number,
  annualRate: number,
  months: number
): CalcResult {
  const r = annualRate / 12 / 100

  // Lump sum: A = P × (1+r)^n
  const lsMaturity = lumpSum * Math.pow(1 + r, months)

  // SIP: M = P × [(1+r)^n − 1] / r × (1+r)
  let sipMaturity: number
  if (r === 0) {
    sipMaturity = monthlyAmount * months
  } else {
    sipMaturity = monthlyAmount * (((Math.pow(1 + r, months) - 1) / r) * (1 + r))
  }

  const totalInvested = lumpSum + monthlyAmount * months
  const maturityValue = lsMaturity + sipMaturity
  return { totalInvested, estimatedReturns: maturityValue - totalInvested, maturityValue }
}

const INR = new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR', maximumFractionDigits: 0 })

function formatINR(value: number) {
  return INR.format(Math.round(value))
}

export default function SIPCalculator() {
  const [lumpSum, setLumpSum] = useState('0')
  const [monthlyAmount, setMonthlyAmount] = useState('5000')
  const [annualRate, setAnnualRate] = useState('12')
  const [duration, setDuration] = useState('5')
  const [durationUnit, setDurationUnit] = useState<'years' | 'months'>('years')
  const [result, setResult] = useState<CalcResult | null>(null)

  // Track page visit on mount
  useEffect(() => {
    fetch('/api/track-visit').catch(() => {})
  }, [])

  const calculate = useCallback(() => {
    const ls = parseFloat(lumpSum) || 0
    const ma = parseFloat(monthlyAmount) || 0
    const rate = parseFloat(annualRate) || 0
    const dur = parseFloat(duration) || 0

    if (rate < 0 || rate > 100 || dur <= 0) return

    const months = durationUnit === 'years' ? Math.round(dur * 12) : Math.round(dur)
    if (months < 1) return

    const computed = computeResult(ls, ma, rate, months)
    setResult(computed)

    // Record stat (fire-and-forget)
    fetch('/api/calculate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ lumpSum: ls, monthlyAmount: ma, annualRate: rate, months }),
    }).catch(() => {})
  }, [lumpSum, monthlyAmount, annualRate, duration, durationUnit])

  // Recalculate on any input change
  useEffect(() => { calculate() }, [calculate])

  const toggleDurationUnit = () => {
    const val = parseFloat(duration) || 0
    if (durationUnit === 'years') {
      setDuration(String(Math.round(val * 12)))
      setDurationUnit('months')
    } else {
      setDuration(String(Math.round((val / 12) * 10) / 10))
      setDurationUnit('years')
    }
  }

  // Pie chart: invested vs returns proportion
  const investedPct = result && result.maturityValue > 0
    ? (result.totalInvested / result.maturityValue) * 100
    : 0

  return (
    <div className="min-h-screen bg-gradient-to-br from-emerald-50 via-teal-50 to-cyan-50">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-4xl mx-auto px-4 py-4 flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-bold text-emerald-700">SIP Calculator</h1>
            <p className="text-sm text-gray-500">Systematic Investment Plan</p>
          </div>
          <a
            href="/admin/login"
            className="text-xs text-gray-400 hover:text-emerald-600 transition-colors"
          >
            Admin →
          </a>
        </div>
      </header>

      <main className="max-w-4xl mx-auto px-4 py-8 space-y-6">
        {/* Input Card */}
        <div className="bg-white rounded-2xl shadow-md p-6">
          <h2 className="text-lg font-semibold text-gray-700 mb-5">Investment Details</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
            {/* Lump Sum */}
            <div>
              <label className="block text-sm font-medium text-gray-600 mb-1">
                Initial Lump Sum (₹)
              </label>
              <input
                type="number"
                min="0"
                value={lumpSum}
                onChange={e => setLumpSum(e.target.value)}
                className="w-full border border-gray-200 rounded-lg px-3 py-2 text-gray-800 focus:outline-none focus:ring-2 focus:ring-emerald-400"
                placeholder="0"
              />
            </div>

            {/* Monthly SIP */}
            <div>
              <label className="block text-sm font-medium text-gray-600 mb-1">
                Monthly SIP Amount (₹)
              </label>
              <input
                type="number"
                min="0"
                value={monthlyAmount}
                onChange={e => setMonthlyAmount(e.target.value)}
                className="w-full border border-gray-200 rounded-lg px-3 py-2 text-gray-800 focus:outline-none focus:ring-2 focus:ring-emerald-400"
                placeholder="5000"
              />
            </div>

            {/* Annual Return Rate */}
            <div>
              <label className="block text-sm font-medium text-gray-600 mb-1">
                Expected Annual Return (%)
              </label>
              <input
                type="number"
                min="0"
                max="100"
                step="0.1"
                value={annualRate}
                onChange={e => setAnnualRate(e.target.value)}
                className="w-full border border-gray-200 rounded-lg px-3 py-2 text-gray-800 focus:outline-none focus:ring-2 focus:ring-emerald-400"
                placeholder="12"
              />
            </div>

            {/* Duration with toggle */}
            <div>
              <label className="block text-sm font-medium text-gray-600 mb-1">
                Investment Duration
              </label>
              <div className="flex gap-2">
                <input
                  type="number"
                  min="1"
                  value={duration}
                  onChange={e => setDuration(e.target.value)}
                  className="flex-1 border border-gray-200 rounded-lg px-3 py-2 text-gray-800 focus:outline-none focus:ring-2 focus:ring-emerald-400"
                  placeholder="5"
                />
                <button
                  type="button"
                  onClick={toggleDurationUnit}
                  className="px-3 py-2 rounded-lg bg-emerald-100 text-emerald-700 font-medium text-sm hover:bg-emerald-200 transition-colors min-w-[70px]"
                >
                  {durationUnit === 'years' ? 'Years' : 'Months'}
                </button>
              </div>
            </div>
          </div>
        </div>

        {/* Results */}
        {result && (
          <div className="space-y-4">
            {/* Summary Cards */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div className="bg-white rounded-2xl shadow-md p-5 border-l-4 border-gray-300">
                <p className="text-sm text-gray-500 mb-1">Total Invested</p>
                <p className="text-2xl font-bold text-gray-800">{formatINR(result.totalInvested)}</p>
              </div>
              <div className="bg-white rounded-2xl shadow-md p-5 border-l-4 border-emerald-400">
                <p className="text-sm text-gray-500 mb-1">Estimated Returns</p>
                <p className="text-2xl font-bold text-emerald-600">{formatINR(result.estimatedReturns)}</p>
              </div>
              <div className="bg-emerald-600 rounded-2xl shadow-md p-5">
                <p className="text-sm text-emerald-100 mb-1">Maturity Value</p>
                <p className="text-2xl font-bold text-white">{formatINR(result.maturityValue)}</p>
              </div>
            </div>

            {/* Visual Breakdown */}
            <div className="bg-white rounded-2xl shadow-md p-6">
              <h3 className="text-sm font-semibold text-gray-600 mb-4">Investment Breakdown</h3>
              <div className="flex flex-col md:flex-row items-center gap-6">
                {/* Pie chart using conic-gradient */}
                <div
                  className="w-32 h-32 rounded-full flex-shrink-0"
                  style={{
                    background: `conic-gradient(
                      #6b7280 0% ${investedPct}%,
                      #10b981 ${investedPct}% 100%
                    )`,
                  }}
                />
                <div className="space-y-3 flex-1">
                  <div className="flex items-center gap-3">
                    <span className="w-3 h-3 rounded-full bg-gray-500 flex-shrink-0" />
                    <div className="flex justify-between w-full">
                      <span className="text-sm text-gray-600">Amount Invested</span>
                      <span className="text-sm font-semibold text-gray-800">
                        {formatINR(result.totalInvested)} ({investedPct.toFixed(1)}%)
                      </span>
                    </div>
                  </div>
                  <div className="flex items-center gap-3">
                    <span className="w-3 h-3 rounded-full bg-emerald-500 flex-shrink-0" />
                    <div className="flex justify-between w-full">
                      <span className="text-sm text-gray-600">Est. Returns</span>
                      <span className="text-sm font-semibold text-emerald-600">
                        {formatINR(result.estimatedReturns)} ({(100 - investedPct).toFixed(1)}%)
                      </span>
                    </div>
                  </div>
                  <div className="border-t pt-3 flex justify-between">
                    <span className="text-sm font-medium text-gray-700">Total Value</span>
                    <span className="text-sm font-bold text-emerald-700">{formatINR(result.maturityValue)}</span>
                  </div>
                </div>
              </div>
            </div>

            {/* Return multiplier */}
            {result.totalInvested > 0 && (
              <p className="text-center text-sm text-gray-500">
                Your investment grows{' '}
                <span className="font-semibold text-emerald-600">
                  {(result.maturityValue / result.totalInvested).toFixed(2)}×
                </span>{' '}
                over this period
              </p>
            )}
          </div>
        )}
      </main>
    </div>
  )
}
