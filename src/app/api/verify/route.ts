import { NextRequest, NextResponse } from 'next/server'
import { db } from '@/lib/db'

export async function POST(request: NextRequest) {
  try {
    const { productId } = await request.json()

    if (!productId) {
      return NextResponse.json(
        { error: 'Product ID is required' },
        { status: 400 }
      )
    }

    // Find product in database
    const product = await db.product.findUnique({
      where: { productId },
      include: {
        artisan: true,
        transactions: {
          orderBy: { timestamp: 'desc' }
        }
      }
    })

    if (!product) {
      return NextResponse.json(
        { error: 'Product not found' },
        { status: 404 }
      )
    }

    // Generate blockchain hash (simplified for demo)
    const blockchainHash = `0x${Buffer.from(`${productId}-${Date.now()}`).toString('hex').substring(0, 64)}`

    // Format response
    const response = {
      productId: product.productId,
      name: product.name,
      description: product.description,
      category: product.category,
      materials: product.materials,
      artisan: {
        name: product.artisan.name,
        region: product.artisan.region,
        specialty: product.artisan.specialty
      },
      currentLocation: product.currentLocation,
      status: product.status,
      journey: product.transactions.map(tx => ({
        location: tx.location,
        timestamp: tx.timestamp.toISOString(),
        handler: tx.to
      })),
      authenticity: {
        verified: true,
        blockchainHash,
        verificationDate: product.createdAt.toISOString()
      }
    }

    return NextResponse.json(response)
  } catch (error) {
    console.error('Verification error:', error)
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    )
  }
}