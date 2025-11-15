import { useState } from "react"
import Sidebar from "@/components/sidebar"
import Landing from "@/components/pages/landing"
import Demo from "@/components/pages/demo"
import ResponseVisualization from "@/components/pages/response-visualization"
import RecordsTable from "@/components/pages/records-table"
import ProbabilityChart from "@/components/pages/probability-chart"
import { getTopNFeatures } from "./utils"
import { LoadingOverlay } from "./components/Loading"
import RawDataProcessor from "@/components/pages/raw-data-processor"

export default function Home() {
  const [ currentPage, setCurrentPage ] = useState<"landing" | "demo" | "visualization" | "records" | "chart" | "processor">("demo")
  const [ isLoading, setIsLoading ] = useState<boolean>(false);
  const [ records, setRecords ] = useState<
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
  const [ lastResponse, setLastResponse ] = useState<{
    isFraud: string,
    probability: number
    shap_values: Array<{ feature: string; value: number }>
    transactionId?: string
    amount?: number
  } | null>(null)

  const [ fullShapValues, setFullShapValues ] = useState<Array<{ feature: string; value: number }>>([])

  const handleCustomData = async (customData: Record<string, any>) => {
    // Simulate backend API call with custom data
    setIsLoading(true);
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

    for (const [ key, value ] of Object.entries(result.shap_values)) {
      if (Math.abs(value as number) < 0.01) continue; // Skip negligible SHAP values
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
      shap_values: data,
      transactionId: customData.TransactionID,
      amount: Number(customData.TransactionAmt),
    }

    setRecords([ newRecord, ...records ])
    setCurrentPage("visualization")
    setIsLoading(false);
  }

  return (
    <div className="flex h-screen bg-background gap-4">
      <LoadingOverlay isLoading={isLoading} message="Analyzing..." />
      {currentPage !== "landing" && <Sidebar currentPage={currentPage} onPageChange={setCurrentPage} />}
      <div className="flex-1 flex flex-col overflow-hidden">
        {/* {currentPage !== "landing" && (
          <header className=" border-border bg-sidebar px-8 py-6 my-4 rounded-md">
            <h1 className="text-3xl font-bold text-foreground">Credit Card Fraud Detection Dashboard</h1>
            <p className="text-muted-foreground mt-1">AI-powered fraud detection with SHAP explainability</p>
          </header>
        )} */}
        <main className="flex-1 overflow-auto">
          {currentPage === "landing" && <Landing onGetStarted={() => setCurrentPage("demo")} />}
          {currentPage === "demo" && (
            <Demo onCustomData={handleCustomData} />
          )}
          {currentPage === "visualization" && <ResponseVisualization response={lastResponse} shapValues={fullShapValues} />}
          {currentPage === "records" && <RecordsTable records={records} setCurrentPage={setCurrentPage} setLastResponse={setLastResponse} />}
          {currentPage === "chart" && <ProbabilityChart records={records} />}
          {currentPage === "processor" && <RawDataProcessor />}
        </main>
      </div>
    </div>
  )
}
