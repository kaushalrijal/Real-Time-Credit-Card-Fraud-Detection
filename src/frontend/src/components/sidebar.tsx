"use client"

import { BarChart3, Eye, FileText, Table, TrendingUp, Zap } from "lucide-react"

interface SidebarProps {
  currentPage: "landing" | "demo" | "visualization" | "records" | "chart" | "processor"
  onPageChange: (page: "landing" | "demo" | "visualization" | "records" | "chart" | "processor") => void
}

export default function Sidebar({ currentPage, onPageChange }: SidebarProps) {
  const navItems = [
    { id: "demo", label: "Demo", icon: Zap },
    { id: "visualization", label: "Response", icon: Eye },
    { id: "records", label: "Records Table", icon: Table },
    { id: "chart", label: "Probability Chart", icon: TrendingUp },
    { id: "processor", label: "Raw Data Processor", icon: FileText },
  ] as const

  return (
    <aside className="w-64 flex flex-col bg-sidebar ml-4 my-4 rounded-md gap-3">
      <div className="p-6 border-sidebar-border">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 bg-linear-to-tl from-orange-600 to-yellow-400 rounded-lg flex items-center justify-center">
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
              className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg transition-all ${isActive
                // ? "bg-sidebar-accent text-sidebar-accent-foreground font-medium"
                ? " border-l-8 border-sidebar-accent font-bold bg-linear-to-tl from-orange-600/10 to-yellow-400/10"
                // : "text-sidebar-foreground hover:bg-sidebar-accent/10"
                : "text-gray-500"
                }`}
            >
              <Icon className={`w-5 h-5 ${isActive && "text-sidebar-accent"}`} />
              <span>{item.label}</span>
            </button>
          )
        })}
      </nav>

      {/* <div className="p-4 border-t border-sidebar-border">
        <p className="text-xs text-sidebar-foreground/60">v1.0 • Production</p>
      </div> */}
    </aside>
  )
}
