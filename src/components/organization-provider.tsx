'use client'

import { createContext, useContext, useEffect, useState } from 'react'

interface Organization {
  id: string
  name: string
  slug: string
  logo?: string
  primaryColor: string
  secondaryColor: string
  domain?: string
  plan: string
}

interface OrganizationContextType {
  organization: Organization | null
  setOrganization: (org: Organization | null) => void
  isLoading: boolean
}

const OrganizationContext = createContext<OrganizationContextType | undefined>(undefined)

export function OrganizationProvider({ children }: { children: React.ReactNode }) {
  const [organization, setOrganizationState] = useState<Organization | null>(null)
  const [isLoading, setIsLoading] = useState(true)

  const setOrganization = (org: Organization | null) => {
    setOrganizationState(org)
    if (org) {
      // Apply organization branding
      document.documentElement.style.setProperty('--organization-primary', org.primaryColor)
      document.documentElement.style.setProperty('--organization-secondary', org.secondaryColor)
      
      // Update page title
      if (typeof window !== 'undefined') {
        document.title = `${org.name} - ArtisanChain`
      }
    } else {
      // Reset to default colors
      document.documentElement.style.setProperty('--organization-primary', '#059669')
      document.documentElement.style.setProperty('--organization-secondary', '#0891b2')
      
      if (typeof window !== 'undefined') {
        document.title = 'ArtisanChain - Blockchain for Handicrafts'
      }
    }
  }

  useEffect(() => {
    // Detect organization from domain or subdomain
    const detectOrganization = async () => {
      setIsLoading(true)
      
      try {
        // Get current hostname
        const hostname = window.location.hostname
        
        // Check if it's a subdomain
        const parts = hostname.split('.')
        if (parts.length > 2) {
          const subdomain = parts[0]
          
          // Mock API call to get organization by subdomain
          // In real app, this would be an API call
          if (subdomain === 'kashmir-crafts') {
            setOrganization({
              id: '1',
              name: 'Kashmir Crafts Cooperative',
              slug: 'kashmir-crafts',
              primaryColor: '#059669',
              secondaryColor: '#0891b2',
              domain: 'kashmir-crafts.artisanchain.com',
              plan: 'PROFESSIONAL'
            })
          } else if (subdomain === 'jammu-handicrafts') {
            setOrganization({
              id: '2',
              name: 'Jammu Handicrafts Guild',
              slug: 'jammu-handicrafts',
              primaryColor: '#dc2626',
              secondaryColor: '#f59e0b',
              plan: 'STARTER'
            })
          } else {
            setOrganization(null)
          }
        } else {
          // Check for organization in localStorage (for demo purposes)
          const storedOrg = localStorage.getItem('currentOrganization')
          if (storedOrg) {
            setOrganization(JSON.parse(storedOrg))
          } else {
            setOrganization(null)
          }
        }
      } catch (error) {
        console.error('Failed to detect organization:', error)
        setOrganization(null)
      } finally {
        setIsLoading(false)
      }
    }

    if (typeof window !== 'undefined') {
      detectOrganization()
    }
  }, [])

  return (
    <OrganizationContext.Provider value={{ organization, setOrganization, isLoading }}>
      {children}
    </OrganizationContext.Provider>
  )
}

export function useOrganization() {
  const context = useContext(OrganizationContext)
  if (context === undefined) {
    throw new Error('useOrganization must be used within an OrganizationProvider')
  }
  return context
}