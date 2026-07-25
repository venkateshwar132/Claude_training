import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'SIP Calculator',
  description: 'Systematic Investment Plan Calculator with compound growth',
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="antialiased">{children}</body>
    </html>
  )
}
