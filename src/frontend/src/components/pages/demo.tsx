"use client"

import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { DEMO_DATA } from "@/utils"

interface DemoProps {
//   onRunDemo: (data: {
//     prediction: string
//     probability: number
//     shap_values: Array<{ feature: string; value: number }>
//     transactionId?: string
//     amount?: number
//   }) => void
  onCustomData: (data: Record<string, any>) => void
  lastResponse: {
    isFraud: string,
    probability: number
    shap_values: Array<{ feature: string; value: number }>
    transactionId?: string
    amount?: number
  } | null
}

export default function Demo({ onCustomData, lastResponse }: DemoProps) {
  const [customInput, setCustomInput] = useState("")
  const [customError, setCustomError] = useState("")

  const handleCustomSubmit = (customData: string) => {
    try {
      setCustomError("")
      const data = JSON.parse(customData)
      if (typeof data !== "object" || data === null) {
        setCustomError("Please enter a valid JSON object")
        return
      }
      onCustomData(data)
      setCustomInput("")
    } catch (e) {
      setCustomError("Invalid JSON format. Please check your input.")
    }
  }

  return (
    <div className="p-8 space-y-8">
      <div>
        <h2 className="text-2xl font-bold text-foreground mb-2">Fraud Detection Demo</h2>
        <p className="text-muted-foreground">
          Click a demo button to test with sample data, or submit custom data to the backend.
        </p>
      </div>

      <div>
        <h3 className="text-lg font-semibold text-foreground mb-4">Predefined Demos</h3>
        <div className="grid md:grid-cols-2 gap-4">
          {DEMO_DATA.map((demo, index) => (
            <Card key={index} className="bg-white border-border hover:border-accent/50 transition-colors">
              <CardHeader className="pb-3">
                <CardTitle className="text-base text-foreground">Demo {index + 1}</CardTitle>
                {/* <CardDescription>
                  {demo.prediction === "Fraud" ? "🔴 Fraud" : "🟢 Legitimate"} • {(demo.probability * 100).toFixed(0)}%
                  confidence
                </CardDescription> */}
              </CardHeader>
              <CardContent className="space-y-3">
                <div className="text-sm text-foreground">
                  <p>
                    ID: <span className="font-mono text-accent">{demo.TransactionID}</span>
                  </p>
                  <p>
                    Amount: <span className="font-semibold text-accent">${demo.TransactionAmt.toFixed(2)}</span>
                  </p>
                </div>
                <Button
                  onClick={() => setCustomInput(JSON.stringify(demo, null, 2))}
                  className="w-full bg-gradient-to-r from-accent to-accent/80 hover:from-accent/90 hover:to-accent/70 text-accent-foreground font-medium"
                >
                  Use Demo
                </Button>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>

      <Card className="bg-white border-border">
        <CardHeader>
          <CardTitle>Custom Data Input</CardTitle>
          <CardDescription>Submit custom transaction data as JSON to get predictions</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="space-y-2">
            <label className="text-sm font-medium text-foreground">JSON Data</label>
            <textarea
              value={customInput}
              onChange={(e) => setCustomInput(e.target.value)}
              placeholder={'{"transactionId": "TXN-001", "amount": 150.00, "merchant": "Coffee Shop", "country": "US"}'}
              className="w-full h-32 p-3 rounded-lg bg-background border border-border text-foreground placeholder:text-muted-foreground text-sm font-mono"
            />
            {customError && <p className="text-sm text-red-500">{customError}</p>}
          </div>
          <Button
            onClick={() => handleCustomSubmit(customInput)}
            disabled={!customInput.trim()}
            className="bg-gradient-to-r from-accent to-accent/80 hover:from-accent/90 hover:to-accent/70 text-accent-foreground w-full disabled:opacity-50"
          >
            Submit Custom Data
          </Button>
        </CardContent>
      </Card>
    </div>
  )
}
