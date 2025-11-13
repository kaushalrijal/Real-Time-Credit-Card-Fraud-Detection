"use client"

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from "recharts"

interface ShapAreaChartProps {
  shap_values: Array<{ feature: string; value: number }>
}

export default function ShapAreaChart({ shap_values }: ShapAreaChartProps) {
  const chartData = shap_values.map((item) => ({
    feature: item.feature,
    positive: item.value > 0 ? item.value : 0,
    negative: item.value < 0 ? item.value : 0, // Keep as negative, don't use Math.abs
    value: item.value,
  }))

  // Sort by absolute value for better visualization
  const sortedData = [...chartData].sort((a, b) => Math.abs(b.value) - Math.abs(a.value))

  const CustomTooltip = ({ active, payload }: any) => {
    if (active && payload && payload.length) {
      const data = payload[0].payload
      return (
        <div className="bg-card border border-border rounded-lg p-3 shadow-lg">
          <p className="text-sm font-medium text-foreground">{data.feature}</p>
          <p className="text-sm font-bold text-foreground">Value: {data.value.toFixed(4)}</p>
        </div>
      )
    }
    return null
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>SHAP Values Contribution Area</CardTitle>
        <CardDescription>
          Diverging area chart showing positive (green above) and negative (red below) feature contributions
        </CardDescription>
      </CardHeader>
      <CardContent>
        <ResponsiveContainer width="100%" height={400}>
          <AreaChart data={sortedData} margin={{ top: 10, right: 30, left: 0, bottom: 5 }}>
            <defs>
              <linearGradient id="colorPositive" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#22c55e" stopOpacity={0.8} />
                <stop offset="95%" stopColor="#22c55e" stopOpacity={0.1} />
              </linearGradient>
              <linearGradient id="colorNegative" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#ef4444" stopOpacity={0.1} />
                <stop offset="95%" stopColor="#ef4444" stopOpacity={0.8} />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="var(--border)" />
            {/* <XAxis dataKey="feature" tick={{ fontSize: 11 }} angle={-45} textAnchor="end" height={80} /> */}
            <YAxis tick={{ fontSize: 12 }} />
            <Tooltip content={<CustomTooltip />} />
            <Area
              type="monotone"
              dataKey="positive"
              stroke="#22c55e"
              fillOpacity={1}
              fill="url(#colorPositive)"
              isAnimationActive={true}
            />
            <Area
              type="monotone"
              dataKey="negative"
              stroke="#ef4444"
              fillOpacity={1}
              fill="url(#colorNegative)"
              isAnimationActive={true}
            />
          </AreaChart>
        </ResponsiveContainer>
      </CardContent>
    </Card>
  )
}
