'use client'

import { useState } from 'react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Badge } from '@/components/ui/badge'
import { 
  Search, 
  Package, 
  MapPin, 
  Clock,
  ArrowLeft,
  Truck,
  CheckCircle,
  AlertCircle,
  Navigation
} from 'lucide-react'
import Link from 'next/link'

interface TrackingData {
  productId: string
  name: string
  status: 'in-transit' | 'delivered' | 'processing' | 'delayed'
  currentLocation: string
  destination: string
  estimatedDelivery: string
  progress: number
  timeline: Array<{
    location: string
    timestamp: string
    status: string
    description: string
  }>
  carrier: {
    name: string
    contact: string
    trackingNumber: string
  }
}

export default function TrackPage() {
  const [trackingId, setTrackingId] = useState('')
  const [loading, setLoading] = useState(false)
  const [trackingData, setTrackingData] = useState<TrackingData | null>(null)
  const [error, setError] = useState('')

  const handleTrack = async () => {
    if (!trackingId.trim()) {
      setError('Please enter a tracking ID or product ID')
      return
    }

    setLoading(true)
    setError('')

    try {
      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 2000))
      
      // Mock tracking data
      const mockData: TrackingData = {
        productId: trackingId,
        name: "Kashmir Pashmina Shawl",
        status: 'in-transit',
        currentLocation: "Jammu Distribution Center",
        destination: "New Delhi, India",
        estimatedDelivery: "2024-01-20",
        progress: 65,
        timeline: [
          {
            location: "Srinagar Workshop",
            timestamp: "2024-01-15 10:30:00",
            status: "completed",
            description: "Product picked up from artisan workshop"
          },
          {
            location: "Srinagar Regional Hub",
            timestamp: "2024-01-15 16:45:00",
            status: "completed",
            description: "Arrived at regional distribution center"
          },
          {
            location: "Jammu Distribution Center",
            timestamp: "2024-01-16 09:15:00",
            status: "completed",
            description: "In transit to main distribution hub"
          },
          {
            location: "New Delhi Main Hub",
            timestamp: "2024-01-18 14:20:00",
            status: "in-progress",
            description: "Expected arrival at main hub"
          },
          {
            location: "Final Destination",
            timestamp: "2024-01-20 11:00:00",
            status: "pending",
            description: "Estimated delivery to customer"
          }
        ],
        carrier: {
          name: "ArtisanChain Logistics",
          contact: "+91-1800-123-4567",
          trackingNumber: `AC${trackingId}123`
        }
      }

      setTrackingData(mockData)
    } catch (err) {
      setError('Tracking information not found. Please check your tracking ID.')
    } finally {
      setLoading(false)
    }
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'completed': return 'bg-emerald-100 text-emerald-800 border-emerald-200'
      case 'in-progress': return 'bg-blue-100 text-blue-800 border-blue-200'
      case 'pending': return 'bg-slate-100 text-slate-800 border-slate-200'
      default: return 'bg-slate-100 text-slate-800 border-slate-200'
    }
  }

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed': return <CheckCircle className="w-4 h-4" />
      case 'in-progress': return <Truck className="w-4 h-4" />
      case 'pending': return <Clock className="w-4 h-4" />
      default: return <Clock className="w-4 h-4" />
    }
  }

  const getOverallStatus = (status: string) => {
    switch (status) {
      case 'delivered': return { color: 'bg-emerald-100 text-emerald-800 border-emerald-200', icon: CheckCircle, text: 'Delivered' }
      case 'in-transit': return { color: 'bg-blue-100 text-blue-800 border-blue-200', icon: Truck, text: 'In Transit' }
      case 'processing': return { color: 'bg-orange-100 text-orange-800 border-orange-200', icon: Package, text: 'Processing' }
      case 'delayed': return { color: 'bg-red-100 text-red-800 border-red-200', icon: AlertCircle, text: 'Delayed' }
      default: return { color: 'bg-slate-100 text-slate-800 border-slate-200', icon: Package, text: 'Unknown' }
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <div className="mb-8">
          <Link href="/" className="inline-flex items-center text-muted-foreground hover:text-foreground mb-4">
            <ArrowLeft className="w-4 h-4 mr-2" />
            Back to Home
          </Link>
          <div className="text-center">
            <h1 className="text-3xl lg:text-4xl font-bold mb-4">Supply Chain Tracking</h1>
            <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
              Track your Jammu and Kashmir handicraft's journey from artisan to delivery
            </p>
          </div>
        </div>

        {/* Tracking Input */}
        <Card className="mb-8">
          <CardContent className="p-6">
            <div className="flex gap-3">
              <div className="flex-1 relative">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-muted-foreground w-4 h-4" />
                <Input
                  placeholder="Enter tracking ID or product ID (e.g., AK-2024-PSHM-001)"
                  value={trackingId}
                  onChange={(e) => setTrackingId(e.target.value)}
                  className="pl-10"
                  onKeyPress={(e) => e.key === 'Enter' && handleTrack()}
                />
              </div>
              <Button onClick={handleTrack} disabled={loading}>
                {loading ? 'Tracking...' : 'Track Package'}
              </Button>
            </div>
            {error && (
              <div className="mt-3 p-3 bg-red-50 border border-red-200 rounded-lg">
                <p className="text-sm text-red-800">{error}</p>
              </div>
            )}
          </CardContent>
        </Card>

        {/* Tracking Results */}
        {trackingData && (
          <div className="space-y-6">
            {/* Overall Status */}
            <Card>
              <CardContent className="p-6">
                <div className="flex items-center justify-between mb-4">
                  <div>
                    <h2 className="text-2xl font-bold mb-2">{trackingData.name}</h2>
                    <p className="text-muted-foreground">Tracking ID: {trackingData.productId}</p>
                  </div>
                  <Badge className={getOverallStatus(trackingData.status).color}>
                    {(() => {
                      const Icon = getOverallStatus(trackingData.status).icon
                      return <Icon className="w-4 h-4 mr-2" />
                    })()}
                    {getOverallStatus(trackingData.status).text}
                  </Badge>
                </div>

                {/* Progress Bar */}
                <div className="mb-6">
                  <div className="flex justify-between text-sm mb-2">
                    <span>Progress</span>
                    <span>{trackingData.progress}%</span>
                  </div>
                  <div className="w-full bg-slate-200 rounded-full h-2">
                    <div 
                      className="bg-emerald-600 h-2 rounded-full transition-all duration-500"
                      style={{ width: `${trackingData.progress}%` }}
                    ></div>
                  </div>
                </div>

                {/* Route Information */}
                <div className="grid md:grid-cols-3 gap-4">
                  <div className="text-center p-4 bg-slate-50 rounded-lg">
                    <MapPin className="w-6 h-6 mx-auto mb-2 text-slate-600" />
                    <div className="text-sm text-muted-foreground">Current Location</div>
                    <div className="font-medium">{trackingData.currentLocation}</div>
                  </div>
                  <div className="text-center p-4 bg-slate-50 rounded-lg">
                    <Navigation className="w-6 h-6 mx-auto mb-2 text-slate-600" />
                    <div className="text-sm text-muted-foreground">Destination</div>
                    <div className="font-medium">{trackingData.destination}</div>
                  </div>
                  <div className="text-center p-4 bg-slate-50 rounded-lg">
                    <Clock className="w-6 h-6 mx-auto mb-2 text-slate-600" />
                    <div className="text-sm text-muted-foreground">Est. Delivery</div>
                    <div className="font-medium">{trackingData.estimatedDelivery}</div>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Timeline */}
            <Card>
              <CardHeader>
                <CardTitle>Journey Timeline</CardTitle>
                <CardDescription>
                  Complete tracking history of your handicraft
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-6">
                  {trackingData.timeline.map((event, index) => (
                    <div key={index} className="flex items-start gap-4">
                      <div className="flex flex-col items-center">
                        <div className={`w-10 h-10 rounded-full flex items-center justify-center ${getStatusColor(event.status)}`}>
                          {getStatusIcon(event.status)}
                        </div>
                        {index < trackingData.timeline.length - 1 && (
                          <div className="w-0.5 h-16 bg-slate-300 mt-2"></div>
                        )}
                      </div>
                      <div className="flex-1 pb-8">
                        <div className="flex items-center gap-2 mb-1">
                          <h4 className="font-medium">{event.location}</h4>
                          <Badge variant="outline" className={getStatusColor(event.status)}>
                            {event.status}
                          </Badge>
                        </div>
                        <p className="text-sm text-muted-foreground mb-1">{event.description}</p>
                        <p className="text-xs text-muted-foreground flex items-center gap-1">
                          <Clock className="w-3 h-3" />
                          {event.timestamp}
                        </p>
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>

            {/* Carrier Information */}
            <Card>
              <CardHeader>
                <CardTitle>Carrier Information</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="grid md:grid-cols-3 gap-4">
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Carrier Name</label>
                    <p className="font-medium">{trackingData.carrier.name}</p>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Contact</label>
                    <p>{trackingData.carrier.contact}</p>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Tracking Number</label>
                    <p className="font-mono">{trackingData.carrier.trackingNumber}</p>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Blockchain Verification */}
            <Card>
              <CardHeader>
                <CardTitle>Blockchain Verification</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="flex items-center gap-3 p-4 bg-emerald-50 rounded-lg">
                  <CheckCircle className="w-6 h-6 text-emerald-600" />
                  <div>
                    <h4 className="font-medium text-emerald-900">Verified on Blockchain</h4>
                    <p className="text-sm text-emerald-800">
                      This product's journey is recorded and verified on the ArtisanChain blockchain
                    </p>
                  </div>
                </div>
                <div className="mt-4">
                  <Button variant="outline" className="w-full">
                    View Blockchain Details
                  </Button>
                </div>
              </CardContent>
            </Card>
          </div>
        )}

        {/* Instructions */}
        {!trackingData && (
          <Card>
            <CardHeader>
              <CardTitle>How to Track Your Handicraft</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="grid md:grid-cols-2 gap-6">
                <div className="space-y-4">
                  <h4 className="font-medium">Tracking Methods</h4>
                  <div className="space-y-3">
                    <div className="flex items-start gap-3">
                      <div className="w-6 h-6 bg-emerald-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                        <span className="text-emerald-600 text-sm font-bold">1</span>
                      </div>
                      <div>
                        <h5 className="font-medium">Product ID</h5>
                        <p className="text-sm text-muted-foreground">
                          Use the product ID found on your handicraft's tag
                        </p>
                      </div>
                    </div>
                    <div className="flex items-start gap-3">
                      <div className="w-6 h-6 bg-emerald-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                        <span className="text-emerald-600 text-sm font-bold">2</span>
                      </div>
                      <div>
                        <h5 className="font-medium">QR Code</h5>
                        <p className="text-sm text-muted-foreground">
                          Scan the QR code to automatically get tracking information
                        </p>
                      </div>
                    </div>
                    <div className="flex items-start gap-3">
                      <div className="w-6 h-6 bg-emerald-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                        <span className="text-emerald-600 text-sm font-bold">3</span>
                      </div>
                      <div>
                        <h5 className="font-medium">Tracking Number</h5>
                        <p className="text-sm text-muted-foreground">
                          Use the tracking number provided by the carrier
                        </p>
                      </div>
                    </div>
                  </div>
                </div>
                <div className="space-y-4">
                  <h4 className="font-medium">Tracking Features</h4>
                  <ul className="space-y-2 text-sm">
                    <li className="flex items-center gap-2">
                      <CheckCircle className="w-4 h-4 text-emerald-600" />
                      <span>Real-time location updates</span>
                    </li>
                    <li className="flex items-center gap-2">
                      <CheckCircle className="w-4 h-4 text-emerald-600" />
                      <span>Complete journey timeline</span>
                    </li>
                    <li className="flex items-center gap-2">
                      <CheckCircle className="w-4 h-4 text-emerald-600" />
                      <span>Blockchain-verified tracking</span>
                    </li>
                    <li className="flex items-center gap-2">
                      <CheckCircle className="w-4 h-4 text-emerald-600" />
                      <span>Estimated delivery dates</span>
                    </li>
                    <li className="flex items-center gap-2">
                      <CheckCircle className="w-4 h-4 text-emerald-600" />
                      <span>Carrier contact information</span>
                    </li>
                  </ul>
                </div>
              </div>
            </CardContent>
          </Card>
        )}
      </div>
    </div>
  )
}