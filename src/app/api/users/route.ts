import { NextRequest, NextResponse } from 'next/server'
import { db } from '@/lib/db'

export async function POST(request: NextRequest) {
  try {
    const { email, firstName, lastName, phone, role, organizationId, invitedBy } = await request.json()

    if (!email || !firstName || !lastName || !organizationId) {
      return NextResponse.json(
        { error: 'Email, first name, last name, and organization ID are required' },
        { status: 400 }
      )
    }

    // Check if user already exists in the organization
    const existingUser = await db.user.findFirst({
      where: {
        email,
        organizationId
      }
    })

    if (existingUser) {
      return NextResponse.json(
        { error: 'User with this email already exists in the organization' },
        { status: 409 }
      )
    }

    // Check organization limits
    const organization = await db.organization.findUnique({
      where: { id: organizationId },
      include: {
        _count: {
          select: { users: true }
        }
      }
    })

    if (!organization) {
      return NextResponse.json(
        { error: 'Organization not found' },
        { status: 404 }
      )
    }

    if (organization._count.users >= organization.maxUsers) {
      return NextResponse.json(
        { error: 'Organization has reached its user limit' },
        { status: 403 }
      )
    }

    // Create user
    const user = await db.user.create({
      data: {
        email,
        firstName,
        lastName,
        phone,
        role: role || 'MEMBER',
        organizationId
      }
    })

    return NextResponse.json({
      success: true,
      user: {
        id: user.id,
        email: user.email,
        firstName: user.firstName,
        lastName: user.lastName,
        role: user.role,
        organizationId: user.organizationId,
        createdAt: user.createdAt
      }
    })
  } catch (error) {
    console.error('User creation error:', error)
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    )
  }
}

export async function GET(request: NextRequest) {
  try {
    const { searchParams } = new URL(request.url)
    const organizationId = searchParams.get('organizationId')
    const role = searchParams.get('role')

    if (!organizationId) {
      return NextResponse.json(
        { error: 'Organization ID is required' },
        { status: 400 }
      )
    }

    const users = await db.user.findMany({
      where: {
        organizationId,
        role: role ? role : undefined
      },
      orderBy: { createdAt: 'desc' }
    })

    return NextResponse.json({
      users: users.map(user => ({
        id: user.id,
        email: user.email,
        firstName: user.firstName,
        lastName: user.lastName,
        phone: user.phone,
        role: user.role,
        status: user.status,
        lastLoginAt: user.lastLoginAt,
        createdAt: user.createdAt
      }))
    })
  } catch (error) {
    console.error('Users fetch error:', error)
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    )
  }
}