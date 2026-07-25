# SIP Calculator + Admin Dashboard — Implementation Plan

## Context

Building an MVP SIP (Systematic Investment Plan) calculator with a protected admin dashboard from scratch in `/home/labuser/Day2_1`. The directory is empty; Node.js v22.22.2 and npm 10.9.7 are available.

---

## Tech Stack

- **Next.js 14** (App Router, TypeScript)
- **Tailwind CSS**
- **uuid** for session tokens
- No database — in-memory module-level singletons for sessions and stats

---

## File Structure

```
Day2_1/
├── middleware.ts                       ← route protection (Edge runtime)
├── src/
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── globals.css
│   │   ├── page.tsx                    ← SIP Calculator UI (Client Component)
│   │   ├── admin/
│   │   │   ├── login/page.tsx          ← login form
│   │   │   └── dashboard/page.tsx      ← protected stats page
│   │   └── api/
│   │       ├── calculate/route.ts      ← POST: run SIP math + log stat
│   │       ├── track-visit/route.ts    ← GET: increment page visit counter
│   │       └── admin/
│   │           ├── login/route.ts
│   │           ├── logout/route.ts
│   │           ├── verify/route.ts     ← used by middleware
│   │           └── stats/route.ts
│   └── lib/
│       ├── sip.ts                      ← pure math functions
│       ├── stats.ts                    ← in-memory counters + activity log
│       └── session.ts                  ← in-memory session Map
```

---

## Implementation Steps

### 1. Scaffold project

```bash
cd /home/labuser/Day2_1
npx create-next-app@14 . --typescript --tailwind --app --src-dir --no-eslint --yes
npm install uuid @types/uuid
```

### 2. `src/lib/sip.ts` — SIP math (pure functions)

```ts
// SIP:    M = P × [(1+r)^n − 1] / r × (1+r)   (r=0 edge case: M = P×n)
// Lump:   A = P × (1+r)^n
// Combined: sum both
// r = annualRate / 12 / 100,  n = months
```

Returns `{ totalInvested, estimatedReturns, maturityValue }`.

### 3. `src/lib/stats.ts` — in-memory stats

Module-level: `pageVisits`, `calculationsPerformed`, `recentActivity[]` (last 20 entries with ISO timestamp, action, detail).

### 4. `src/lib/session.ts` — in-memory sessions

Module-level `Map<token, { createdAt }>`.  
Exports: `createSession(token)`, `isValidSession(token)`, `deleteSession(token)`.  
Cookie name: `admin_session`; httpOnly, sameSite: lax, maxAge 8h.

### 5. `src/app/api/admin/verify/route.ts`

GET — reads `admin_session` cookie, checks `isValidSession`, returns 200 or 401.  
Used exclusively by Edge middleware (Node.js runtime bridging).

### 6. `middleware.ts`

Protects `/admin/dashboard/:path*` only (login page excluded from matcher).  

```ts
// If no cookie → redirect /admin/login
// Else fetch /api/admin/verify (forwards cookie) → 200 allow, 401 redirect
```

Edge runtime cannot access module-level Node.js memory directly — the internal fetch is the necessary bridge.

### 7. Admin API routes

- `POST /api/admin/login` — check `admin` / `admin123`, create session UUID, set cookie, log activity
- `POST /api/admin/logout` — delete session, clear cookie, redirect to login  
- `GET /api/admin/stats` — validate cookie, return `getStats()`

### 8. `POST /api/calculate/route.ts`

Validates inputs, calls `calculateCombined()` from `lib/sip.ts`, calls `incrementCalculations()` + `addActivity()`, returns result.

### 9. `GET /api/track-visit/route.ts`

Calls `incrementPageVisits()`, returns 200.

### 10. `src/app/page.tsx` — SIP Calculator UI

Client Component. State: lumpSum, monthlyAmount, annualRate, duration, durationUnit (`months|years`), result.

- Calculations run client-side on every input change (instant feedback) using formulas from `lib/sip.ts` logic duplicated or imported
- Duration toggle converts value: switching years→months multiplies by 12; months→years divides by 12
- On calculation, also POST to `/api/calculate` to record the stat (fire-and-forget)
- On mount, GET `/api/track-visit`
- Results: three cards (Total Invested, Estimated Returns, Maturity Value) with Indian currency formatting: `Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR' })`
- Visual breakdown: CSS `conic-gradient` pie showing invested vs returns proportion

Layout: centered card, 2-col input grid on desktop, 1-col on mobile (Tailwind responsive).

### 11. `src/app/admin/login/page.tsx`

Client Component. Form → `POST /api/admin/login` → `router.push('/admin/dashboard')` on success, show error on 401.

### 12. `src/app/admin/dashboard/page.tsx`

Server Component. Import `getStats()` directly from `lib/stats` (same Node.js process, same module instance).

Displays:
- Three stat cards: Page Visits, Calculations Performed, Active Sessions count
- Recent Activity table: timestamp | action | detail
- Logout button (form POST to `/api/admin/logout`)

### 13. `src/app/layout.tsx` + `globals.css`

Root layout with Tailwind base styles, gradient background, viewport meta.

---

## Hardcoded Credentials

```
Username: admin
Password: admin123
```

---

## Key Pitfalls Addressed

1. **Edge/Node module boundary**: Middleware (Edge) can't read Node.js in-memory sessions — solved via internal `fetch /api/admin/verify`.
2. **`cookies()` in Next.js 14**: Synchronous call (not async) — `const store = cookies()`.
3. **SIP r=0 edge case**: When rate is 0, formula degenerates to `M = P × n`.
4. **Duration toggle**: Convert stored value when toggling units, not the display.

---

## Verification

1. Run `npm run dev` in `/home/labuser/Day2_1`
2. Open `http://localhost:3000` — SIP calculator loads, inputs update results live
3. Enter values (e.g., lump sum ₹10,000, monthly ₹5,000, 12% for 5 years) — verify maturity value
4. Open `http://localhost:3000/admin/dashboard` — should redirect to `/admin/login`
5. Login with `admin` / `admin123` — should reach dashboard with stats
6. Refresh calculator page and perform calculations — admin dashboard counters increment
7. Logout — cookie cleared, redirected to login, dashboard inaccessible again
