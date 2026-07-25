import { cookies } from 'next/headers'
import { isValidSession, COOKIE_NAME } from '@/lib/session'

// Used exclusively by Edge middleware to bridge Node.js in-memory session store
export async function GET() {
  const cookieStore = cookies()
  const token = cookieStore.get(COOKIE_NAME)?.value

  if (!token || !isValidSession(token)) {
    return new Response('Unauthorized', { status: 401 })
  }

  return new Response('OK', { status: 200 })
}
