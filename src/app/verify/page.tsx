'use client'

import { useState } from 'react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Badge } from '@/components/ui/badge'
import { Alert, AlertDescription } from '@/components/ui/alert'
import { 
  QrCode, 
  CheckCircle, 
  AlertCircle, 
  Package, 
  User, 
  MapPin, 
  Calendar,
  ArrowLeft,
  ExternalLink
} from 'lucide-react'
import Link from 'next/link'

interface ProductData {
  productId: string
  name: string
  description: string
  category: string
  materials: string
  artisan: {
    name: string
    region: string
    specialty: string
  }
  currentLocation: string
  status: string
  journey: Array<{
    location: string
    timestamp: string
    handler: string
  }>
  authenticity: {
    verified: boolean
    blockchainHash: string
    verificationDate: string
  }
}

export default function VerifyPage() {
  const [productId, setProductId] = useState('')
  const [loading, setLoading] = useState(false)
  const [productData, setProductData] = useState<ProductData | null>(null)
  const [error, setError] = useState('')

  const handleVerify = async () => {
    if (!productId.trim()) {
      setError('Please enter a product ID or scan QR code')
      return
    }

    setLoading(true)
    setError('')

    try {
      // Simulate API call to verify product
      await new Promise(resolve => setTimeout(resolve, 2000))
      
      // Mock data for demonstration
      const mockData: ProductData = {
        productId: productId,
        name: "Kashmir Pashmina Shawl",
        description: "Hand-woven pure pashmina shawl with traditional Kashmiri embroidery",
        category: "Textiles",
        materials: "100% Pashmina Wool, Silk threads",
        artisan: {
          name: "Mohammad Yousuf",
          region: "Srinagar, Jammu & Kashmir",
          specialty: "Pashmina Weaving"
        },
        currentLocation: "New Delhi, India",
        status: "In Transit",
        journey: [
          {
            location: "Srinagar, Jammu & Kashmir",
            timestamp: "2024-01-15 10:30:00",
            handler: "Artisan Workshop"
          },
          {
            location: "Jammu, Jammu & Kashmir",
            timestamp: "2024-01-16 14:20:00",
            handler: "Regional Distribution Center"
          },
          {
            location: "New Delhi, India",
            timestamp: "2024-01-18 09:15:00",
            handler: "Main Distribution Hub"
          }
        ],
        authenticity: {
          verified: true,
          blockchainHash: "0x7f8a9b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0",
          verificationDate: "2024-01-15 10:30:00"
        }
      }

      setProductData(mockData)
    } catch (err) {
      setError('Failed to verify product. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const handleScanQR = () => {
    // Simulate QR code scanning
    const mockProductId = "AK-2024-PSHM-001"
    setProductId(mockProductId)
    handleVerify()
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
            <h1 className="text-3xl lg:text-4xl font-bold mb-4">Product Verification</h1>
            <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
              Verify the authenticity of your Jammu and Kashmir handicraft using our blockchain-powered system
            </p>
          </div>
        </div>

        <div className="grid lg:grid-cols-2 gap-8">
          {/* Verification Input */}
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <QrCode className="w-5 h-5" />
                Enter Product ID
              </CardTitle>
              <CardDescription>
                Enter the product ID manually or scan the QR code
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="space-y-2">
                <label htmlFor="productId" className="text-sm font-medium">
                  Product ID
                </label>
                <Input
                  id="productId"
                  placeholder="e.g., AK-2024-PSHM-001"
                  value={productId}
                  onChange={(e) => setProductId(e.target.value)}
                  className="text-lg"
                />
              </div>
              
              <div className="flex gap-3">
                <Button 
                  onClick={handleVerify} 
                  disabled={loading}
                  className="flex-1"
                >
                  {loading ? 'Verifying...' : 'Verify Product'}
                </Button>
                <Button 
                  variant="outline" 
                  onClick={handleScanQR}
                  disabled={loading}
                >
                  <QrCode className="w-4 h-4 mr-2" />
                  Scan QR
                </Button>
              </div>

              {error && (
                <Alert variant="destructive">
                  <AlertCircle className="h-4 w-4" />
                  <AlertDescription>{error}</AlertDescription>
                </Alert>
              )}
            </CardContent>
          </Card>

          {/* Instructions */}
          <Card>
            <CardHeader>
              <CardTitle>How to Verify</CardTitle>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="space-y-3">
                <div className="flex items-start gap-3">
                  <div className="w-6 h-6 bg-emerald-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                    <span className="text-emerald-600 text-sm font-bold">1</span>
                  </div>
                  <div>
                    <h4 className="font-medium">Find the QR Code</h4>
                    <p className="text-sm text-muted-foreground">
                      Look for the QR code tag on your handicraft product
                    </p>
                  </div>
                </div>
                
                <div className="flex items-start gap-3">
                  <div className="w-6 h-6 bg-emerald-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                    <span className="text-emerald-600 text-sm font-bold">2</span>
                  </div>
                  <div>
                    <h4 className="font-medium">Scan or Enter ID</h4>
                    <p className="text-sm text-muted-foreground">
                      Use our QR scanner or manually enter the product ID
                    </p>
                  </div>
                </div>
                
                <div className="flex items-start gap-3">
                  <div className="w-6 h-6 bg-emerald-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                    <span className="text-emerald-600 text-sm font-bold">3</span>
                  </div>
                  <div>
                    <h4 className="font-medium">View Verification</h4>
                    <p className="text-sm text-muted-foreground">
                      Get instant authenticity confirmation and product journey
                    </p>
                  </div>
                </div>
              </div>

              <div className="bg-blue-50 p-4 rounded-lg">
                <h4 className="font-medium text-blue-900 mb-2">Security Features</h4>
                <ul className="text-sm text-blue-800 space-y-1">
                  <li>• Blockchain-verified authenticity</li>
                  <li>• GPS-validated tracking</li>
                  <li>• Tamper-proof records</li>
                  <li>• Real-time verification</li>
                </ul>
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Product Details */}
        {productData && (
          <div className="mt-8 space-y-6">
            <div className="flex items-center gap-2 mb-4">
              <CheckCircle className="w-6 h-6 text-emerald-600" />
              <h2 className="text-2xl font-bold">Verification Successful</h2>
              <Badge className="bg-emerald-100 text-emerald-800 border-emerald-200">
                Authentic Product
              </Badge>
            </div>

            <div className="grid lg:grid-cols-2 gap-6">
              {/* Product Information */}
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Package className="w-5 h-5" />
                    Product Information
                  </CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Product ID</label>
                    <p className="font-mono">{productData.productId}</p>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Name</label>
                    <p>{productData.name}</p>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Description</label>
                    <p>{productData.description}</p>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Category</label>
                    <p>{productData.category}</p>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Materials</label>
                    <p>{productData.materials}</p>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Current Status</label>
                    <Badge variant="secondary">{productData.status}</Badge>
                  </div>
                </CardContent>
              </Card>

              {/* Artisan Information */}
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <User className="w-5 h-5" />
                    Artisan Information
                  </CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Artisan Name</label>
                    <p>{productData.artisan.name}</p>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Region</label>
                    <p>{productData.artisan.region}</p>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Specialty</label>
                    <p>{productData.artisan.specialty}</p>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Current Location</label>
                    <p className="flex items-center gap-1">
                      <MapPin className="w-4 h-4" />
                      {productData.currentLocation}
                    </p>
                  </div>
                </CardContent>
              </Card>
            </div>

            {/* Journey Timeline */}
            <Card>
              <CardHeader>
                <CardTitle>Product Journey</CardTitle>
                <CardDescription>
                  Track the complete journey of your handicraft from artisan to current location
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  {productData.journey.map((step, index) => (
                    <div key={index} className="flex items-start gap-4">
                      <div className="w-8 h-8 bg-emerald-100 rounded-full flex items-center justify-center flex-shrink-0">
                        <span className="text-emerald-600 text-sm font-bold">{index + 1}</span>
                      </div>
                      <div className="flex-1">
                        <div className="flex items-center gap-2 mb-1">
                          <MapPin className="w-4 h-4 text-muted-foreground" />
                          <h4 className="font-medium">{step.location}</h4>
                        </div>
                        <p className="text-sm text-muted-foreground">{step.handler}</p>
                        <p className="text-xs text-muted-foreground flex items-center gap-1">
                          <Calendar className="w-3 h-3" />
                          {step.timestamp}
                        </p>
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>

            {/* Blockchain Verification */}
            <Card>
              <CardHeader>
                <CardTitle>Blockchain Verification</CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="grid md:grid-cols-2 gap-4">
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Verification Status</label>
                    <div className="flex items-center gap-2 mt-1">
                      <CheckCircle className="w-5 h-5 text-emerald-600" />
                      <span className="font-medium">Verified on Blockchain</span>
                    </div>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-muted-foreground">Verification Date</label>
                    <p>{productData.authenticity.verificationDate}</p>
                  </div>
                </div>
                <div>
                  <label className="text-sm font-medium text-muted-foreground">Blockchain Hash</label>
                  <div className="flex items-center gap-2 mt-1">
                    <code className="bg-slate-100 px-2 py-1 rounded text-sm font-mono flex-1">
                      {productData.authenticity.blockchainHash}
                    </code>
                    <Button variant="outline" size="sm">
                      <ExternalLink className="w-4 h-4" />
                    </Button>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        )}
      </div>
    </div>
  )
}