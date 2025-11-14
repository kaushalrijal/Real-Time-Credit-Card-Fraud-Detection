
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Input } from "@/components/ui/input"
import { useState, useMemo, type SetStateAction, type Dispatch } from "react"

interface Record {
  id: string
  timestamp: string
  probability: number
  isFraud: string,
  shap_values: Array<{ feature: string; value: number }>
  transactionId?: string
  amount?: number
}

interface RecordsTableProps {
  records: Record[],
  setCurrentPage: Dispatch<SetStateAction<"records" | "landing" | "demo" | "visualization" | "chart" | "processor">>,
  setLastResponse: Dispatch<SetStateAction<{
    isFraud: string;
    probability: number;
    shap_values: Array<{
      feature: string;
      value: number;
    }>;
    transactionId?: string;
    amount?: number;
  } | null>>
}

export default function RecordsTable({ records, setCurrentPage, setLastResponse }: RecordsTableProps) {
  const [ searchTerm, setSearchTerm ] = useState("")
  const [ sortBy, setSortBy ] = useState<"timestamp" | "probability">("timestamp")

  const filteredRecords = useMemo(() => {
    const result = records.filter(
      (record) =>
        record.id.toLowerCase().includes(searchTerm.toLowerCase()) ||
        record.isFraud.toLowerCase().includes(searchTerm.toLowerCase()),
    )

    if (sortBy === "probability") {
      result.sort((a, b) => b.probability - a.probability)
    } else {
      result.sort((a, b) => new Date(b.timestamp).getTime() - new Date(a.timestamp).getTime())
    }

    return result
  }, [ records, searchTerm, sortBy ])

  const handleRecordClick = (record: Record) => {
    setLastResponse({ isFraud: record.isFraud, probability: record.probability, shap_values: record.shap_values, amount: record.amount, transactionId: record.transactionId })
    setCurrentPage("visualization");
  }

  return (
    <div className="p-8 space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-foreground mb-2">Prediction Records</h2>
        <p className="text-muted-foreground">History of all model predictions</p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Records</CardTitle>
          <CardDescription>{records.length} total predictions</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="flex gap-4">
            <Input
              placeholder="Search by Record ID or Prediction..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="max-w-xs"
            />
            <select
              value={sortBy}
              onChange={(e) => setSortBy(e.target.value as "timestamp" | "probability")}
              className="px-3 py-2 border border-border rounded-lg text-foreground bg-background"
            >
              <option value="timestamp">Sort by Latest</option>
              <option value="probability">Sort by Probability</option>
            </select>
          </div>

          {filteredRecords.length === 0 ? (
            <div className="text-center py-8">
              <p className="text-muted-foreground">No records found</p>
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-border">
                    <th className="text-left py-3 px-4 font-semibold text-foreground">S.N.</th>
                    <th className="text-left py-3 px-4 font-semibold text-foreground">Record ID</th>
                    <th className="text-left py-3 px-4 font-semibold text-foreground">Transaction ID</th>
                    <th className="text-left py-3 px-4 font-semibold text-foreground">Amount</th>
                    <th className="text-left py-3 px-4 font-semibold text-foreground">Timestamp</th>
                    <th className="text-left py-3 px-4 font-semibold text-foreground">Probability</th>
                    <th className="text-left py-3 px-4 font-semibold text-foreground">Prediction</th>
                  </tr>
                </thead>
                <tbody>
                  {filteredRecords.map((record, index) => (
                    <tr key={record.id} onClick={() => handleRecordClick(record)} className={`border-b border-border transition-colors ${record.isFraud === "Fraud" ? "bg-red-100" : "hover:bg-secondary/30"}`}>
                      <td className="py-3 px-4 text-foreground font-mono text-xs">{index + 1}</td>
                      <td className="py-3 px-4 text-foreground font-mono text-xs">{record.id}</td>
                      <td className="py-3 px-4 text-foreground font-mono text-xs">{record.transactionId || "N/A"}</td>
                      <td className="py-3 px-4 text-foreground font-mono text-xs">${record.amount?.toFixed(2) || "N/A"}</td>
                      <td className="py-3 px-4 text-muted-foreground">{record.timestamp}</td>
                      <td className="py-3 px-4">
                        <div className="flex items-center gap-2">
                          <div className="w-16 bg-border rounded-full h-1.5">
                            <div
                              className="bg-accent h-1.5 rounded-full"
                              style={{ width: `${record.probability * 100}%` }}
                            />
                          </div>
                          <span className="font-medium text-accent">{(record.probability * 100).toFixed(1)}%</span>
                        </div>
                      </td>
                      <td className="py-3 px-4">
                        <span
                          className={`px-3 py-1 rounded-full text-xs font-semibold ${record.isFraud === "Fraud" ? "bg-white text-red-700" : "bg-green-100 text-green-700"
                            }`}
                        >
                          {record.isFraud}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  )
}
