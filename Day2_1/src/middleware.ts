import { NextRequest, NextResponse } from 'next/server'

export const config = {
  matcher: ['/admin/dashboard/:path*'],
}

export async function middleware(request: NextRequest) {
  const token = request.cookies.get('admin_session')?.value

  if (!token) {
    return NextResponse.redirect(new URL('/admin/login', request.url))
  }

  // Delegate session verification to Node.js runtime where the in-memory store lives.
  // Edge runtime cannot access Node.js module-level variables directly.
  try {
    const verifyUrl = new URL('/api/admin/verify', request.url)
    const res = await fetch(verifyUrl.toString(), {
      headers: { cookie: `admin_session=${token}` },
      cache: 'no-store',
    })

    if (!res.ok) {
      const response = NextResponse.redirect(new URL('/admin/login', request.url))
      response.cookies.delete('admin_session')
      return response
    }

    return NextResponse.next()
  } catch {
    // Fail closed on verification error
    return NextResponse.redirect(new URL('/admin/login', request.url))
  }
}
