# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
npm run dev      # Start dev server at http://localhost:3000
npm run build    # Production build (also type-checks)
npm run start    # Run production build
npm run lint     # ESLint (next lint)
```

No test runner is configured. Type correctness is verified via `npm run build`.

## Architecture

Next.js 14 App Router project in `src/`. Two main features: a public SIP calculator and a protected admin dashboard.

### Runtime boundary — the key constraint

The middleware runs in the **Edge runtime** and cannot access Node.js module-level memory. The in-memory session store (`src/lib/session.ts`) lives only in the Node.js process. To bridge this gap, the middleware calls `GET /api/admin/verify` (a Node.js route handler) via an internal fetch on every protected request. Any change to session storage must keep this architecture in mind.

### State — no database

All state is module-level singletons in `src/lib/`:
- `session.ts` — `Map<token, { createdAt }>` for admin sessions; resets on server restart
- `stats.ts` — counters (`pageVisits`, `calculationsPerformed`) and a capped activity log (last 20 entries); resets on server restart

### Route protection

`src/middleware.ts` matches `/admin/dashboard/:path*` only. On every request it reads the `admin_session` cookie and delegates verification to `/api/admin/verify`. The login page at `/admin/login` is intentionally outside the matcher.

Hardcoded admin credentials: `admin` / `admin123` (in `src/app/api/admin/login/route.ts`).

### SIP math

`src/lib/sip.ts` has three pure functions:
- `calculateSIP` — recurring monthly contributions: `M = P × [(1+r)^n − 1] / r × (1+r)` (r=0 edge case: `M = P × n`)
- `calculateLumpSum` — one-time principal: `A = P × (1+r)^n`
- `calculateCombined` — sums both; this is what the API and UI use

All formulas use **monthly compounding**: `r = annualRate / 12 / 100`, `n = months`.

### Calculator UI (`src/app/page.tsx`)

Client Component. Calculations run **client-side** on every input change (no round-trip) using the same formulas as `lib/sip.ts`. A fire-and-forget `POST /api/calculate` is also sent to record the stat. Duration unit toggle (years ↔ months) converts the stored value in-place.

### Admin dashboard (`src/app/admin/dashboard/page.tsx`)

Server Component. Imports `getStats()` and `getActiveSessionCount()` directly (same Node.js process as the API routes — they share the same module instance). No fetch needed.
