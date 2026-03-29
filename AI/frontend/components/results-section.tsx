'use client'

import { ArrowLeft, AlertTriangle, Shield, CheckCircle, Info, ChevronDown, ChevronUp } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Progress } from '@/components/ui/progress'
import { Spinner } from '@/components/ui/spinner'
import { useState } from 'react'
import type { PredictionResult } from '@/app/page'
import { 
  BarChart, 
  Bar, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer,
  Cell
} from 'recharts'

interface ResultsSectionProps {
  predictions: PredictionResult[]
  onReset: () => void
  isLoading: boolean
}

const severityConfig = {
  mild: { color: 'bg-emerald-500', textColor: 'text-emerald-600', label: 'Mild', bgLight: 'bg-emerald-50' },
  moderate: { color: 'bg-amber-500', textColor: 'text-amber-600', label: 'Moderate', bgLight: 'bg-amber-50' },
  serious: { color: 'bg-orange-500', textColor: 'text-orange-600', label: 'Serious', bgLight: 'bg-orange-50' },
  emergency: { color: 'bg-red-500', textColor: 'text-red-600', label: 'Emergency', bgLight: 'bg-red-50' },
}

const chartColors = ['#0d9488', '#14b8a6', '#2dd4bf', '#5eead4', '#99f6e4']

export function ResultsSection({ predictions, onReset, isLoading }: ResultsSectionProps) {
  const [expandedCard, setExpandedCard] = useState<number | null>(0)

  if (isLoading) {
    return (
      <div className="min-h-[60vh] flex items-center justify-center">
        <div className="text-center">
          <Spinner className="w-12 h-12 text-primary mx-auto mb-4" />
          <h2 className="text-xl font-semibold text-foreground mb-2">Analyzing Your Symptoms</h2>
          <p className="text-muted-foreground">Our AI is processing your information...</p>
        </div>
      </div>
    )
  }

  if (predictions.length === 0) {
    return (
      <div className="min-h-[60vh] flex items-center justify-center px-4">
        <div className="text-center max-w-md">
          <div className="w-16 h-16 rounded-2xl bg-muted flex items-center justify-center mx-auto mb-4">
            <Info className="w-8 h-8 text-muted-foreground" />
          </div>
          <h2 className="text-xl font-semibold text-foreground mb-2">No Matches Found</h2>
          <p className="text-muted-foreground mb-6">
            We couldn&apos;t find any diseases matching your symptoms. Try adding more specific symptoms or different combinations.
          </p>
          <Button onClick={onReset} variant="outline">
            <ArrowLeft className="w-4 h-4 mr-2" />
            Try Again
          </Button>
        </div>
      </div>
    )
  }

  // Prepare chart data
  const chartData = predictions.map(p => ({
    name: p.disease.length > 15 ? p.disease.substring(0, 15) + '...' : p.disease,
    confidence: p.confidence,
    fullName: p.disease,
  }))

  return (
    <section className="py-8 md:py-12">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 mb-8">
          <div>
            <h1 className="text-2xl md:text-3xl font-bold text-foreground mb-2">
              Analysis Results
            </h1>
            <p className="text-muted-foreground">
              Found {predictions.length} potential condition{predictions.length !== 1 ? 's' : ''} matching your symptoms
            </p>
          </div>
          <Button onClick={onReset} variant="outline" className="flex-shrink-0">
            <ArrowLeft className="w-4 h-4 mr-2" />
            New Analysis
          </Button>
        </div>

        {/* Warning Banner */}
        <div className="flex items-start gap-3 p-4 rounded-xl bg-accent/10 border border-accent/20 mb-8">
          <AlertTriangle className="w-5 h-5 text-accent flex-shrink-0 mt-0.5" />
          <div>
            <p className="text-sm font-medium text-foreground mb-1">Important Notice</p>
            <p className="text-sm text-muted-foreground">
              These predictions are for informational purposes only and should not be used as a substitute for professional medical diagnosis. Please consult a healthcare provider for accurate diagnosis and treatment.
            </p>
          </div>
        </div>

        {/* Main Content Grid */}
        <div className="grid lg:grid-cols-5 gap-6">
          {/* Chart Section */}
          <div className="lg:col-span-2">
            <Card className="h-full">
              <CardHeader>
                <CardTitle className="text-lg">Confidence Overview</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="h-64">
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart
                      data={chartData}
                      layout="vertical"
                      margin={{ top: 5, right: 30, left: 0, bottom: 5 }}
                    >
                      <CartesianGrid strokeDasharray="3 3" stroke="hsl(var(--border))" />
                      <XAxis 
                        type="number" 
                        domain={[0, 100]} 
                        tick={{ fontSize: 12, fill: 'hsl(var(--muted-foreground))' }}
                        tickFormatter={(value) => `${value}%`}
                      />
                      <YAxis 
                        type="category" 
                        dataKey="name" 
                        width={100}
                        tick={{ fontSize: 11, fill: 'hsl(var(--muted-foreground))' }}
                      />
                      <Tooltip 
                        content={({ active, payload }) => {
                          if (active && payload && payload.length) {
                            const data = payload[0].payload
                            return (
                              <div className="bg-card border border-border rounded-lg p-3 shadow-lg">
                                <p className="font-medium text-foreground">{data.fullName}</p>
                                <p className="text-sm text-primary">{data.confidence}% confidence</p>
                              </div>
                            )
                          }
                          return null
                        }}
                      />
                      <Bar dataKey="confidence" radius={[0, 4, 4, 0]}>
                        {chartData.map((_, index) => (
                          <Cell key={`cell-${index}`} fill={chartColors[index % chartColors.length]} />
                        ))}
                      </Bar>
                    </BarChart>
                  </ResponsiveContainer>
                </div>

                {/* Legend */}
                <div className="mt-4 pt-4 border-t border-border">
                  <p className="text-xs text-muted-foreground mb-3">Severity Levels:</p>
                  <div className="flex flex-wrap gap-3">
                    {Object.entries(severityConfig).map(([key, config]) => (
                      <div key={key} className="flex items-center gap-1.5">
                        <div className={`w-3 h-3 rounded-full ${config.color}`} />
                        <span className="text-xs text-muted-foreground">{config.label}</span>
                      </div>
                    ))}
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>

          {/* Results Cards */}
          <div className="lg:col-span-3 space-y-4">
            {predictions.map((prediction, index) => {
              const severity = severityConfig[prediction.severity as keyof typeof severityConfig] || severityConfig.mild
              const isExpanded = expandedCard === index

              return (
                <Card 
                  key={index}
                  className={`transition-all duration-300 ${
                    index === 0 ? 'ring-2 ring-primary/20' : ''
                  }`}
                >
                  <CardHeader className="pb-3">
                    <div className="flex items-start justify-between gap-4">
                      <div className="flex-1">
                        <div className="flex items-center gap-2 mb-2">
                          {index === 0 && (
                            <Badge className="bg-primary/10 text-primary border-primary/20">
                              Most Likely
                            </Badge>
                          )}
                          <Badge 
                            variant="outline" 
                            className={`${severity.bgLight} ${severity.textColor} border-0`}
                          >
                            {severity.label}
                          </Badge>
                        </div>
                        <CardTitle className="text-xl">{prediction.disease}</CardTitle>
                      </div>
                      <div className="text-right flex-shrink-0">
                        <div className="text-2xl font-bold text-primary">
                          {prediction.confidence.toFixed(1)}%
                        </div>
                        <div className="text-xs text-muted-foreground">confidence</div>
                      </div>
                    </div>
                    
                    {/* Confidence Bar */}
                    <div className="mt-3">
                      <Progress value={prediction.confidence} className="h-2" />
                    </div>
                  </CardHeader>

                  <CardContent className="pt-0">
                    {/* Matched Symptoms */}
                    <div className="flex flex-wrap gap-1.5 mb-4">
                      {prediction.matched_symptoms.map((symptom, idx) => (
                        <Badge key={idx} variant="secondary" className="text-xs capitalize">
                          <CheckCircle className="w-3 h-3 mr-1" />
                          {symptom}
                        </Badge>
                      ))}
                    </div>

                    {/* Expandable Content */}
                    <button
                      onClick={() => setExpandedCard(isExpanded ? null : index)}
                      className="flex items-center gap-2 text-sm text-primary hover:underline mb-3"
                    >
                      {isExpanded ? (
                        <>
                          <ChevronUp className="w-4 h-4" />
                          Show less
                        </>
                      ) : (
                        <>
                          <ChevronDown className="w-4 h-4" />
                          View details & precautions
                        </>
                      )}
                    </button>

                    {isExpanded && (
                      <div className="space-y-4 pt-2 border-t border-border animate-in slide-in-from-top-2 duration-200">
                        {/* Description */}
                        <div>
                          <h4 className="text-sm font-medium text-foreground mb-2 flex items-center gap-2">
                            <Info className="w-4 h-4 text-primary" />
                            About this condition
                          </h4>
                          <p className="text-sm text-muted-foreground leading-relaxed">
                            {prediction.description}
                          </p>
                        </div>

                        {/* Precautions */}
                        <div>
                          <h4 className="text-sm font-medium text-foreground mb-2 flex items-center gap-2">
                            <Shield className="w-4 h-4 text-primary" />
                            Recommended Precautions
                          </h4>
                          <ul className="space-y-2">
                            {prediction.precautions.map((precaution, idx) => (
                              <li key={idx} className="flex items-start gap-2 text-sm text-muted-foreground">
                                <CheckCircle className="w-4 h-4 text-emerald-500 flex-shrink-0 mt-0.5" />
                                {precaution}
                              </li>
                            ))}
                          </ul>
                        </div>
                      </div>
                    )}
                  </CardContent>
                </Card>
              )
            })}
          </div>
        </div>
      </div>
    </section>
  )
}
