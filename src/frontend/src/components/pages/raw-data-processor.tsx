import { useState } from "react"
import { Copy, ChevronDown, ChevronUp } from 'lucide-react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { createJSONFromStringArrays } from "@/utils"

export default function RawDataProcessor() {
    const [ inputData, setInputData ] = useState("")
    const [ outputData, setOutputData ] = useState("")
    const [ error, setError ] = useState("")
    const [ copied, setCopied ] = useState(false)
    const [ expandedSections, setExpandedSections ] = useState({
        input: true,
        output: true,
    })

    const handleProcess = () => {
        setError("")
        try {
            // Validate JSON input
            // const parsed = JSON.parse(inputData)
            const data = createJSONFromStringArrays(inputData);

            setOutputData(JSON.stringify(data, null, 2))
        } catch (err) {
            console.log(err)
            setError("Invalid JSON format. Please check your input.")
            setOutputData("")
        }
    }

    const handleCopyOutput = () => {
        if (outputData) {
            navigator.clipboard.writeText(outputData)
            setCopied(true)
            setTimeout(() => setCopied(false), 2000)
        }
    }

    const toggleSection = (section: "input" | "output") => {
        setExpandedSections((prev) => ({
            ...prev,
            [ section ]: !prev[ section ],
        }))
    }

    return (
        <div className="p-8 max-w-6xl mx-auto">
            <div className="mb-8">
                <h1 className="text-2xl font-bold text-foreground mb-2">Raw Data Processor</h1>
                <p className="text-muted-foreground">Input raw data in array format and get processed output</p>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
                {/* Input Section */}
                <Card>
                    <CardHeader className="pb-3">
                        <button
                            onClick={() => toggleSection("input")}
                            className="flex items-center justify-between w-full hover:opacity-70 transition-opacity"
                        >
                            <div>
                                <CardTitle>Input Data</CardTitle>
                                <CardDescription>Paste your raw data here</CardDescription>
                            </div>
                            {expandedSections.input ? (
                                <ChevronUp className="w-5 h-5 text-accent" />
                            ) : (
                                <ChevronDown className="w-5 h-5 text-accent" />
                            )}
                        </button>
                    </CardHeader>

                    {expandedSections.input && (
                        <CardContent className="space-y-4">
                            <textarea
                                value={inputData}
                                onChange={(e) => setInputData(e.target.value)}
                                placeholder={'{\n  "feature1": "value1",\n  "feature2": "value2"\n}'}
                                className="w-full h-64 p-4 border border-border rounded-lg font-mono text-sm bg-background focus:outline-none focus:ring-2 focus:ring-accent/50 resize-none"
                            />
                            <button
                                onClick={handleProcess}
                                className="w-full bg-linear-to-r from-accent to-accent/80 text-accent-foreground font-medium py-2 rounded-lg hover:opacity-90 transition-opacity"
                            >
                                Process Data
                            </button>
                            {error && <div className="text-destructive text-sm bg-destructive/10 p-3 rounded-lg">{error}</div>}
                        </CardContent>
                    )}
                </Card>

                {/* Output Section */}
                <Card>
                    <CardHeader className="pb-3">
                        <button
                            onClick={() => toggleSection("output")}
                            className="flex items-center justify-between w-full hover:opacity-70 transition-opacity"
                        >
                            <div>
                                <CardTitle>Output Data</CardTitle>
                                <CardDescription>Processed output ready to copy</CardDescription>
                            </div>
                            {expandedSections.output ? (
                                <ChevronUp className="w-5 h-5 text-accent" />
                            ) : (
                                <ChevronDown className="w-5 h-5 text-accent" />
                            )}
                        </button>
                    </CardHeader>

                    {expandedSections.output && (
                        <CardContent className="space-y-4">
                            <div className="w-full h-64 p-4 border border-border rounded-lg font-mono text-sm bg-secondary overflow-auto">
                                {outputData ? (
                                    <pre className="whitespace-pre-wrap wrap-break-words text-foreground">{outputData}</pre>
                                ) : (
                                    <div className="text-muted-foreground italic">Output will appear here after processing</div>
                                )}
                            </div>
                            <button
                                onClick={handleCopyOutput}
                                disabled={!outputData}
                                className={`w-full flex items-center justify-center gap-2 font-medium py-2 rounded-lg transition-all ${outputData
                                    ? "bg-linear-to-r from-accent to-accent/80 text-accent-foreground hover:opacity-90"
                                    : "bg-muted text-muted-foreground cursor-not-allowed"
                                    }`}
                            >
                                <Copy className="w-4 h-4" />
                                {copied ? "Copied!" : "Copy Output"}
                            </button>
                        </CardContent>
                    )}
                </Card>
            </div>
        </div>
    )
}
