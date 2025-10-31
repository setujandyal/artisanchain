'use client'

import { useState } from 'react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Badge } from '@/components/ui/badge'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { 
  Search, 
  Package, 
  User, 
  MapPin, 
  Clock,
  ArrowLeft,
  ExternalLink,
  Activity,
  Hash,
  CheckCircle
} from 'lucide-react'
import Link from 'next/link'

interface BlockData {
  blockNumber: number
  hash: string
  timestamp: string
  transactionCount: number
  validator: string
}

interface TransactionData {
  hash: string
  blockNumber: number
  timestamp: string
  from: string
  to: string
  productId: string
  type: string
}

interface ProductData {
  productId: string
  name: string
  category: string
  currentOwner: string
  currentLocation: string
  status: string
  createdAt: string
  transactionCount: number
}

export default function ExplorerPage() {
  const [searchQuery, setSearchQuery] = useState('')
  const [activeTab, setActiveTab] = useState('blocks')

  // Mock data for demonstration
  const recentBlocks: BlockData[] = [
    {
      blockNumber: 15423,
      hash: "0x7f8a9b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0",
      timestamp: "2024-01-18 14:32:15",
      transactionCount: 12,
      validator: "ArtisanChain Validator 1"
    },
    {
      blockNumber: 15422,
      hash: "0x8a9b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f07f",
      timestamp: "2024-01-18 14:28:42",
      transactionCount: 8,
      validator: "ArtisanChain Validator 2"
    },
    {
      blockNumber: 15421,
      hash: "0x9b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f07f8a",
      timestamp: "2024-01-18 14:25:18",
      transactionCount: 15,
      validator: "ArtisanChain Validator 1"
    }
  ]

  const recentTransactions: TransactionData[] = [
    {
      hash: "0x1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1",
      blockNumber: 15423,
      timestamp: "2024-01-18 14:32:15",
      from: "Artisan Workshop",
      to: "Regional Distribution",
      productId: "AK-2024-PSHM-001",
      type: "Transfer"
    },
    {
      hash: "0x2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2",
      blockNumber: 15423,
      timestamp: "2024-01-18 14:31:22",
      from: "Artisan Workshop",
      to: "Quality Control",
      productId: "AK-2024-WOOD-023",
      type: "Verification"
    },
    {
      hash: "0x3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3",
      blockNumber: 15422,
      timestamp: "2024-01-18 14:28:42",
      from: "Regional Distribution",
      to: "Main Hub",
      productId: "AK-2024-TEXT-045",
      type: "Transfer"
    }
  ]

  const trackedProducts: ProductData[] = [
    {
      productId: "AK-2024-PSHM-001",
      name: "Kashmir Pashmina Shawl",
      category: "Textiles",
      currentOwner: "Regional Distribution Center",
      currentLocation: "Jammu, Jammu & Kashmir",
      status: "In Transit",
      createdAt: "2024-01-15 10:30:00",
      transactionCount: 3
    },
    {
      productId: "AK-2024-WOOD-023",
      name: "Walnut Wood Box",
      category: "Woodwork",
      currentOwner: "Quality Control",
      currentLocation: "Srinagar, Jammu & Kashmir",
      status: "Quality Check",
      createdAt: "2024-01-14 09:15:00",
      transactionCount: 2
    },
    {
      productId: "AK-2024-TEXT-045",
      name: "Embroidered Suit",
      category: "Textiles",
      currentOwner: "Main Hub",
      currentLocation: "New Delhi, India",
      status: "Available",
      createdAt: "2024-01-13 16:45:00",
      transactionCount: 4
    }
  ]

  const handleSearch = () => {
    if (!searchQuery.trim()) return
    
    // Determine search type and redirect accordingly
    if (searchQuery.startsWith('0x')) {
      // It's a hash - could be block or transaction
      console.log('Searching for hash:', searchQuery)
    } else if (searchQuery.startsWith('AK-')) {
      // It's a product ID
      console.log('Searching for product:', searchQuery)
    } else if (/^\d+$/.test(searchQuery)) {
      // It's a block number
      console.log('Searching for block:', searchQuery)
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
            <h1 className="text-3xl lg:text-4xl font-bold mb-4">Blockchain Explorer</h1>
            <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
              Explore the ArtisanChain blockchain - track products, verify transactions, and monitor the supply chain
            </p>
          </div>
        </div>

        {/* Search Bar */}
        <Card className="mb-8">
          <CardContent className="p-6">
            <div className="flex gap-3">
              <div className="flex-1 relative">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-muted-foreground w-4 h-4" />
                <Input
                  placeholder="Search by block number, transaction hash, or product ID..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  className="pl-10"
                  onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
                />
              </div>
              <Button onClick={handleSearch}>
                <Search className="w-4 h-4 mr-2" />
                Search
              </Button>
            </div>
            <div className="flex gap-2 mt-3">
              <Badge variant="outline" className="text-xs">
                Block: 15423
              </Badge>
              <Badge variant="outline" className="text-xs">
                Latest: 0x7f8a...e9f0
              </Badge>
              <Badge variant="outline" className="text-xs">
                Product: AK-2024-PSHM-001
              </Badge>
            </div>
          </CardContent>
        </Card>

        {/* Network Stats */}
        <div className="grid md:grid-cols-4 gap-4 mb-8">
          <Card>
            <CardContent className="p-4 text-center">
              <div className="text-2xl font-bold text-emerald-600">15,423</div>
              <div className="text-sm text-muted-foreground">Total Blocks</div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="p-4 text-center">
              <div className="text-2xl font-bold text-blue-600">48,291</div>
              <div className="text-sm text-muted-foreground">Total Transactions</div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="p-4 text-center">
              <div className="text-2xl font-bold text-purple-600">1,247</div>
              <div className="text-sm text-muted-foreground">Products Tracked</div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="p-4 text-center">
              <div className="text-2xl font-bold text-orange-600">342</div>
              <div className="text-sm text-muted-foreground">Active Artisans</div>
            </CardContent>
          </Card>
        </div>

        {/* Main Content */}
        <Tabs value={activeTab} onValueChange={setActiveTab} className="space-y-6">
          <TabsList className="grid w-full grid-cols-3">
            <TabsTrigger value="blocks">Latest Blocks</TabsTrigger>
            <TabsTrigger value="transactions">Recent Transactions</TabsTrigger>
            <TabsTrigger value="products">Tracked Products</TabsTrigger>
          </TabsList>

          {/* Blocks Tab */}
          <TabsContent value="blocks" className="space-y-4">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Hash className="w-5 h-5" />
                  Latest Blocks
                </CardTitle>
                <CardDescription>
                  Most recently mined blocks on the ArtisanChain network
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  {recentBlocks.map((block) => (
                    <div key={block.blockNumber} className="border rounded-lg p-4 hover:bg-slate-50 transition-colors">
                      <div className="flex items-start justify-between">
                        <div className="flex-1">
                          <div className="flex items-center gap-3 mb-2">
                            <Badge variant="secondary">#{block.blockNumber}</Badge>
                            <span className="text-sm text-muted-foreground">{block.timestamp}</span>
                          </div>
                          <div className="font-mono text-sm text-muted-foreground mb-2">
                            {block.hash}
                          </div>
                          <div className="flex items-center gap-4 text-sm">
                            <span className="flex items-center gap-1">
                              <Activity className="w-4 h-4" />
                              {block.transactionCount} transactions
                            </span>
                            <span className="flex items-center gap-1">
                              <User className="w-4 h-4" />
                              {block.validator}
                            </span>
                          </div>
                        </div>
                        <Button variant="ghost" size="sm">
                          <ExternalLink className="w-4 h-4" />
                        </Button>
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          {/* Transactions Tab */}
          <TabsContent value="transactions" className="space-y-4">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Activity className="w-5 h-5" />
                  Recent Transactions
                </CardTitle>
                <CardDescription>
                  Latest transactions on the ArtisanChain network
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  {recentTransactions.map((tx) => (
                    <div key={tx.hash} className="border rounded-lg p-4 hover:bg-slate-50 transition-colors">
                      <div className="flex items-start justify-between">
                        <div className="flex-1">
                          <div className="flex items-center gap-3 mb-2">
                            <Badge variant={tx.type === 'Transfer' ? 'default' : 'secondary'}>
                              {tx.type}
                            </Badge>
                            <span className="text-sm text-muted-foreground">{tx.timestamp}</span>
                            <Badge variant="outline">Block #{tx.blockNumber}</Badge>
                          </div>
                          <div className="font-mono text-sm text-muted-foreground mb-2">
                            {tx.hash}
                          </div>
                          <div className="grid md:grid-cols-2 gap-4 text-sm">
                            <div>
                              <span className="text-muted-foreground">From: </span>
                              <span>{tx.from}</span>
                            </div>
                            <div>
                              <span className="text-muted-foreground">To: </span>
                              <span>{tx.to}</span>
                            </div>
                            <div className="md:col-span-2">
                              <span className="text-muted-foreground">Product: </span>
                              <Badge variant="outline">{tx.productId}</Badge>
                            </div>
                          </div>
                        </div>
                        <Button variant="ghost" size="sm">
                          <ExternalLink className="w-4 h-4" />
                        </Button>
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          {/* Products Tab */}
          <TabsContent value="products" className="space-y-4">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Package className="w-5 h-5" />
                  Tracked Products
                </CardTitle>
                <CardDescription>
                  Handicrafts currently being tracked on the blockchain
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  {trackedProducts.map((product) => (
                    <div key={product.productId} className="border rounded-lg p-4 hover:bg-slate-50 transition-colors">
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
                          <div className="grid md:grid-cols-2 gap-4 text-sm mb-3">
                            <div>
                              <span className="text-muted-foreground">Product ID: </span>
                              <span className="font-mono">{product.productId}</span>
                            </div>
                            <div>
                              <span className="text-muted-foreground">Current Owner: </span>
                              <span>{product.currentOwner}</span>
                            </div>
                            <div className="flex items-center gap-1">
                              <MapPin className="w-4 h-4 text-muted-foreground" />
                              <span className="text-muted-foreground">Location: </span>
                              <span>{product.currentLocation}</span>
                            </div>
                            <div className="flex items-center gap-1">
                              <Clock className="w-4 h-4 text-muted-foreground" />
                              <span className="text-muted-foreground">Created: </span>
                              <span>{product.createdAt}</span>
                            </div>
                          </div>
                          <div className="flex items-center gap-2">
                            <CheckCircle className="w-4 h-4 text-emerald-600" />
                            <span className="text-sm text-muted-foreground">
                              {product.transactionCount} transactions recorded
                            </span>
                          </div>
                        </div>
                        <Button variant="ghost" size="sm">
                          <ExternalLink className="w-4 h-4" />
                        </Button>
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </TabsContent>
        </Tabs>
      </div>
    </div>
  )
}