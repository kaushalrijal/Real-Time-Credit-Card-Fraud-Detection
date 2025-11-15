"use client"

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
// import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from "recharts"
// import ShapAreaChart from "../shap-area-chart"

interface ResponseVisualizationProps {
  response: {
    isFraud: string,
    probability: number
    shap_values: Array<{ feature: string; value: number }>
    transactionId?: string
    amount?: number
  } | null

  shapValues: Array<{ feature: string; value: number }>
}

export default function ResponseVisualization({ response, shapValues }: ResponseVisualizationProps) {
  if (!response) {
    return (
      <div className="p-8">
        <Card className="bg-secondary">
          <CardContent className="pt-6 text-center">
            <p className="text-muted-foreground">Run the demo first to see visualizations</p>
          </CardContent>
        </Card>
      </div>
    )
  }

  const topShapValues = [ ...response.shap_values ].sort((a, b) => Math.abs(b.value) - Math.abs(a.value))

  const shapWithColors = topShapValues.map((item) => ({
    ...item,
    fill: item.value > 0 ? "#22c55e" : "#ef4444", // green for positive, red for negative
  }))

  return (
    <div className="p-8 space-y-8">
      <div>
        <h2 className="text-2xl font-bold text-foreground mb-2">Response Visualization</h2>
        <p className="text-muted-foreground">Detailed analysis of model output and SHAP values</p>
      </div>

      <div className="grid md:grid-cols-2 gap-6">
        <Card>
          <CardHeader>
            <CardTitle>Transaction Details</CardTitle>
            <CardDescription>Transaction information</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <div>
              <p className="text-sm text-muted-foreground mb-2">Transaction ID</p>
              <p className="text-lg font-mono font-semibold text-foreground">{response.transactionId || "N/A"}</p>
            </div>
            <div>
              <p className="text-sm text-muted-foreground mb-2">Amount</p>
              <p className="text-2xl font-bold text-foreground">${response.amount?.toFixed(2) || "N/A"}</p>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Prediction Result</CardTitle>
            <CardDescription>Model classification and confidence</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <div>
              <p className="text-sm text-muted-foreground mb-2">Classification</p>
              <p
                className={`text-2xl font-bold ${response.isFraud === "Fraud" ? "text-red-500" : "text-green-500"}`}
              >
                {response.isFraud}
              </p>
            </div>
            <div>
              <p className="text-sm text-muted-foreground mb-2">Confidence Score</p>
              <p className="text-2xl font-bold text-accent">{((response.isFraud === "Fraud" ? response.probability : 1 - response.probability) * 100).toFixed(2)}%</p>
              <div className="mt-4 w-full bg-border rounded-full h-3">
                <div
                  className="bg-linear-to-r from-accent to-accent/80 h-3 rounded-full transition-all"
                  style={{ width: `${(response.isFraud === "Fraud" ? response.probability : 1 - response.probability) * 100}%` }}
                />
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Probability Distribution</CardTitle>
          <CardDescription>Fraud vs Not Fraud</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            <div>
              <div className="flex justify-between mb-2">
                <p className="text-sm font-medium text-foreground">Fraud</p>
                <p className="text-sm font-bold text-foreground">{(response.probability * 100).toFixed(2)}%</p>
              </div>
              <div className="w-full bg-border rounded-full h-2">
                <div
                  className="bg-linear-to-r from-red-500 to-red-400 h-2 rounded-full"
                  style={{ width: `${response.probability * 100}%` }}
                />
              </div>
            </div>
            <div>
              <div className="flex justify-between mb-2">
                <p className="text-sm font-medium text-foreground">Not Fraud</p>
                <p className="text-sm font-bold text-foreground">{((1 - response.probability) * 100).toFixed(2)}%</p>
              </div>
              <div className="w-full bg-border rounded-full h-2">
                <div
                  className="bg-linear-to-r from-green-500 to-green-400 h-2 rounded-full"
                  style={{ width: `${(1 - response.probability) * 100}%` }}
                />
              </div>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* <Card>
        <CardHeader>
          <CardTitle>Top 10 SHAP Feature Importance</CardTitle>
          <CardDescription>
            How each feature contributes to the prediction (green = positive impact, red = negative impact)
          </CardDescription>
        </CardHeader>
        <CardContent>
          <ResponsiveContainer width="100%" height={600}>
            <BarChart data={shapWithColors} layout="vertical" margin={{ top: 5, right: 30, left: 200, bottom: 5 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="var(--border)" />
              <XAxis type="number" tick={{ fontSize: 12 }} />
              <YAxis dataKey="feature" type="category" tick={{ fontSize: 12 }} width={190} />
              <Tooltip
                contentStyle={{
                  backgroundColor: "var(--card)",
                  border: `1px solid var(--border)`,
                  borderRadius: "0.625rem",
                }}
              />
              <Bar dataKey="value" radius={[ 0, 8, 8, 0 ]} />
            </BarChart>
          </ResponsiveContainer>
        </CardContent>
      </Card> */}

      <Card>
        <CardHeader>
          <CardTitle>Feature Contribution Breakdown</CardTitle>
          <CardDescription>Individual feature impact on final prediction</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            {topShapValues.map((item) => (
              <div key={item.feature}>
                <div className="flex justify-between mb-1">
                  <span className="text-sm font-medium text-foreground">{item.feature}</span>
                  <span className={`text-sm font-bold ${item.value > 0 ? "text-green-500" : "text-red-500"}`}>
                    {item.value > 0 ? "+" : ""}
                    {(item.value).toFixed(3)}
                  </span>
                </div>
                <div className="w-full bg-border rounded-full h-2 overflow-hidden">
                  <div
                    className={`h-2 rounded-full ${item.value > 0 ? "bg-green-500" : "bg-red-500"}`}
                    style={{ width: `${Math.abs(item.value) * 100}%` }}
                  />
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* <ShapAreaChart shap_values={shapValues} /> */}
    </div>
  )
}
