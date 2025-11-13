"use client"

import { BarChart3, Eye, Table, TrendingUp, Zap } from "lucide-react"

interface SidebarProps {
  currentPage: "landing" | "demo" | "visualization" | "records" | "chart"
  onPageChange: (page: "landing" | "demo" | "visualization" | "records" | "chart") => void
}

export default function Sidebar({ currentPage, onPageChange }: SidebarProps) {
  const navItems = [
    { id: "demo", label: "Demo", icon: Zap },
    { id: "visualization", label: "Response Visualization", icon: Eye },
    { id: "records", label: "Records Table", icon: Table },
    { id: "chart", label: "Probability Chart", icon: TrendingUp },
  ] as const

  return (
    <aside className="w-64 border-r border-border bg-sidebar flex flex-col">
      <div className="p-6 border-b border-sidebar-border">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 bg-gradient-to-br from-accent to-accent/80 rounded-lg flex items-center justify-center">
            <BarChart3 className="w-6 h-6 text-accent-foreground" />
          </div>
          <div>
            <h2 className="font-bold text-sidebar-foreground">Fraud Guard</h2>
            <p className="text-xs text-sidebar-foreground/60">Detection System</p>
          </div>
        </div>
      </div>

      <nav className="flex-1 p-4 space-y-2">
        {navItems.map((item) => {
          const Icon = item.icon
          const isActive = currentPage === item.id
          return (
            <button
              key={item.id}
              onClick={() => onPageChange(item.id)}
              className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg transition-all ${
                isActive
                  ? "bg-sidebar-accent text-sidebar-accent-foreground font-medium"
                  : "text-sidebar-foreground hover:bg-sidebar-accent/10"
              }`}
            >
              <Icon className="w-5 h-5" />
              <span>{item.label}</span>
            </button>
          )
        })}
      </nav>

      <div className="p-4 border-t border-sidebar-border">
        <p className="text-xs text-sidebar-foreground/60">v1.0 • Production</p>
      </div>
    </aside>
  )
}
