"use client"

import { useState } from "react"
import { DEMO_DATA } from "@/utils"
import { CreditCard, Download, Send, Zap } from "lucide-react"

interface DemoProps {
  onCustomData: (data: Record<string, any>) => void
}

export default function Demo({ onCustomData }: DemoProps) {
  const [ customInput, setCustomInput ] = useState("")
  const [ customError, setCustomError ] = useState("")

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
        <div className="grid md:grid-cols-4 gap-4">
          {DEMO_DATA.map((demo, index) => (
            <div className="group relative bg-white rounded-2xl shadow-lg hover:shadow-2xl transition-all duration-300 overflow-hidden border border-gray-100">
              {/* Accent gradient */}
              <div className="absolute top-0 left-0 right-0 h-1 bg-linear-to-r from-amber-400 via-amber-500 to-amber-600"></div>

              <div className="p-6">
                {/* Header */}
                <div className="flex items-start justify-between mb-4">
                  <div className="flex items-center space-x-3">
                    <div className="p-3 bg-amber-50 rounded-xl group-hover:bg-amber-100 transition-colors">
                      <CreditCard className="w-6 h-6 text-amber-500" />
                    </div>
                    <div>
                      <h3 className="font-semibold text-gray-800 text-lg">Test {index}</h3>
                      <p className="text-sm text-gray-500">ID: {demo.TransactionID}</p>
                    </div>
                  </div>
                  {/* <span className={`px-3 py-1 rounded-full text-xs font-semibold border ${"statusColors[ status ]"} uppercase tracking-wide`}>
                    {"Fraud"}
                  </span> */}
                </div>

                {/* Amount */}
                <div className="mb-6">
                  <p className="text-sm text-gray-500 mb-1">Transaction Amount</p>
                  <p className="text-3xl font-bold text-gray-900">${demo.TransactionAmt.toLocaleString()}</p>
                </div>

                {/* Test Button */}
                <button
                  onClick={() => setCustomInput(JSON.stringify(demo, null, 2))}
                  className="w-full bg-linear-to-tl from-orange-600 to-yellow-400 hover:from-amber-600 hover:to-amber-700 text-white font-semibold py-3 px-6 rounded-xl transition-all duration-200 shadow-md hover:shadow-lg disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center space-x-2"
                >
                  <Download className="w-5 h-5" />
                  <span>Load Data</span>
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* <Card className="bg-white border-border">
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
            className="bg-linear-to-tl from-orange-600 to-yellow-400 hover:from-accent/90 hover:to-accent/70 text-accent-foreground w-full disabled:opacity-50"
          >
            Submit Custom Data
          </Button>
        </CardContent>
      </Card> */}

      <div className="space-y-6 text-black">
        {/* Custom Data Section */}
        <div className=" bg-yellow-50 rounded-2xl shadow-lg border border-gray-100 overflow-hidden sticky top-8">
          <div className="bg-linear-to-tl to-yellow-400 from-whiyee  px-6 py-4">
            <h2 className="text-xl font-bold flex items-center space-x-2">
              <Send className="w-6 h-6" />
              <span>Custom Data</span>
            </h2>
          </div>

          <div className="p-6 space-y-4">
            <div>
              <label className="block text-sm font-semibold text-gray-700 mb-2">
                Enter Transaction Data
              </label>
              <textarea
                value={customInput}
                onChange={(e) => setCustomInput(e.target.value)}
                placeholder="Paste your custom transaction data here...&#10;&#10;Example:&#10;Transaction ID: TXN-999&#10;Amount: $4500.00&#10;Type: Purchase"
                className="w-full h-64 px-4 py-3 border-2 bg-white border-gray-200 rounded-xl focus:border-amber-500 focus:outline-none resize-none text-sm font-mono"
              />
            </div>

            <button
              onClick={() => handleCustomSubmit(customInput)}
              disabled={!customInput.trim()}
              className="w-full bg-linear-to-tl from-orange-600 to-yellow-400 text-white font-semibold py-3 px-6 rounded-xl transition-all duration-200 shadow-md hover:shadow-lg disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center space-x-2"
            >
              <Zap className="w-5 h-5" />
              <span>Predict</span>
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}
