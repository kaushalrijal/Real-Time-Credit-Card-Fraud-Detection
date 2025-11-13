"use client"

import { Button } from "@/components/ui/button"
import { BarChart3, Shield, Zap } from "lucide-react"

interface LandingProps {
  onGetStarted: () => void
}

export default function Landing({ onGetStarted }: LandingProps) {
  return (
    <div className="min-h-screen bg-gradient-to-br from-background via-background to-secondary flex flex-col">
      {/* Header */}
      <header className="px-6 py-6 border-b border-border">
        <div className="max-w-6xl mx-auto flex items-center gap-3">
          <div className="w-10 h-10 bg-gradient-to-br from-accent to-accent/80 rounded-lg flex items-center justify-center">
            <BarChart3 className="w-6 h-6 text-accent-foreground" />
          </div>
          <h1 className="text-2xl font-bold text-foreground">Fraud Guard</h1>
        </div>
      </header>

      {/* Hero Section */}
      <main className="flex-1 flex items-center justify-center px-6">
        <div className="max-w-2xl text-center space-y-8">
          <div className="space-y-4">
            <h2 className="text-5xl font-bold text-balance text-foreground">Advanced Credit Card Fraud Detection</h2>
            <p className="text-xl text-muted-foreground text-balance">
              Powered by AI and SHAP explainability. Detect fraudulent transactions with confidence and understand
              exactly why the model made its decision.
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-6 py-8">
            <div className="flex flex-col items-center gap-3 p-6 rounded-lg bg-secondary/50 border border-border">
              <div className="w-12 h-12 bg-gradient-to-br from-accent to-accent/80 rounded-lg flex items-center justify-center">
                <Shield className="w-6 h-6 text-accent-foreground" />
              </div>
              <h3 className="font-semibold text-foreground">High Accuracy</h3>
              <p className="text-sm text-muted-foreground">Advanced ML models with 95%+ detection rate</p>
            </div>

            <div className="flex flex-col items-center gap-3 p-6 rounded-lg bg-secondary/50 border border-border">
              <div className="w-12 h-12 bg-gradient-to-br from-accent to-accent/80 rounded-lg flex items-center justify-center">
                <Zap className="w-6 h-6 text-accent-foreground" />
              </div>
              <h3 className="font-semibold text-foreground">Real-time Analysis</h3>
              <p className="text-sm text-muted-foreground">Instant fraud classification and scoring</p>
            </div>

            <div className="flex flex-col items-center gap-3 p-6 rounded-lg bg-secondary/50 border border-border">
              <div className="w-12 h-12 bg-gradient-to-br from-accent to-accent/80 rounded-lg flex items-center justify-center">
                <BarChart3 className="w-6 h-6 text-accent-foreground" />
              </div>
              <h3 className="font-semibold text-foreground">Explainable AI</h3>
              <p className="text-sm text-muted-foreground">SHAP values show exactly what influenced each decision</p>
            </div>
          </div>

          <Button
            onClick={onGetStarted}
            className="bg-gradient-to-r from-accent to-accent/90 hover:from-accent/90 hover:to-accent text-accent-foreground px-8 py-6 text-lg"
          >
            Get Started
          </Button>
        </div>
      </main>

      {/* Footer */}
      <footer className="border-t border-border px-6 py-6 text-center text-sm text-muted-foreground">
        <p>Fraud Guard © 2025 • Enterprise-grade fraud detection</p>
      </footer>
    </div>
  )
}
