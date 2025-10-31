'use client'

import { useState } from 'react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Textarea } from '@/components/ui/textarea'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { Badge } from '@/components/ui/badge'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { Alert, AlertDescription } from '@/components/ui/alert'
import { 
  Plus, 
  Package, 
  User, 
  MapPin, 
  ArrowLeft,
  CheckCircle,
  Upload,
  Camera,
  QrCode
} from 'lucide-react'
import Link from 'next/link'

export default function ArtisanDashboard() {
  const [activeTab, setActiveTab] = useState('register')
  const [loading, setLoading] = useState(false)
  const [success, setSuccess] = useState('')
  const [productRegistered, setProductRegistered] = useState(false)

  // Form states
  const [productForm, setProductForm] = useState({
    name: '',
    description: '',
    category: '',
    materials: '',
    price: '',
    images: ''
  })

  const [artisanForm, setArtisanForm] = useState({
    name: '',
    email: '',
    phone: '',
    region: '',
    specialty: '',
    experience: ''
  })

  const handleProductRegister = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setSuccess('')

    try {
      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 2000))
      
      setSuccess('Product successfully registered on blockchain!')
      setProductRegistered(true)
      
      // Reset form
      setProductForm({
        name: '',
        description: '',
        category: '',
        materials: '',
        price: '',
        images: ''
      })
    } catch (error) {
      console.error('Registration failed:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleArtisanRegister = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setSuccess('')

    try {
      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 2000))
      
      setSuccess('Artisan profile successfully created!')
      setActiveTab('products')
    } catch (error) {
      console.error('Registration failed:', error)
    } finally {
      setLoading(false)
    }
  }

  // Mock data for demonstration
  const myProducts = [
    {
      id: 'AK-2024-PSHM-001',
      name: 'Kashmir Pashmina Shawl',
      category: 'Textiles',
      status: 'In Transit',
      price: '₹15,000',
      created: '2024-01-15',
      transactions: 3
    },
    {
      id: 'AK-2024-WOOD-023',
      name: 'Walnut Wood Jewelry Box',
      category: 'Woodwork',
      status: 'Quality Check',
      price: '₹8,500',
      created: '2024-01-14',
      transactions: 2
    }
  ]

  const categories = [
    'Textiles',
    'Woodwork',
    'Paper Mache',
    'Metalwork',
    'Pottery',
    'Jewelry',
    'Carpets',
    'Other'
  ]

  const regions = [
    'Srinagar',
    'Jammu',
    'Anantnag',
    'Baramulla',
    'Kupwara',
    'Pulwama',
    'Shopian',
    'Kulgam',
    'Doda',
    'Kathua',
    'Udhampur',
    'Reasi',
    'Ramban',
    'Kishtwar',
    'Poonch',
    'Rajouri'
  ]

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
            <h1 className="text-3xl lg:text-4xl font-bold mb-4">Artisan Dashboard</h1>
            <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
              Register your handicrafts on the blockchain and track their journey to customers
            </p>
          </div>
        </div>

        {/* Success Message */}
        {success && (
          <Alert className="mb-6 border-emerald-200 bg-emerald-50">
            <CheckCircle className="h-4 w-4 text-emerald-600" />
            <AlertDescription className="text-emerald-800">{success}</AlertDescription>
          </Alert>
        )}

        <Tabs value={activeTab} onValueChange={setActiveTab} className="space-y-6">
          <TabsList className="grid w-full grid-cols-3">
            <TabsTrigger value="register">Register Product</TabsTrigger>
            <TabsTrigger value="products">My Products</TabsTrigger>
            <TabsTrigger value="profile">Artisan Profile</TabsTrigger>
          </TabsList>

          {/* Register Product Tab */}
          <TabsContent value="register" className="space-y-6">
            <div className="grid lg:grid-cols-2 gap-8">
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Plus className="w-5 h-5" />
                    Register New Product
                  </CardTitle>
                  <CardDescription>
                    Add your handicraft to the blockchain for authenticity tracking
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <form onSubmit={handleProductRegister} className="space-y-4">
                    <div className="space-y-2">
                      <Label htmlFor="name">Product Name *</Label>
                      <Input
                        id="name"
                        value={productForm.name}
                        onChange={(e) => setProductForm({...productForm, name: e.target.value})}
                        placeholder="e.g., Kashmir Pashmina Shawl"
                        required
                      />
                    </div>

                    <div className="space-y-2">
                      <Label htmlFor="description">Description *</Label>
                      <Textarea
                        id="description"
                        value={productForm.description}
                        onChange={(e) => setProductForm({...productForm, description: e.target.value})}
                        placeholder="Describe your handicraft, its unique features, craftsmanship..."
                        rows={3}
                        required
                      />
                    </div>

                    <div className="grid grid-cols-2 gap-4">
                      <div className="space-y-2">
                        <Label htmlFor="category">Category *</Label>
                        <Select value={productForm.category} onValueChange={(value) => setProductForm({...productForm, category: value})}>
                          <SelectTrigger>
                            <SelectValue placeholder="Select category" />
                          </SelectTrigger>
                          <SelectContent>
                            {categories.map((cat) => (
                              <SelectItem key={cat} value={cat}>{cat}</SelectItem>
                            ))}
                          </SelectContent>
                        </Select>
                      </div>

                      <div className="space-y-2">
                        <Label htmlFor="price">Price (₹) *</Label>
                        <Input
                          id="price"
                          type="number"
                          value={productForm.price}
                          onChange={(e) => setProductForm({...productForm, price: e.target.value})}
                          placeholder="15000"
                          required
                        />
                      </div>
                    </div>

                    <div className="space-y-2">
                      <Label htmlFor="materials">Materials *</Label>
                      <Input
                        id="materials"
                        value={productForm.materials}
                        onChange={(e) => setProductForm({...productForm, materials: e.target.value})}
                        placeholder="e.g., 100% Pashmina Wool, Silk threads"
                        required
                      />
                    </div>

                    <div className="space-y-2">
                      <Label htmlFor="images">Product Images</Label>
                      <div className="border-2 border-dashed border-slate-300 rounded-lg p-6 text-center">
                        <Camera className="w-8 h-8 mx-auto mb-2 text-slate-400" />
                        <p className="text-sm text-slate-600 mb-2">
                          Upload product images
                        </p>
                        <Button type="button" variant="outline" size="sm">
                          <Upload className="w-4 h-4 mr-2" />
                          Choose Files
                        </Button>
                      </div>
                    </div>

                    <Button type="submit" className="w-full" disabled={loading}>
                      {loading ? 'Registering...' : 'Register Product'}
                    </Button>
                  </form>
                </CardContent>
              </Card>

              {/* Information Panel */}
              <div className="space-y-6">
                <Card>
                  <CardHeader>
                    <CardTitle>How It Works</CardTitle>
                  </CardHeader>
                  <CardContent className="space-y-4">
                    <div className="flex items-start gap-3">
                      <div className="w-6 h-6 bg-emerald-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                        <span className="text-emerald-600 text-sm font-bold">1</span>
                      </div>
                      <div>
                        <h4 className="font-medium">Product Details</h4>
                        <p className="text-sm text-muted-foreground">
                          Fill in complete information about your handicraft
                        </p>
                      </div>
                    </div>
                    
                    <div className="flex items-start gap-3">
                      <div className="w-6 h-6 bg-emerald-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                        <span className="text-emerald-600 text-sm font-bold">2</span>
                      </div>
                      <div>
                        <h4 className="font-medium">Blockchain Registration</h4>
                        <p className="text-sm text-muted-foreground">
                          Your product gets a unique digital identity on the blockchain
                        </p>
                      </div>
                    </div>
                    
                    <div className="flex items-start gap-3">
                      <div className="w-6 h-6 bg-emerald-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                        <span className="text-emerald-600 text-sm font-bold">3</span>
                      </div>
                      <div>
                        <h4 className="font-medium">QR Code Generation</h4>
                        <p className="text-sm text-muted-foreground">
                          Receive a QR code tag for your product
                        </p>
                      </div>
                    </div>
                    
                    <div className="flex items-start gap-3">
                      <div className="w-6 h-6 bg-emerald-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                        <span className="text-emerald-600 text-sm font-bold">4</span>
                      </div>
                      <div>
                        <h4 className="font-medium">Start Tracking</h4>
                        <p className="text-sm text-muted-foreground">
                          Monitor your product's journey through the supply chain
                        </p>
                      </div>
                    </div>
                  </CardContent>
                </Card>

                <Card>
                  <CardHeader>
                    <CardTitle>Benefits</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <ul className="space-y-2 text-sm">
                      <li className="flex items-center gap-2">
                        <CheckCircle className="w-4 h-4 text-emerald-600" />
                        <span>Authenticity verification</span>
                      </li>
                      <li className="flex items-center gap-2">
                        <CheckCircle className="w-4 h-4 text-emerald-600" />
                        <span>Increased customer trust</span>
                      </li>
                      <li className="flex items-center gap-2">
                        <CheckCircle className="w-4 h-4 text-emerald-600" />
                        <span>Fair price recognition</span>
                      </li>
                      <li className="flex items-center gap-2">
                        <CheckCircle className="w-4 h-4 text-emerald-600" />
                        <span>Supply chain transparency</span>
                      </li>
                      <li className="flex items-center gap-2">
                        <CheckCircle className="w-4 h-4 text-emerald-600" />
                        <span>Global market access</span>
                      </li>
                    </ul>
                  </CardContent>
                </Card>
              </div>
            </div>
          </TabsContent>

          {/* My Products Tab */}
          <TabsContent value="products" className="space-y-6">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Package className="w-5 h-5" />
                  My Registered Products
                </CardTitle>
                <CardDescription>
                  Track all your handicrafts registered on the blockchain
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  {myProducts.map((product) => (
                    <div key={product.id} className="border rounded-lg p-4 hover:bg-slate-50 transition-colors">
                      <div className="flex items-start justify-between">
                        <div className="flex-1">
                          <div className="flex items-center gap-3 mb-2">
                            <h3 className="font-medium">{product.name}</h3>
                            <Badge variant="outline">{product.category}</Badge>
                            <Badge 
                              variant={
                                product.status === 'Available' ? 'default' : 
                                product.status === 'In Transit' ? 'secondary' : 'outline'
                              }
                            >
                              {product.status}
                            </Badge>
                          </div>
                          <div className="grid md:grid-cols-4 gap-4 text-sm">
                            <div>
                              <span className="text-muted-foreground">Product ID: </span>
                              <span className="font-mono">{product.id}</span>
                            </div>
                            <div>
                              <span className="text-muted-foreground">Price: </span>
                              <span className="font-medium">{product.price}</span>
                            </div>
                            <div>
                              <span className="text-muted-foreground">Created: </span>
                              <span>{product.created}</span>
                            </div>
                            <div>
                              <span className="text-muted-foreground">Transactions: </span>
                              <span>{product.transactions}</span>
                            </div>
                          </div>
                        </div>
                        <div className="flex gap-2">
                          <Button variant="outline" size="sm">
                            <QrCode className="w-4 h-4 mr-2" />
                            QR Code
                          </Button>
                          <Button variant="outline" size="sm">
                            View Details
                          </Button>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          {/* Artisan Profile Tab */}
          <TabsContent value="profile" className="space-y-6">
            <div className="grid lg:grid-cols-2 gap-8">
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <User className="w-5 h-5" />
                    Artisan Profile
                  </CardTitle>
                  <CardDescription>
                    Update your artisan information and expertise
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <form onSubmit={handleArtisanRegister} className="space-y-4">
                    <div className="grid grid-cols-2 gap-4">
                      <div className="space-y-2">
                        <Label htmlFor="artisanName">Full Name *</Label>
                        <Input
                          id="artisanName"
                          value={artisanForm.name}
                          onChange={(e) => setArtisanForm({...artisanForm, name: e.target.value})}
                          placeholder="Your name"
                          required
                        />
                      </div>
                      <div className="space-y-2">
                        <Label htmlFor="email">Email *</Label>
                        <Input
                          id="email"
                          type="email"
                          value={artisanForm.email}
                          onChange={(e) => setArtisanForm({...artisanForm, email: e.target.value})}
                          placeholder="your@email.com"
                          required
                        />
                      </div>
                    </div>

                    <div className="space-y-2">
                      <Label htmlFor="phone">Phone Number</Label>
                      <Input
                        id="phone"
                        value={artisanForm.phone}
                        onChange={(e) => setArtisanForm({...artisanForm, phone: e.target.value})}
                        placeholder="+91 9876543210"
                      />
                    </div>

                    <div className="grid grid-cols-2 gap-4">
                      <div className="space-y-2">
                        <Label htmlFor="region">Region *</Label>
                        <Select value={artisanForm.region} onValueChange={(value) => setArtisanForm({...artisanForm, region: value})}>
                          <SelectTrigger>
                            <SelectValue placeholder="Select region" />
                          </SelectTrigger>
                          <SelectContent>
                            {regions.map((region) => (
                              <SelectItem key={region} value={region}>{region}</SelectItem>
                            ))}
                          </SelectContent>
                        </Select>
                      </div>
                      <div className="space-y-2">
                        <Label htmlFor="specialty">Specialty *</Label>
                        <Input
                          id="specialty"
                          value={artisanForm.specialty}
                          onChange={(e) => setArtisanForm({...artisanForm, specialty: e.target.value})}
                          placeholder="e.g., Pashmina Weaving"
                          required
                        />
                      </div>
                    </div>

                    <div className="space-y-2">
                      <Label htmlFor="experience">Experience (years)</Label>
                      <Input
                        id="experience"
                        type="number"
                        value={artisanForm.experience}
                        onChange={(e) => setArtisanForm({...artisanForm, experience: e.target.value})}
                        placeholder="15"
                      />
                    </div>

                    <Button type="submit" className="w-full" disabled={loading}>
                      {loading ? 'Saving...' : 'Save Profile'}
                    </Button>
                  </form>
                </CardContent>
              </Card>

              {/* Profile Information */}
              <Card>
                <CardHeader>
                  <CardTitle>Why Complete Your Profile?</CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                  <div className="bg-blue-50 p-4 rounded-lg">
                    <h4 className="font-medium text-blue-900 mb-2">Build Trust with Customers</h4>
                    <p className="text-sm text-blue-800">
                      A complete profile helps customers connect with you and understand your craftsmanship
                    </p>
                  </div>
                  
                  <div className="space-y-3">
                    <div className="flex items-center gap-3">
                      <MapPin className="w-5 h-5 text-muted-foreground" />
                      <div>
                        <h4 className="font-medium">Location Verification</h4>
                        <p className="text-sm text-muted-foreground">
                          Verified regions build authenticity
                        </p>
                      </div>
                    </div>
                    
                    <div className="flex items-center gap-3">
                      <User className="w-5 h-5 text-muted-foreground" />
                      <div>
                        <h4 className="font-medium">Artisan Recognition</h4>
                        <p className="text-sm text-muted-foreground">
                          Get recognized for your unique skills
                        </p>
                      </div>
                    </div>
                    
                    <div className="flex items-center gap-3">
                      <Package className="w-5 h-5 text-muted-foreground" />
                      <div>
                        <h4 className="font-medium">Product Authentication</h4>
                        <p className="text-sm text-muted-foreground">
                          Link your identity to your creations
                        </p>
                      </div>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </div>
          </TabsContent>
        </Tabs>
      </div>
    </div>
  )
}