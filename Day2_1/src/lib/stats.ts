interface ActivityEntry {
  timestamp: string
  action: string
  detail: string
}

// Module-level singletons — persist for the lifetime of the Node.js process
let pageVisits = 0
let calculationsPerformed = 0
const recentActivity: ActivityEntry[] = []

export function incrementPageVisits(): void {
  pageVisits++
}

export function incrementCalculations(): void {
  calculationsPerformed++
}

export function addActivity(action: string, detail: string): void {
  recentActivity.unshift({ timestamp: new Date().toISOString(), action, detail })
  if (recentActivity.length > 20) recentActivity.pop()
}

export function getStats() {
  return {
    pageVisits,
    calculationsPerformed,
    recentActivity: [...recentActivity],
  }
}
