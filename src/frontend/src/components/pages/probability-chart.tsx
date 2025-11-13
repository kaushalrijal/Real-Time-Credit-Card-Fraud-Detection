"use client"

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from "recharts"

interface Record {
      id: string
      timestamp: string
      probability: number
      isFraud: string,
      shap_values: Array<{ feature: string; value: number }>
      transactionId?: string
      amount?: number
    }

interface ProbabilityChartProps {
  records: Record[]
}

export default function ProbabilityChart({ records }: ProbabilityChartProps) {
  const chartData = records
    .slice()
    .reverse()
    .map((record, index) => ({
      id: index + 1,
      probability: Number.parseFloat((record.probability * 100).toFixed(1)),
      label: record.id.substring(4, 8),
      timestamp: record.timestamp,
      prediction: record.isFraud,
    }))

  const stats = {
    total: records.length,
    fraudCount: records.filter((r) => r.isFraud === "Fraud").length,
    avgProbability:
      records.length > 0 ? ((records.reduce((sum, r) => sum + r.probability, 0) / records.length) * 100).toFixed(1) : 0,
    maxProbability: records.length > 0 ? (Math.max(...records.map((r) => r.probability)) * 100).toFixed(1) : 0,
  }

  return (
    <div className="p-8 space-y-8">
      <div>
        <h2 className="text-2xl font-bold text-foreground mb-2">Fraud Probability Chart</h2>
        <p className="text-muted-foreground">Monitor fraud probability trends across predictions</p>
      </div>

      <div className="grid md:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium text-muted-foreground">Total Predictions</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-foreground">{stats.total}</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium text-muted-foreground">Fraud Detected</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-red-500">{stats.fraudCount}</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium text-muted-foreground">Avg Probability</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-accent">{stats.avgProbability}%</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium text-muted-foreground">Max Probability</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-accent">{stats.maxProbability}%</p>
          </CardContent>
        </Card>
      </div>

      {chartData.length === 0 ? (
        <Card>
          <CardContent className="pt-6 text-center">
            <p className="text-muted-foreground">No data yet. Run the demo to generate predictions.</p>
          </CardContent>
        </Card>
      ) : (
        <Card>
          <CardHeader>
            <CardTitle>Probability Trend (Line Chart)</CardTitle>
            <CardDescription>Fraud probability over time</CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="var(--border)" />
                <XAxis dataKey="id" tick={{ fontSize: 12 }} />
                <YAxis tick={{ fontSize: 12 }} domain={[0, 100]} />
                <Tooltip
                  contentStyle={{
                    backgroundColor: "var(--card)",
                    border: `1px solid var(--border)`,
                    borderRadius: "0.625rem",
                  }}
                  formatter={(value) => `${value}%`}
                />
                <Line
                  type="monotone"
                  dataKey="probability"
                  stroke="var(--accent)"
                  strokeWidth={2}
                  dot={{ fill: "var(--accent)", r: 4 }}
                  activeDot={{ r: 6 }}
                />
              </LineChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>
      )}
    </div>
  )
}
