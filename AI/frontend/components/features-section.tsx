import { Brain, Shield, Zap, MessageCircle, Heart, Clock } from 'lucide-react'
import { Card, CardContent } from '@/components/ui/card'

const features = [
  {
    icon: Brain,
    title: 'AI-Powered Analysis',
    description: 'Advanced machine learning algorithms analyze your symptoms against our comprehensive disease database.',
  },
  {
    icon: Shield,
    title: 'Privacy First',
    description: 'Your health data stays private. We process symptoms locally and never store personal information.',
  },
  {
    icon: Zap,
    title: 'Instant Results',
    description: 'Get predictions in under a second with confidence levels and detailed explanations.',
  },
  {
    icon: MessageCircle,
    title: 'Health Chatbot',
    description: 'Ask health-related questions and get informative responses from our AI assistant.',
  },
  {
    icon: Heart,
    title: 'Precaution Guidance',
    description: 'Receive actionable precautions and recommendations for each predicted condition.',
  },
  {
    icon: Clock,
    title: '24/7 Available',
    description: 'Access health insights anytime, anywhere. No appointments or wait times needed.',
  },
]

export function FeaturesSection() {
  return (
    <section id="features" className="py-16 md:py-24 bg-muted/30">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="text-center max-w-2xl mx-auto mb-12">
          <h2 className="text-3xl md:text-4xl font-bold text-foreground mb-4 text-balance">
            Why Choose AI Health Assistant?
          </h2>
          <p className="text-muted-foreground text-lg text-pretty">
            Powered by cutting-edge technology to provide you with reliable health insights
          </p>
        </div>

        {/* Features Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {features.map((feature, index) => (
            <Card 
              key={index}
              className="group border-border/50 hover:border-primary/30 hover:shadow-lg transition-all duration-300"
            >
              <CardContent className="pt-6">
                <div className="w-12 h-12 rounded-xl gradient-health flex items-center justify-center mb-4 group-hover:scale-110 transition-transform duration-300">
                  <feature.icon className="w-6 h-6 text-primary-foreground" />
                </div>
                <h3 className="text-lg font-semibold text-foreground mb-2">
                  {feature.title}
                </h3>
                <p className="text-muted-foreground text-sm">
                  {feature.description}
                </p>
              </CardContent>
            </Card>
          ))}
        </div>

        {/* Disclaimer */}
        <div id="about" className="mt-16 p-6 rounded-2xl bg-card border border-border/50">
          <div className="flex items-start gap-4">
            <div className="w-10 h-10 rounded-lg bg-accent/10 flex items-center justify-center flex-shrink-0">
              <Shield className="w-5 h-5 text-accent" />
            </div>
            <div>
              <h3 className="font-semibold text-foreground mb-2">Important Disclaimer</h3>
              <p className="text-sm text-muted-foreground">
                AI Health Assistant is designed to provide general health information and is not a substitute 
                for professional medical advice, diagnosis, or treatment. Always seek the advice of your 
                physician or other qualified health provider with any questions you may have regarding a 
                medical condition. Never disregard professional medical advice or delay in seeking it because 
                of something you have read on this application.
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>
  )
}
