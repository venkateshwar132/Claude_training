interface SessionData {
  createdAt: number
}

// Module-level session store — persists in same Node.js process
const sessions = new Map<string, SessionData>()

export const COOKIE_NAME = 'admin_session'

export function createSession(token: string): void {
  sessions.set(token, { createdAt: Date.now() })
}

export function isValidSession(token: string): boolean {
  return sessions.has(token)
}

export function deleteSession(token: string): void {
  sessions.delete(token)
}

export function getActiveSessionCount(): number {
  return sessions.size
}
