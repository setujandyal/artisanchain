import { NextRequest, NextResponse } from 'next/server'
import { db } from '@/lib/db'

export async function POST(request: NextRequest) {
  try {
    const { name, description, category, materials, price, artisanId } = await request.json()

    if (!name || !description || !category || !materials || !price || !artisanId) {
      return NextResponse.json(
        { error: 'All fields are required' },
        { status: 400 }
      )
    }

    // Generate unique product ID
    const productId = `AK-${new Date().getFullYear()}-${category.substring(0, 4).toUpperCase()}-${Math.floor(Math.random() * 1000).toString().padStart(3, '0')}`

    // Generate QR code data (simplified)
    const qrCode = `https://artisanchain.vercel.app/verify/${productId}`

    // Create product in database
    const product = await db.product.create({
      data: {
        productId,
        name,
        description,
        category,
        materials,
        price: parseFloat(price),
        currentOwner: 'Artisan',
        currentLocation: 'Workshop',
        status: 'manufactured',
        qrCode,
        artisanId
      },
      include: {
        artisan: true
      }
    })

    // Create initial transaction
    await db.transaction.create({
      data: {
        productId: product.id,
        from: 'Manufacturing',
        to: 'Artisan Workshop',
        location: product.currentLocation,
        blockHash: `0x${Buffer.from(`${productId}-${Date.now()}`).toString('hex').substring(0, 64)}`,
        transactionHash: `0x${Buffer.from(`tx-${productId}-${Date.now()}`).toString('hex').substring(0, 64)}`
      }
    })

    return NextResponse.json({
      success: true,
      product: {
        id: product.id,
        productId: product.productId,
        name: product.name,
        category: product.category,
        status: product.status,
        qrCode: product.qrCode,
        createdAt: product.createdAt
      }
    })
  } catch (error) {
    console.error('Product creation error:', error)
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    )
  }
}

export async function GET(request: NextRequest) {
  try {
    const { searchParams } = new URL(request.url)
    const artisanId = searchParams.get('artisanId')

    const products = await db.product.findMany({
      where: artisanId ? { artisanId } : {},
      include: {
        artisan: true,
        transactions: {
          orderBy: { timestamp: 'desc' },
          take: 1
        }
      },
      orderBy: { createdAt: 'desc' }
    })

    return NextResponse.json({
      products: products.map(product => ({
        id: product.id,
        productId: product.productId,
        name: product.name,
        category: product.category,
        price: product.price,
        status: product.status,
        currentLocation: product.currentLocation,
        createdAt: product.createdAt,
        artisan: {
          name: product.artisan.name,
          region: product.artisan.region
        },
        transactionCount: product.transactions.length
      }))
    })
  } catch (error) {
    console.error('Products fetch error:', error)
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    )
  }
}