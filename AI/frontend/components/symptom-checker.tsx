'use client'

import { useState, useEffect, useMemo } from 'react'
import { Search, X, Plus, Stethoscope, AlertCircle } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { ScrollArea } from '@/components/ui/scroll-area'
import { Spinner } from '@/components/ui/spinner'
import useSWR from 'swr'

interface SymptomCheckerProps {
  onPredict: (symptoms: string[]) => void
  isLoading: boolean
}

const fetcher = (url: string) => fetch(url).then(res => res.json())

export function SymptomChecker({ onPredict, isLoading }: SymptomCheckerProps) {
  const [selectedSymptoms, setSelectedSymptoms] = useState<string[]>([])
  const [searchQuery, setSearchQuery] = useState('')
  const [showDropdown, setShowDropdown] = useState(false)

  // Fetch symptoms from API
  const { data: symptomsData } = useSWR<{ symptoms: string[] }>('/api/symptoms', fetcher)
  const allSymptoms = symptomsData?.symptoms || []

  // Filter symptoms based on search
  const filteredSymptoms = useMemo(() => {
    if (!searchQuery.trim()) return allSymptoms.slice(0, 20)
    const query = searchQuery.toLowerCase()
    return allSymptoms.filter(symptom => 
      symptom.toLowerCase().includes(query)
    ).slice(0, 20)
  }, [searchQuery, allSymptoms])

  // Handle symptom selection
  const addSymptom = (symptom: string) => {
    if (!selectedSymptoms.includes(symptom)) {
      setSelectedSymptoms(prev => [...prev, symptom])
    }
    setSearchQuery('')
    setShowDropdown(false)
  }

  // Handle symptom removal
  const removeSymptom = (symptom: string) => {
    setSelectedSymptoms(prev => prev.filter(s => s !== symptom))
  }

  // Handle prediction
  const handlePredict = () => {
    if (selectedSymptoms.length > 0) {
      onPredict(selectedSymptoms)
    }
  }

  // Close dropdown when clicking outside
  useEffect(() => {
    const handleClickOutside = () => setShowDropdown(false)
    if (showDropdown) {
      document.addEventListener('click', handleClickOutside)
      return () => document.removeEventListener('click', handleClickOutside)
    }
  }, [showDropdown])

  // Suggested common symptoms
  const commonSymptoms = [
    'headache', 'fever', 'cough', 'fatigue', 'nausea', 
    'sore throat', 'body aches', 'runny nose', 'dizziness', 'chest pain'
  ]

  return (
    <section id="symptoms" className="py-12 md:py-16">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <Card className="border-border/50 shadow-lg">
          <CardHeader className="text-center pb-4">
            <div className="w-14 h-14 rounded-2xl gradient-health flex items-center justify-center mx-auto mb-4">
              <Stethoscope className="w-7 h-7 text-primary-foreground" />
            </div>
            <CardTitle className="text-2xl md:text-3xl">Symptom Checker</CardTitle>
            <CardDescription className="text-base">
              Select your symptoms below to get AI-powered health insights
            </CardDescription>
          </CardHeader>
          
          <CardContent className="space-y-6">
            {/* Search Input */}
            <div className="relative" onClick={e => e.stopPropagation()}>
              <div className="relative">
                <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-muted-foreground" />
                <Input
                  type="text"
                  placeholder="Search symptoms (e.g., headache, fever, cough...)"
                  value={searchQuery}
                  onChange={e => {
                    setSearchQuery(e.target.value)
                    setShowDropdown(true)
                  }}
                  onFocus={() => setShowDropdown(true)}
                  className="pl-10 h-12 text-base"
                />
              </div>

              {/* Dropdown */}
              {showDropdown && filteredSymptoms.length > 0 && (
                <div className="absolute z-20 w-full mt-2 bg-card border border-border rounded-xl shadow-lg overflow-hidden">
                  <ScrollArea className="max-h-64">
                    <div className="p-2">
                      {filteredSymptoms.map(symptom => (
                        <button
                          key={symptom}
                          onClick={() => addSymptom(symptom)}
                          disabled={selectedSymptoms.includes(symptom)}
                          className="w-full flex items-center justify-between px-3 py-2.5 rounded-lg text-left hover:bg-muted transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
                        >
                          <span className="capitalize text-foreground">{symptom}</span>
                          {selectedSymptoms.includes(symptom) ? (
                            <Badge variant="secondary" className="text-xs">Added</Badge>
                          ) : (
                            <Plus className="w-4 h-4 text-primary" />
                          )}
                        </button>
                      ))}
                    </div>
                  </ScrollArea>
                </div>
              )}
            </div>

            {/* Quick Add Common Symptoms */}
            <div>
              <p className="text-sm text-muted-foreground mb-3">Common symptoms:</p>
              <div className="flex flex-wrap gap-2">
                {commonSymptoms.map(symptom => (
                  <button
                    key={symptom}
                    onClick={() => addSymptom(symptom)}
                    disabled={selectedSymptoms.includes(symptom)}
                    className="px-3 py-1.5 text-sm rounded-full border border-border bg-card hover:bg-muted hover:border-primary/30 transition-all disabled:opacity-50 disabled:cursor-not-allowed capitalize"
                  >
                    {symptom}
                  </button>
                ))}
              </div>
            </div>

            {/* Selected Symptoms */}
            {selectedSymptoms.length > 0 && (
              <div className="p-4 rounded-xl bg-muted/50 border border-border/50">
                <div className="flex items-center justify-between mb-3">
                  <p className="text-sm font-medium text-foreground">
                    Selected Symptoms ({selectedSymptoms.length})
                  </p>
                  <button
                    onClick={() => setSelectedSymptoms([])}
                    className="text-xs text-muted-foreground hover:text-destructive transition-colors"
                  >
                    Clear all
                  </button>
                </div>
                <div className="flex flex-wrap gap-2">
                  {selectedSymptoms.map(symptom => (
                    <Badge
                      key={symptom}
                      variant="default"
                      className="pl-3 pr-1.5 py-1.5 text-sm capitalize gap-1.5"
                    >
                      {symptom}
                      <button
                        onClick={() => removeSymptom(symptom)}
                        className="ml-1 p-0.5 rounded-full hover:bg-primary-foreground/20 transition-colors"
                      >
                        <X className="w-3.5 h-3.5" />
                      </button>
                    </Badge>
                  ))}
                </div>
              </div>
            )}

            {/* Warning */}
            {selectedSymptoms.length === 0 && (
              <div className="flex items-start gap-3 p-4 rounded-xl bg-accent/10 border border-accent/20">
                <AlertCircle className="w-5 h-5 text-accent flex-shrink-0 mt-0.5" />
                <p className="text-sm text-muted-foreground">
                  Please select at least one symptom to receive disease predictions. 
                  You can search for symptoms or click on common symptoms above.
                </p>
              </div>
            )}

            {/* Predict Button */}
            <Button
              onClick={handlePredict}
              disabled={selectedSymptoms.length === 0 || isLoading}
              className="w-full h-12 text-base font-semibold gradient-health hover:opacity-90 transition-opacity"
            >
              {isLoading ? (
                <>
                  <Spinner className="mr-2" />
                  Analyzing Symptoms...
                </>
              ) : (
                <>
                  <Stethoscope className="w-5 h-5 mr-2" />
                  Analyze Symptoms
                </>
              )}
            </Button>
          </CardContent>
        </Card>
      </div>
    </section>
  )
}
