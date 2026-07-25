import { getStats } from '@/lib/stats'
import { getActiveSessionCount } from '@/lib/session'

// Format ISO timestamp to readable local time
function formatTime(iso: string) {
  return new Date(iso).toLocaleString('en-IN', {
    day: '2-digit',
    month: 'short',
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit',
  })
}

export default function AdminDashboard() {
  // Direct import — same Node.js process as the API, shares module state
  const stats = getStats()
  const activeSessions = getActiveSessionCount()

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-slate-900 text-white">
        <div className="max-w-5xl mx-auto px-4 py-4 flex items-center justify-between">
          <div>
            <h1 className="text-xl font-bold">Admin Dashboard</h1>
            <p className="text-xs text-slate-400">SIP Calculator — System Overview</p>
          </div>
          <div className="flex items-center gap-4">
            <a href="/" className="text-xs text-slate-400 hover:text-white transition-colors">
              View Calculator
            </a>
            <form action="/api/admin/logout" method="POST">
              <button
                type="submit"
                className="text-xs bg-red-600 hover:bg-red-700 text-white px-3 py-1.5 rounded-lg transition-colors"
              >
                Logout
              </button>
            </form>
          </div>
        </div>
      </header>

      <main className="max-w-5xl mx-auto px-4 py-8 space-y-6">
        {/* Stat Cards */}
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div className="bg-white rounded-xl shadow-sm p-5 border-t-4 border-blue-400">
            <p className="text-xs font-medium text-gray-500 uppercase tracking-wide mb-1">Page Visits</p>
            <p className="text-3xl font-bold text-blue-600">{stats.pageVisits}</p>
            <p className="text-xs text-gray-400 mt-1">Since server start</p>
          </div>
          <div className="bg-white rounded-xl shadow-sm p-5 border-t-4 border-emerald-400">
            <p className="text-xs font-medium text-gray-500 uppercase tracking-wide mb-1">Calculations Performed</p>
            <p className="text-3xl font-bold text-emerald-600">{stats.calculationsPerformed}</p>
            <p className="text-xs text-gray-400 mt-1">Total SIP calculations</p>
          </div>
          <div className="bg-white rounded-xl shadow-sm p-5 border-t-4 border-purple-400">
            <p className="text-xs font-medium text-gray-500 uppercase tracking-wide mb-1">Active Sessions</p>
            <p className="text-3xl font-bold text-purple-600">{activeSessions}</p>
            <p className="text-xs text-gray-400 mt-1">Admin sessions open</p>
          </div>
        </div>

        {/* Recent Activity */}
        <div className="bg-white rounded-xl shadow-sm p-6">
          <h2 className="text-base font-semibold text-gray-800 mb-4">Recent Activity</h2>
          {stats.recentActivity.length === 0 ? (
            <p className="text-sm text-gray-400 text-center py-8">No activity recorded yet.</p>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="text-left border-b border-gray-100">
                    <th className="pb-2 text-xs font-medium text-gray-500 uppercase tracking-wide w-44">Time</th>
                    <th className="pb-2 text-xs font-medium text-gray-500 uppercase tracking-wide w-40">Action</th>
                    <th className="pb-2 text-xs font-medium text-gray-500 uppercase tracking-wide">Detail</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-50">
                  {stats.recentActivity.map((entry, i) => (
                    <tr key={i} className="hover:bg-gray-50 transition-colors">
                      <td className="py-2.5 text-gray-400 text-xs font-mono whitespace-nowrap">
                        {formatTime(entry.timestamp)}
                      </td>
                      <td className="py-2.5 pr-4">
                        <span className={`inline-flex items-center px-2 py-0.5 rounded text-xs font-medium ${
                          entry.action === 'Admin Login'
                            ? 'bg-purple-100 text-purple-700'
                            : entry.action === 'Admin Logout'
                            ? 'bg-red-100 text-red-700'
                            : 'bg-emerald-100 text-emerald-700'
                        }`}>
                          {entry.action}
                        </span>
                      </td>
                      <td className="py-2.5 text-gray-600 text-xs">{entry.detail}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>

        {/* System Info */}
        <div className="bg-white rounded-xl shadow-sm p-6">
          <h2 className="text-base font-semibold text-gray-800 mb-4">System Info</h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-sm">
            <div className="flex justify-between py-1.5 border-b border-gray-50">
              <span className="text-gray-500">Runtime</span>
              <span className="text-gray-800 font-medium">Node.js / Next.js 14</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-gray-50">
              <span className="text-gray-500">Storage</span>
              <span className="text-gray-800 font-medium">In-memory (no DB)</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-gray-50">
              <span className="text-gray-500">Session Type</span>
              <span className="text-gray-800 font-medium">HTTP-only cookie</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-gray-50">
              <span className="text-gray-500">Session TTL</span>
              <span className="text-gray-800 font-medium">8 hours</span>
            </div>
          </div>
        </div>

        <p className="text-xs text-center text-gray-400">
          Stats reset on server restart • Refresh page to update
        </p>
      </main>
    </div>
  )
}
