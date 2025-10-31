import { NextRequest, NextResponse } from 'next/server'
import { db } from '@/lib/db'

export async function POST(request: NextRequest) {
  try {
    const { trackingId } = await request.json()

    if (!trackingId) {
      return NextResponse.json(
        { error: 'Tracking ID is required' },
        { status: 400 }
      )
    }

    // Find product in database
    const product = await db.product.findUnique({
      where: { productId: trackingId },
      include: {
        artisan: true,
        transactions: {
          orderBy: { timestamp: 'asc' }
        }
      }
    })

    if (!product) {
      return NextResponse.json(
        { error: 'Tracking information not found' },
        { status: 404 }
      )
    }

    // Calculate progress based on transactions
    const progress = Math.min((product.transactions.length / 4) * 100, 100)
    
    // Determine status
    let status = 'processing'
    if (product.status === 'delivered') {
      status = 'delivered'
    } else if (product.transactions.length > 2) {
      status = 'in-transit'
    }

    // Create timeline from transactions
    const timeline = product.transactions.map((tx, index) => ({
      location: tx.location,
      timestamp: tx.timestamp.toISOString(),
      status: index < product.transactions.length - 1 ? 'completed' : 'in-progress',
      description: `Package ${index === 0 ? 'picked up from' : 'arrived at'} ${tx.location}`
    }))

    // Add final destination if not delivered
    if (product.status !== 'delivered') {
      timeline.push({
        location: 'Final Destination',
        timestamp: new Date(Date.now() + 2 * 24 * 60 * 60 * 1000).toISOString(),
        status: 'pending',
        description: 'Estimated delivery to customer'
      })
    }

    const response = {
      productId: product.productId,
      name: product.name,
      status,
      currentLocation: product.currentLocation,
      destination: 'Customer Address',
      estimatedDelivery: new Date(Date.now() + 2 * 24 * 60 * 60 * 1000).toISOString().split('T')[0],
      progress,
      timeline,
      carrier: {
        name: 'ArtisanChain Logistics',
        contact: '+91-1800-123-4567',
        trackingNumber: `AC${product.productId}123`
      }
    }

    return NextResponse.json(response)
  } catch (error) {
    console.error('Tracking error:', error)
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    )
  }
}