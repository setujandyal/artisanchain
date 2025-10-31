'use client'

import { useState } from 'react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Textarea } from '@/components/ui/textarea'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { Badge } from '@/components/ui/badge'
import { Alert, AlertDescription } from '@/components/ui/alert'
import { 
  Building2, 
  Plus, 
  Users, 
  Package, 
  ArrowLeft,
  CheckCircle,
  Search,
  Filter,
  Eye,
  Edit,
  Trash2,
  Mail,
  Phone,
  MapPin,
  Globe,
  Palette,
  Star,
  TrendingUp
} from 'lucide-react'
import Link from 'next/link'

interface Organization {
  id: string
  name: string
  slug: string
  description?: string
  logo?: string
  primaryColor: string
  secondaryColor: string
  domain?: string
  email: string
  phone?: string
  address?: string
  plan: string
  status: string
  userCount: number
  productCount: number
  rating: number
  createdAt: string
}

export default function OrganizationsPage() {
  const [searchQuery, setSearchQuery] = useState('')
  const [filterPlan, setFilterPlan] = useState('all')
  const [showCreateForm, setShowCreateForm] = useState(false)
  const [loading, setLoading] = useState(false)
  const [success, setSuccess] = useState('')

  // Mock data for demonstration
  const organizations: Organization[] = [
    {
      id: '1',
      name: 'Kashmir Crafts Cooperative',
      slug: 'kashmir-crafts',
      description: 'A collective of traditional Kashmiri artisans preserving centuries-old craftsmanship',
      logo: '/logos/kashmir-crafts.png',
      primaryColor: '#059669',
      secondaryColor: '#0891b2',
      domain: 'kashmir-crafts.artisanchain.com',
      email: 'admin@kashmircrafts.com',
      phone: '+91-194-1234567',
      address: 'Srinagar, Jammu & Kashmir',
      plan: 'PROFESSIONAL',
      status: 'ACTIVE',
      userCount: 12,
      productCount: 156,
      rating: 4.8,
      createdAt: '2024-01-10'
    },
    {
      id: '2',
      name: 'Jammu Handicrafts Guild',
      slug: 'jammu-handicrafts',
      description: 'Promoting traditional Jammu handicrafts and supporting local artisans',
      logo: '/logos/jammu-guild.png',
      primaryColor: '#dc2626',
      secondaryColor: '#f59e0b',
      email: 'info@jammuguild.com',
      phone: '+91-191-9876543',
      address: 'Jammu, Jammu & Kashmir',
      plan: 'STARTER',
      status: 'ACTIVE',
      userCount: 5,
      productCount: 43,
      rating: 4.5,
      createdAt: '2024-01-15'
    },
    {
      id: '3',
      name: 'Ladakh Artisans Collective',
      slug: 'ladakh-artisans',
      description: 'Preserving Ladakhi traditional arts and crafts',
      logo: '/logos/ladakh-collective.png',
      primaryColor: '#7c3aed',
      secondaryColor: '#ec4899',
      email: 'contact@ladakhartisans.org',
      address: 'Leh, Ladakh',
      plan: 'FREE',
      status: 'TRIAL',
      userCount: 3,
      productCount: 18,
      rating: 4.2,
      createdAt: '2024-01-18'
    },
    {
      id: '4',
      name: 'Himalayan Crafts Emporium',
      slug: 'himalayan-crafts',
      description: 'Premium handicrafts from the Himalayan region',
      logo: '/logos/himalayan-emporium.png',
      primaryColor: '#ea580c',
      secondaryColor: '#84cc16',
      email: 'hello@himalayancrafts.com',
      phone: '+91-11-2345678',
      address: 'New Delhi',
      plan: 'ENTERPRISE',
      status: 'ACTIVE',
      userCount: 25,
      productCount: 342,
      rating: 4.9,
      createdAt: '2023-12-01'
    }
  ]

  const [orgForm, setOrgForm] = useState({
    name: '',
    slug: '',
    email: '',
    phone: '',
    address: '',
    plan: 'FREE',
    primaryColor: '#059669',
    secondaryColor: '#0891b2',
    domain: '',
    description: ''
  })

  const filteredOrgs = organizations.filter(org => {
    const matchesSearch = org.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
                         org.description?.toLowerCase().includes(searchQuery.toLowerCase())
    const matchesPlan = filterPlan === 'all' || org.plan === filterPlan
    return matchesSearch && matchesPlan
  })

  const handleCreateOrg = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setSuccess('')

    try {
      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 2000))
      
      setSuccess('Organization created successfully! You can now access it via your custom subdomain.')
      setShowCreateForm(false)
      setOrgForm({
        name: '',
        slug: '',
        email: '',
        phone: '',
        address: '',
        plan: 'FREE',
        primaryColor: '#059669',
        secondaryColor: '#0891b2',
        domain: '',
        description: ''
      })
    } catch (error) {
      console.error('Failed to create organization:', error)
    } finally {
      setLoading(false)
    }
  }

  const getPlanColor = (plan: string) => {
    switch (plan) {
      case 'FREE': return 'bg-gray-100 text-gray-800 border-gray-200'
      case 'STARTER': return 'bg-blue-100 text-blue-800 border-blue-200'
      case 'PROFESSIONAL': return 'bg-purple-100 text-purple-800 border-purple-200'
      case 'ENTERPRISE': return 'bg-emerald-100 text-emerald-800 border-emerald-200'
      default: return 'bg-gray-100 text-gray-800 border-gray-200'
    }
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'ACTIVE': return 'bg-emerald-100 text-emerald-800 border-emerald-200'
      case 'TRIAL': return 'bg-orange-100 text-orange-800 border-orange-200'
      case 'SUSPENDED': return 'bg-red-100 text-red-800 border-red-200'
      case 'INACTIVE': return 'bg-slate-100 text-slate-800 border-slate-200'
      default: return 'bg-gray-100 text-gray-800 border-gray-200'
    }
  }

  const handleAccessOrganization = (org: Organization) => {
    // Store organization in localStorage for demo
    localStorage.setItem('currentOrganization', JSON.stringify(org))
    
    // Redirect to organization's subdomain (in real app)
    if (org.domain) {
      window.open(`http://${org.domain}`, '_blank')
    } else {
      window.open(`http://${org.slug}.localhost:3000`, '_blank')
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
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl lg:text-4xl font-bold mb-2">ArtisanChain Organizations</h1>
              <p className="text-lg text-muted-foreground">
                Discover and join handicraft organizations using blockchain technology
              </p>
            </div>
            <Button onClick={() => setShowCreateForm(true)}>
              <Plus className="w-4 h-4 mr-2" />
              Create Organization
            </Button>
          </div>
        </div>

        {/* Success Message */}
        {success && (
          <Alert className="mb-6 border-emerald-200 bg-emerald-50">
            <CheckCircle className="h-4 w-4 text-emerald-600" />
            <AlertDescription className="text-emerald-800">{success}</AlertDescription>
          </Alert>
        )}

        {/* Search and Filter */}
        <Card className="mb-8">
          <CardContent className="p-6">
            <div className="flex flex-col md:flex-row gap-4">
              <div className="flex-1 relative">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-muted-foreground w-4 h-4" />
                <Input
                  placeholder="Search organizations..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  className="pl-10"
                />
              </div>
              <div className="flex gap-2">
                <Select value={filterPlan} onValueChange={setFilterPlan}>
                  <SelectTrigger className="w-40">
                    <Filter className="w-4 h-4 mr-2" />
                    <SelectValue />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="all">All Plans</SelectItem>
                    <SelectItem value="FREE">Free</SelectItem>
                    <SelectItem value="STARTER">Starter</SelectItem>
                    <SelectItem value="PROFESSIONAL">Professional</SelectItem>
                    <SelectItem value="ENTERPRISE">Enterprise</SelectItem>
                  </SelectContent>
                </Select>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Organizations Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
          {filteredOrgs.map((org) => (
            <Card key={org.id} className="hover:shadow-lg transition-shadow">
              <CardHeader>
                <div className="flex items-start justify-between">
                  <div className="flex items-center gap-3">
                    <div 
                      className="w-12 h-12 rounded-lg flex items-center justify-center"
                      style={{ backgroundColor: org.primaryColor + '20' }}
                    >
                      {org.logo ? (
                        <img src={org.logo} alt={org.name} className="w-8 h-8 rounded" />
                      ) : (
                        <Building2 className="w-6 h-6" style={{ color: org.primaryColor }} />
                      )}
                    </div>
                    <div>
                      <h3 className="font-semibold">{org.name}</h3>
                      <p className="text-sm text-muted-foreground">{org.slug}</p>
                    </div>
                  </div>
                  <div className="flex gap-1">
                    <Badge variant="outline" className={getPlanColor(org.plan)}>
                      {org.plan}
                    </Badge>
                  </div>
                </div>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  {org.description && (
                    <p className="text-sm text-muted-foreground line-clamp-2">
                      {org.description}
                    </p>
                  )}
                  
                  <div className="flex items-center gap-4 text-sm text-muted-foreground">
                    <div className="flex items-center gap-1">
                      <Users className="w-4 h-4" />
                      <span>{org.userCount}</span>
                    </div>
                    <div className="flex items-center gap-1">
                      <Package className="w-4 h-4" />
                      <span>{org.productCount}</span>
                    </div>
                    <div className="flex items-center gap-1">
                      <Star className="w-4 h-4 text-yellow-500" />
                      <span>{org.rating}</span>
                    </div>
                  </div>

                  <div className="flex items-center gap-2">
                    <div 
                      className="w-4 h-4 rounded" 
                      style={{ backgroundColor: org.primaryColor }}
                    ></div>
                    <div 
                      className="w-4 h-4 rounded" 
                      style={{ backgroundColor: org.secondaryColor }}
                    ></div>
                    <span className="text-xs text-muted-foreground">Brand Colors</span>
                  </div>

                  {org.domain && (
                    <div className="flex items-center gap-1 text-xs text-muted-foreground">
                      <Globe className="w-3 h-3" />
                      <span>{org.domain}</span>
                    </div>
                  )}

                  <div className="flex gap-2 pt-2">
                    <Button 
                      size="sm" 
                      className="flex-1"
                      onClick={() => handleAccessOrganization(org)}
                    >
                      Access Organization
                    </Button>
                    <Button variant="outline" size="sm">
                      <Eye className="w-4 h-4" />
                    </Button>
                  </div>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>

        {/* Create Organization Modal */}
        {showCreateForm && (
          <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
            <Card className="w-full max-w-2xl max-h-[90vh] overflow-y-auto">
              <CardHeader>
                <div className="flex items-center justify-between">
                  <CardTitle>Create New Organization</CardTitle>
                  <Button variant="ghost" onClick={() => setShowCreateForm(false)}>
                    ×
                  </Button>
                </div>
                <CardDescription>
                  Set up your organization to start using ArtisanChain
                </CardDescription>
              </CardHeader>
              <CardContent>
                <form onSubmit={handleCreateOrg} className="space-y-4">
                  <div className="grid grid-cols-2 gap-4">
                    <div className="space-y-2">
                      <Label htmlFor="orgName">Organization Name *</Label>
                      <Input
                        id="orgName"
                        value={orgForm.name}
                        onChange={(e) => setOrgForm({...orgForm, name: e.target.value})}
                        placeholder="e.g., Kashmir Crafts Cooperative"
                        required
                      />
                    </div>
                    <div className="space-y-2">
                      <Label htmlFor="slug">Slug *</Label>
                      <Input
                        id="slug"
                        value={orgForm.slug}
                        onChange={(e) => setOrgForm({...orgForm, slug: e.target.value.toLowerCase().replace(/\s+/g, '-')})}
                        placeholder="kashmir-crafts"
                        required
                      />
                    </div>
                  </div>

                  <div className="space-y-2">
                    <Label htmlFor="description">Description</Label>
                    <Textarea
                      id="description"
                      value={orgForm.description}
                      onChange={(e) => setOrgForm({...orgForm, description: e.target.value})}
                      placeholder="Describe your organization..."
                      rows={3}
                    />
                  </div>

                  <div className="grid grid-cols-2 gap-4">
                    <div className="space-y-2">
                      <Label htmlFor="orgEmail">Email *</Label>
                      <Input
                        id="orgEmail"
                        type="email"
                        value={orgForm.email}
                        onChange={(e) => setOrgForm({...orgForm, email: e.target.value})}
                        placeholder="admin@organization.com"
                        required
                      />
                    </div>
                    <div className="space-y-2">
                      <Label htmlFor="orgPhone">Phone</Label>
                      <Input
                        id="orgPhone"
                        value={orgForm.phone}
                        onChange={(e) => setOrgForm({...orgForm, phone: e.target.value})}
                        placeholder="+91-1234567890"
                      />
                    </div>
                  </div>

                  <div className="space-y-2">
                    <Label htmlFor="address">Address</Label>
                    <Input
                      id="address"
                      value={orgForm.address}
                      onChange={(e) => setOrgForm({...orgForm, address: e.target.value})}
                      placeholder="City, Country"
                    />
                  </div>

                  <div className="grid grid-cols-2 gap-4">
                    <div className="space-y-2">
                      <Label htmlFor="plan">Plan *</Label>
                      <Select value={orgForm.plan} onValueChange={(value) => setOrgForm({...orgForm, plan: value})}>
                        <SelectTrigger>
                          <SelectValue />
                        </SelectTrigger>
                        <SelectContent>
                          <SelectItem value="FREE">Free - 5 users, 50 products</SelectItem>
                          <SelectItem value="STARTER">Starter - 15 users, 200 products</SelectItem>
                          <SelectItem value="PROFESSIONAL">Professional - 50 users, 1000 products</SelectItem>
                          <SelectItem value="ENTERPRISE">Enterprise - Unlimited</SelectItem>
                        </SelectContent>
                      </Select>
                    </div>
                    <div className="space-y-2">
                      <Label htmlFor="domain">Custom Domain (Optional)</Label>
                      <Input
                        id="domain"
                        value={orgForm.domain}
                        onChange={(e) => setOrgForm({...orgForm, domain: e.target.value})}
                        placeholder="organization.artisanchain.com"
                      />
                    </div>
                  </div>

                  <div className="space-y-2">
                    <Label>Brand Colors</Label>
                    <div className="grid grid-cols-2 gap-4">
                      <div>
                        <Label htmlFor="primaryColor" className="text-sm">Primary Color</Label>
                        <div className="flex gap-2">
                          <Input
                            id="primaryColor"
                            type="color"
                            value={orgForm.primaryColor}
                            onChange={(e) => setOrgForm({...orgForm, primaryColor: e.target.value})}
                            className="w-16 h-10"
                          />
                          <Input
                            value={orgForm.primaryColor}
                            onChange={(e) => setOrgForm({...orgForm, primaryColor: e.target.value})}
                            placeholder="#059669"
                          />
                        </div>
                      </div>
                      <div>
                        <Label htmlFor="secondaryColor" className="text-sm">Secondary Color</Label>
                        <div className="flex gap-2">
                          <Input
                            id="secondaryColor"
                            type="color"
                            value={orgForm.secondaryColor}
                            onChange={(e) => setOrgForm({...orgForm, secondaryColor: e.target.value})}
                            className="w-16 h-10"
                          />
                          <Input
                            value={orgForm.secondaryColor}
                            onChange={(e) => setOrgForm({...orgForm, secondaryColor: e.target.value})}
                            placeholder="#0891b2"
                          />
                        </div>
                      </div>
                    </div>
                  </div>

                  <div className="flex gap-3">
                    <Button type="submit" className="flex-1" disabled={loading}>
                      {loading ? 'Creating...' : 'Create Organization'}
                    </Button>
                    <Button type="button" variant="outline" onClick={() => setShowCreateForm(false)}>
                      Cancel
                    </Button>
                  </div>
                </form>
              </CardContent>
            </Card>
          </div>
        )}
      </div>
    </div>
  )
}