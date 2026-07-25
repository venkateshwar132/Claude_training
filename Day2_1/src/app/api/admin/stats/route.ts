import { NextResponse } from 'next/server'
import { cookies } from 'next/headers'
import { isValidSession, COOKIE_NAME, getActiveSessionCount } from '@/lib/session'
import { getStats } from '@/lib/stats'

export async function GET() {
  const cookieStore = cookies()
  const token = cookieStore.get(COOKIE_NAME)?.value

  if (!token || !isValidSession(token)) {
    return NextResponse.json({ error: 'Unauthorized' }, { status: 401 })
  }

  const stats = getStats()
  return NextResponse.json({ ...stats, activeSessions: getActiveSessionCount() })
}
