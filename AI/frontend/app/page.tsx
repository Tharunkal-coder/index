'use client'

import { useState } from 'react'
import { Header } from '@/components/header'
import { HeroSection } from '@/components/hero-section'
import { SymptomChecker } from '@/components/symptom-checker'
import { ResultsSection } from '@/components/results-section'
import { ChatBot } from '@/components/chat-bot'
import { FeaturesSection } from '@/components/features-section'
import { Footer } from '@/components/footer'

export interface PredictionResult {
  disease: string
  confidence: number
  description: string
  precautions: string[]
  severity: string
  matched_symptoms: string[]
}

export default function Home() {
  const [predictions, setPredictions] = useState<PredictionResult[]>([])
  const [isLoading, setIsLoading] = useState(false)
  const [showResults, setShowResults] = useState(false)
  const [isChatOpen, setIsChatOpen] = useState(false)

  const handlePrediction = async (symptoms: string[]) => {
    if (symptoms.length === 0) return
    
    setIsLoading(true)
    try {
      const response = await fetch('/api/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ symptoms }),
      })
      
      if (!response.ok) throw new Error('Prediction failed')
      
      const data = await response.json()
      setPredictions(data.predictions || [])
      setShowResults(true)
    } catch (error) {
      console.error('[v0] Prediction error:', error)
      setPredictions([])
    } finally {
      setIsLoading(false)
    }
  }

  const handleReset = () => {
    setPredictions([])
    setShowResults(false)
  }

  return (
    <div className="min-h-screen flex flex-col">
      <Header onChatOpen={() => setIsChatOpen(true)} />
      
      <main className="flex-1">
        {!showResults ? (
          <>
            <HeroSection />
            <SymptomChecker onPredict={handlePrediction} isLoading={isLoading} />
            <FeaturesSection />
          </>
        ) : (
          <ResultsSection 
            predictions={predictions} 
            onReset={handleReset}
            isLoading={isLoading}
          />
        )}
      </main>

      <Footer />
      
      <ChatBot isOpen={isChatOpen} onClose={() => setIsChatOpen(false)} />
    </div>
  )
}
