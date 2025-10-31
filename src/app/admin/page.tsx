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
  Building2, 
  Plus, 
  Users, 
  Settings, 
  CreditCard,
  ArrowLeft,
  CheckCircle,
  AlertCircle,
  Edit,
  Trash2,
  Eye,
  Mail,
  Phone,
  MapPin,
  Globe,
  Palette,
  Calendar,
  Package
} from 'lucide-react'
import Link from 'next/link'

interface Organization {
  id: string
  name: string
  slug: string
  email: string
  phone?: string
  plan: string
  status: string
  userCount: number
  productCount: number
  createdAt: string
  primaryColor: string
  secondaryColor: string
  domain?: string
}

export default function AdminDashboard() {
  const [activeTab, setActiveTab] = useState('organizations')
  const [loading, setLoading] = useState(false)
  const [success, setSuccess] = useState('')
  const [selectedOrg, setSelectedOrg] = useState<Organization | null>(null)

  // Mock data for demonstration
  const organizations: Organization[] = [
    {
      id: '1',
      name: 'Kashmir Crafts Cooperative',
      slug: 'kashmir-crafts',
      email: 'admin@kashmircrafts.com',
      phone: '+91-194-1234567',
      plan: 'PROFESSIONAL',
      status: 'ACTIVE',
      userCount: 12,
      productCount: 156,
      createdAt: '2024-01-10',
      primaryColor: '#059669',
      secondaryColor: '#0891b2',
      domain: 'kashmircrafts.artisanchain.com'
    },
    {
      id: '2',
      name: 'Jammu Handicrafts Guild',
      slug: 'jammu-handicrafts',
      email: 'info@jammuguild.com',
      phone: '+91-191-9876543',
      plan: 'STARTER',
      status: 'ACTIVE',
      userCount: 5,
      productCount: 43,
      createdAt: '2024-01-15',
      primaryColor: '#dc2626',
      secondaryColor: '#f59e0b'
    },
    {
      id: '3',
      name: 'Ladakh Artisans Collective',
      slug: 'ladakh-artisans',
      email: 'contact@ladakhartisans.org',
      plan: 'FREE',
      status: 'TRIAL',
      userCount: 3,
      productCount: 18,
      createdAt: '2024-01-18',
      primaryColor: '#7c3aed',
      secondaryColor: '#ec4899'
    }
  ]

  const [orgForm, setOrgForm] = useState({
    name: '',
    slug: '',
    email: '',
    phone: '',
    plan: 'FREE',
    primaryColor: '#059669',
    secondaryColor: '#0891b2',
    domain: '',
    description: ''
  })

  const handleCreateOrg = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setSuccess('')

    try {
      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 2000))
      
      setSuccess('Organization created successfully!')
      setOrgForm({
        name: '',
        slug: '',
        email: '',
        phone: '',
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
              <h1 className="text-3xl lg:text-4xl font-bold mb-2">Admin Dashboard</h1>
              <p className="text-lg text-muted-foreground">
                Manage organizations, users, and platform settings
              </p>
            </div>
            <Button onClick={() => setSelectedOrg(null)}>
              <Plus className="w-4 h-4 mr-2" />
              New Organization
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

        {/* Platform Stats */}
        <div className="grid md:grid-cols-4 gap-4 mb-8">
          <Card>
            <CardContent className="p-4 text-center">
              <div className="text-2xl font-bold text-emerald-600">{organizations.length}</div>
              <div className="text-sm text-muted-foreground">Total Organizations</div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="p-4 text-center">
              <div className="text-2xl font-bold text-blue-600">
                {organizations.reduce((acc, org) => acc + org.userCount, 0)}
              </div>
              <div className="text-sm text-muted-foreground">Total Users</div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="p-4 text-center">
              <div className="text-2xl font-bold text-purple-600">
                {organizations.reduce((acc, org) => acc + org.productCount, 0)}
              </div>
              <div className="text-sm text-muted-foreground">Total Products</div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="p-4 text-center">
              <div className="text-2xl font-bold text-orange-600">
                {organizations.filter(org => org.status === 'ACTIVE').length}
              </div>
              <div className="text-sm text-muted-foreground">Active Organizations</div>
            </CardContent>
          </Card>
        </div>

        <Tabs value={activeTab} onValueChange={setActiveTab} className="space-y-6">
          <TabsList className="grid w-full grid-cols-4">
            <TabsTrigger value="organizations">Organizations</TabsTrigger>
            <TabsTrigger value="users">Users</TabsTrigger>
            <TabsTrigger value="billing">Billing</TabsTrigger>
            <TabsTrigger value="settings">Platform Settings</TabsTrigger>
          </TabsList>

          {/* Organizations Tab */}
          <TabsContent value="organizations" className="space-y-6">
            {!selectedOrg ? (
              <div className="grid lg:grid-cols-2 gap-8">
                {/* Organizations List */}
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                      <Building2 className="w-5 h-5" />
                      Organizations
                    </CardTitle>
                    <CardDescription>
                      Manage all organizations on the platform
                    </CardDescription>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-4">
                      {organizations.map((org) => (
                        <div key={org.id} className="border rounded-lg p-4 hover:bg-slate-50 transition-colors">
                          <div className="flex items-start justify-between">
                            <div className="flex-1">
                              <div className="flex items-center gap-2 mb-2">
                                <h3 className="font-medium">{org.name}</h3>
                                <Badge variant="outline" className={getPlanColor(org.plan)}>
                                  {org.plan}
                                </Badge>
                                <Badge variant="outline" className={getStatusColor(org.status)}>
                                  {org.status}
                                </Badge>
                              </div>
                              <div className="grid grid-cols-2 gap-2 text-sm text-muted-foreground mb-2">
                                <div className="flex items-center gap-1">
                                  <Mail className="w-3 h-3" />
                                  {org.email}
                                </div>
                                {org.phone && (
                                  <div className="flex items-center gap-1">
                                    <Phone className="w-3 h-3" />
                                    {org.phone}
                                  </div>
                                )}
                                {org.domain && (
                                  <div className="flex items-center gap-1">
                                    <Globe className="w-3 h-3" />
                                    {org.domain}
                                  </div>
                                )}
                                <div className="flex items-center gap-1">
                                  <Users className="w-3 h-3" />
                                  {org.userCount} users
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
                            </div>
                            <div className="flex gap-2">
                              <Button variant="ghost" size="sm" onClick={() => setSelectedOrg(org)}>
                                <Eye className="w-4 h-4" />
                              </Button>
                              <Button variant="ghost" size="sm">
                                <Edit className="w-4 h-4" />
                              </Button>
                              <Button variant="ghost" size="sm">
                                <Trash2 className="w-4 h-4" />
                              </Button>
                            </div>
                          </div>
                        </div>
                      ))}
                    </div>
                  </CardContent>
                </Card>

                {/* Create Organization Form */}
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                      <Plus className="w-5 h-5" />
                      Create New Organization
                    </CardTitle>
                    <CardDescription>
                      Add a new organization to the platform
                    </CardDescription>
                  </CardHeader>
                  <CardContent>
                    <form onSubmit={handleCreateOrg} className="space-y-4">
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

                      <div className="grid grid-cols-2 gap-4">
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
                      </div>

                      <div className="grid grid-cols-2 gap-4">
                        <div className="space-y-2">
                          <Label htmlFor="orgPhone">Phone</Label>
                          <Input
                            id="orgPhone"
                            value={orgForm.phone}
                            onChange={(e) => setOrgForm({...orgForm, phone: e.target.value})}
                            placeholder="+91-1234567890"
                          />
                        </div>
                        <div className="space-y-2">
                          <Label htmlFor="plan">Plan *</Label>
                          <Select value={orgForm.plan} onValueChange={(value) => setOrgForm({...orgForm, plan: value})}>
                            <SelectTrigger>
                              <SelectValue />
                            </SelectTrigger>
                            <SelectContent>
                              <SelectItem value="FREE">Free</SelectItem>
                              <SelectItem value="STARTER">Starter</SelectItem>
                              <SelectItem value="PROFESSIONAL">Professional</SelectItem>
                              <SelectItem value="ENTERPRISE">Enterprise</SelectItem>
                            </SelectContent>
                          </Select>
                        </div>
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

                      <div className="space-y-2">
                        <Label htmlFor="description">Description</Label>
                        <Textarea
                          id="description"
                          value={orgForm.description}
                          onChange={(e) => setOrgForm({...orgForm, description: e.target.value})}
                          placeholder="Brief description of the organization..."
                          rows={3}
                        />
                      </div>

                      <Button type="submit" className="w-full" disabled={loading}>
                        {loading ? 'Creating...' : 'Create Organization'}
                      </Button>
                    </form>
                  </CardContent>
                </Card>
              </div>
            ) : (
              /* Organization Details View */
              <Card>
                <CardHeader>
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-3">
                      <div className="w-12 h-12 rounded-lg flex items-center justify-center" style={{ backgroundColor: selectedOrg.primaryColor + '20' }}>
                        <Building2 className="w-6 h-6" style={{ color: selectedOrg.primaryColor }} />
                      </div>
                      <div>
                        <h2 className="text-2xl font-bold">{selectedOrg.name}</h2>
                        <p className="text-muted-foreground">{selectedOrg.slug}</p>
                      </div>
                    </div>
                    <div className="flex gap-2">
                      <Button variant="outline" onClick={() => setSelectedOrg(null)}>
                        Back to List
                      </Button>
                      <Button>
                        <Edit className="w-4 h-4 mr-2" />
                        Edit Organization
                      </Button>
                    </div>
                  </div>
                </CardHeader>
                <CardContent>
                  <div className="grid md:grid-cols-2 gap-6">
                    <div className="space-y-4">
                      <h3 className="font-medium">Organization Information</h3>
                      <div className="space-y-3">
                        <div className="flex items-center gap-2">
                          <Mail className="w-4 h-4 text-muted-foreground" />
                          <span>{selectedOrg.email}</span>
                        </div>
                        {selectedOrg.phone && (
                          <div className="flex items-center gap-2">
                            <Phone className="w-4 h-4 text-muted-foreground" />
                            <span>{selectedOrg.phone}</span>
                          </div>
                        )}
                        {selectedOrg.domain && (
                          <div className="flex items-center gap-2">
                            <Globe className="w-4 h-4 text-muted-foreground" />
                            <span>{selectedOrg.domain}</span>
                          </div>
                        )}
                        <div className="flex items-center gap-2">
                          <Calendar className="w-4 h-4 text-muted-foreground" />
                          <span>Created: {selectedOrg.createdAt}</span>
                        </div>
                      </div>
                    </div>
                    <div className="space-y-4">
                      <h3 className="font-medium">Subscription Details</h3>
                      <div className="space-y-3">
                        <div className="flex items-center gap-2">
                          <CreditCard className="w-4 h-4 text-muted-foreground" />
                          <span>Plan: </span>
                          <Badge className={getPlanColor(selectedOrg.plan)}>
                            {selectedOrg.plan}
                          </Badge>
                        </div>
                        <div className="flex items-center gap-2">
                          <CheckCircle className="w-4 h-4 text-muted-foreground" />
                          <span>Status: </span>
                          <Badge className={getStatusColor(selectedOrg.status)}>
                            {selectedOrg.status}
                          </Badge>
                        </div>
                        <div className="flex items-center gap-2">
                          <Users className="w-4 h-4 text-muted-foreground" />
                          <span>{selectedOrg.userCount} users</span>
                        </div>
                        <div className="flex items-center gap-2">
                          <Package className="w-4 h-4 text-muted-foreground" />
                          <span>{selectedOrg.productCount} products</span>
                        </div>
                      </div>
                    </div>
                  </div>
                </CardContent>
              </Card>
            )}
          </TabsContent>

          {/* Users Tab */}
          <TabsContent value="users" className="space-y-6">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Users className="w-5 h-5" />
                  Platform Users
                </CardTitle>
                <CardDescription>
                  Manage all users across organizations
                </CardDescription>
              </CardHeader>
              <CardContent>
                <p className="text-muted-foreground">User management interface coming soon...</p>
              </CardContent>
            </Card>
          </TabsContent>

          {/* Billing Tab */}
          <TabsContent value="billing" className="space-y-6">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <CreditCard className="w-5 h-5" />
                  Billing & Subscriptions
                </CardTitle>
                <CardDescription>
                  Manage billing and subscription plans
                </CardDescription>
              </CardHeader>
              <CardContent>
                <p className="text-muted-foreground">Billing management interface coming soon...</p>
              </CardContent>
            </Card>
          </TabsContent>

          {/* Settings Tab */}
          <TabsContent value="settings" className="space-y-6">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Settings className="w-5 h-5" />
                  Platform Settings
                </CardTitle>
                <CardDescription>
                  Configure platform-wide settings
                </CardDescription>
              </CardHeader>
              <CardContent>
                <p className="text-muted-foreground">Platform settings interface coming soon...</p>
              </CardContent>
            </Card>
          </TabsContent>
        </Tabs>
      </div>
    </div>
  )
}