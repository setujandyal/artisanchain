import { NextRequest, NextResponse } from 'next/server'
import { db } from '@/lib/db'

export async function POST(request: NextRequest) {
  try {
    const { name, slug, email, phone, address, plan, primaryColor, secondaryColor, domain, description } = await request.json()

    if (!name || !slug || !email) {
      return NextResponse.json(
        { error: 'Name, slug, and email are required' },
        { status: 400 }
      )
    }

    // Check if organization already exists
    const existingOrg = await db.organization.findFirst({
      where: {
        OR: [
          { slug },
          { email }
        ]
      }
    })

    if (existingOrg) {
      return NextResponse.json(
        { error: 'Organization with this slug or email already exists' },
        { status: 409 }
      )
    }

    // Create organization
    const organization = await db.organization.create({
      data: {
        name,
        slug,
        email,
        phone,
        address,
        plan: plan || 'FREE',
        primaryColor: primaryColor || '#059669',
        secondaryColor: secondaryColor || '#0891b2',
        domain,
        description,
        maxUsers: getMaxUsers(plan),
        maxProducts: getMaxProducts(plan)
      }
    })

    // Create admin user for the organization
    const adminUser = await db.user.create({
      data: {
        email,
        firstName: 'Admin',
        lastName: 'User',
        role: 'ADMIN',
        organizationId: organization.id
      }
    })

    return NextResponse.json({
      success: true,
      organization: {
        id: organization.id,
        name: organization.name,
        slug: organization.slug,
        email: organization.email,
        plan: organization.plan,
        primaryColor: organization.primaryColor,
        secondaryColor: organization.secondaryColor,
        domain: organization.domain,
        createdAt: organization.createdAt
      },
      admin: {
        id: adminUser.id,
        email: adminUser.email,
        role: adminUser.role
      }
    })
  } catch (error) {
    console.error('Organization creation error:', error)
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    )
  }
}

export async function GET(request: NextRequest) {
  try {
    const { searchParams } = new URL(request.url)
    const search = searchParams.get('search')
    const plan = searchParams.get('plan')

    const organizations = await db.organization.findMany({
      where: {
        AND: [
          search ? {
            OR: [
              { name: { contains: search } },
              { description: { contains: search } }
            ]
          } : {},
          plan ? { plan: plan } : {}
        ]
      },
      include: {
        _count: {
          select: {
            users: true,
            products: true
          }
        }
      },
      orderBy: { createdAt: 'desc' }
    })

    return NextResponse.json({
      organizations: organizations.map(org => ({
        id: org.id,
        name: org.name,
        slug: org.slug,
        description: org.description,
        email: org.email,
        phone: org.phone,
        address: org.address,
        plan: org.plan,
        status: org.status,
        primaryColor: org.primaryColor,
        secondaryColor: org.secondaryColor,
        domain: org.domain,
        userCount: org._count.users,
        productCount: org._count.products,
        createdAt: org.createdAt
      }))
    })
  } catch (error) {
    console.error('Organizations fetch error:', error)
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    )
  }
}

function getMaxUsers(plan: string): number {
  switch (plan) {
    case 'FREE': return 5
    case 'STARTER': return 15
    case 'PROFESSIONAL': return 50
    case 'ENTERPRISE': return 999
    default: return 5
  }
}

function getMaxProducts(plan: string): number {
  switch (plan) {
    case 'FREE': return 50
    case 'STARTER': return 200
    case 'PROFESSIONAL': return 1000
    case 'ENTERPRISE': return 99999
    default: return 50
  }
}