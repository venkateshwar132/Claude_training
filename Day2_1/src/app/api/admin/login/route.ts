import { NextResponse } from 'next/server'
import { v4 as uuidv4 } from 'uuid'
import { createSession, COOKIE_NAME } from '@/lib/session'
import { addActivity } from '@/lib/stats'

const ADMIN_USERNAME = 'admin'
const ADMIN_PASSWORD = 'admin123'

export async function POST(request: Request) {
  const body = await request.json()
  const { username, password } = body

  if (username !== ADMIN_USERNAME || password !== ADMIN_PASSWORD) {
    return NextResponse.json({ error: 'Invalid credentials' }, { status: 401 })
  }

  const token = uuidv4()
  createSession(token)
  addActivity('Admin Login', `Admin logged in at ${new Date().toLocaleString()}`)

  const response = NextResponse.json({ success: true })
  response.cookies.set(COOKIE_NAME, token, {
    httpOnly: true,
    secure: process.env.NODE_ENV === 'production',
    sameSite: 'lax',
    path: '/',
    maxAge: 60 * 60 * 8, // 8 hours
  })

  return response
}
