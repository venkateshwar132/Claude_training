import { NextResponse } from 'next/server'
import { incrementPageVisits } from '@/lib/stats'

export async function GET() {
  incrementPageVisits()
  return NextResponse.json({ ok: true })
}
