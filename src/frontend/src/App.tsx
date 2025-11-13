import { useState } from "react"
import Sidebar from "@/components/sidebar"
import Landing from "@/components/pages/landing"
import Demo from "@/components/pages/demo"
import ResponseVisualization from "@/components/pages/response-visualization"
import RecordsTable from "@/components/pages/records-table"
import ProbabilityChart from "@/components/pages/probability-chart"
import { getTopNFeatures } from "./utils"

export default function Home() {
  const [currentPage, setCurrentPage] = useState<"landing" | "demo" | "visualization" | "records" | "chart">("landing")
  const [records, setRecords] = useState<
    Array<{
      id: string
      timestamp: string
      probability: number
      isFraud: string,
      shap_values: Array<{ feature: string; value: number }>
      transactionId?: string
      amount?: number
    }>
  >([])
  const [lastResponse, setLastResponse] = useState<{
    isFraud: string,
    probability: number
    shap_values: Array<{ feature: string; value: number }>
    transactionId?: string
    amount?: number
  } | null>(null)

  const [fullShapValues, setFullShapValues] = useState<Array<{ feature: string; value: number }>>([])

  // const handleRunDemo = async (demoData: {
  //   prediction: string
  //   probability: number
  //   shap_values: Array<{ feature: string; value: number }>
  //   transactionId?: string
  //   amount?: number
  // }) => {
  //   setLastResponse(demoData)

  //   // Add to records
  //   const newRecord = {
  //     id: `REC-${Date.now()}`,
  //     timestamp: new Date().toLocaleString(),
  //     probability: demoData.probability,
  //     prediction: demoData.prediction,
  //     shap_values: demoData.shap_values,
  //     transactionId: demoData.transactionId,
  //     amount: demoData.amount,
  //   }

  //   setRecords([newRecord, ...records])
  //   setCurrentPage("visualization")
  // }

  const handleCustomData = async (customData: Record<string, any>) => {
    // Simulate backend API call with custom data
    const response = await fetch("http://localhost:8000/api/v1/predict", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(customData),
    })

    const data: Array<{ feature: string; value: number }> = []



    const result = await response.json();
    const topValues = getTopNFeatures(result.shap_values, 20);

    for (const [key, value] of Object.entries(result.shap_values)) {
      data.push({ feature: key, value: value as number });
    }

    setFullShapValues(data);


    setLastResponse({
      isFraud: Math.round(Number(result.isFraud)) == 1 ? "Fraud" : "Legit",
      probability: result.prediction_score,
      shap_values: topValues,
      transactionId: customData.TransactionID,
      amount: Number(customData.TransactionAmt)
    })

    const newRecord = {
      id: `REC-${customData.TransactionID}-${Date.now()}`,
      timestamp: new Date().toLocaleString(),
      probability: result.prediction_score,
      isFraud: Math.round(Number(result.isFraud)) == 1 ? "Fraud" : "Legit",
      shap_values: topValues,
      transactionId: customData.TransactionID,
      amount: Number(customData.TransactionAmt),
    }

    setRecords([newRecord, ...records])
    setCurrentPage("visualization")
  }

  return (
    <div className="flex h-screen bg-background">
      {currentPage !== "landing" && <Sidebar currentPage={currentPage} onPageChange={setCurrentPage} />}
      <div className="flex-1 flex flex-col overflow-hidden">
        {currentPage !== "landing" && (
          <header className="border-b border-border bg-background px-8 py-6">
            <h1 className="text-3xl font-bold text-foreground">Credit Card Fraud Detection Dashboard</h1>
            <p className="text-muted-foreground mt-1">AI-powered fraud detection with SHAP explainability</p>
          </header>
        )}
        <main className="flex-1 overflow-auto">
          {currentPage === "landing" && <Landing onGetStarted={() => setCurrentPage("demo")} />}
          {currentPage === "demo" && (
            <Demo onCustomData={handleCustomData} lastResponse={lastResponse} />
          )}
          {currentPage === "visualization" && <ResponseVisualization response={lastResponse} shapValues={fullShapValues} />}
          {currentPage === "records" && <RecordsTable records={records} />}
          {currentPage === "chart" && <ProbabilityChart records={records} />}
        </main>
      </div>
    </div>
  )
}
