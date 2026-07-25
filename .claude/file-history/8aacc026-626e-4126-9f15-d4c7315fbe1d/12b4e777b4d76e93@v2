import { NextResponse } from 'next/server'
import { cookies } from 'next/headers'
import { deleteSession, COOKIE_NAME } from '@/lib/session'
import { addActivity } from '@/lib/stats'

export async function POST(request: Request) {
  const cookieStore = cookies()
  const token = cookieStore.get(COOKIE_NAME)?.value

  if (token) {
    deleteSession(token)
    addActivity('Admin Logout', `Admin logged out at ${new Date().toLocaleString()}`)
  }

  const response = NextResponse.redirect(new URL('/admin/login', request.url))
  response.cookies.delete(COOKIE_NAME)
  return response
}
