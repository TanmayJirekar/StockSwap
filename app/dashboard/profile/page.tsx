'use client'

import { createClient } from '@/lib/supabase/client'
import { useEffect, useState } from 'react'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import Link from 'next/link'

interface Profile {
  id: string
  company_id: string | null
  role: 'seller' | 'buyer' | 'both'
  is_admin: boolean
  created_at: string
  updated_at: string
}

interface Company {
  id: string
  name: string
  industry: string
  location: string
  description: string
  phone: string
}

interface UserData {
  email: string
  created_at: string
}

export default function ProfilePage() {
  const [profile, setProfile] = useState<Profile | null>(null)
  const [company, setCompany] = useState<Company | null>(null)
  const [userData, setUserData] = useState<UserData | null>(null)
  const [isLoading, setIsLoading] = useState(true)
  const [isEditing, setIsEditing] = useState(false)
  const [formData, setFormData] = useState({
    role: 'both' as const,
    company_name: '',
    company_industry: '',
    company_location: '',
    company_description: '',
    company_phone: '',
  })
  const [isSaving, setIsSaving] = useState(false)
  const [message, setMessage] = useState<string | null>(null)

  useEffect(() => {
    const loadProfile = async () => {
      try {
        const supabase = createClient()

        // Get current user
        const {
          data: { user },
        } = await supabase.auth.getUser()

        if (!user) {
          return
        }

        setUserData({
          email: user.email || '',
          created_at: user.created_at,
        })

        // Load profile
        const { data: profileData } = await supabase
          .from('profiles')
          .select('*')
          .eq('id', user.id)
          .single()

        if (profileData) {
          setProfile(profileData)
          setFormData((prev) => ({
            ...prev,
            role: profileData.role,
          }))

          // Load company if exists
          if (profileData.company_id) {
            const { data: companyData } = await supabase
              .from('companies')
              .select('*')
              .eq('id', profileData.company_id)
              .single()

            if (companyData) {
              setCompany(companyData)
              setFormData((prev) => ({
                ...prev,
                company_name: companyData.name,
                company_industry: companyData.industry,
                company_location: companyData.location,
                company_description: companyData.description,
                company_phone: companyData.phone,
              }))
            }
          }
        }
      } catch (error) {
        console.error('Error:', error)
      } finally {
        setIsLoading(false)
      }
    }

    loadProfile()
  }, [])

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>
  ) => {
    const { name, value } = e.target
    setFormData((prev) => ({ ...prev, [name]: value }))
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!profile || !userData) return

    setIsSaving(true)
    setMessage(null)

    try {
      const supabase = createClient()

      // Update profile role
      const { error: profileError } = await supabase
        .from('profiles')
        .update({ role: formData.role })
        .eq('id', profile.id)

      if (profileError) {
        throw profileError
      }

      // Handle company
      let companyId = profile.company_id

      if (formData.company_name) {
        if (company) {
          // Update existing company
          const { error: updateError } = await supabase
            .from('companies')
            .update({
              name: formData.company_name,
              industry: formData.company_industry,
              location: formData.company_location,
              description: formData.company_description,
              phone: formData.company_phone,
            })
            .eq('id', company.id)

          if (updateError) {
            throw updateError
          }
        } else {
          // Create new company
          const { data: newCompany, error: createError } = await supabase
            .from('companies')
            .insert([
              {
                name: formData.company_name,
                industry: formData.company_industry,
                location: formData.company_location,
                description: formData.company_description,
                phone: formData.company_phone,
              },
            ])
            .select()
            .single()

          if (createError) {
            throw createError
          }

          companyId = newCompany.id

          // Update profile with company ID
          const { error: updateError } = await supabase
            .from('profiles')
            .update({ company_id: companyId })
            .eq('id', profile.id)

          if (updateError) {
            throw updateError
          }
        }
      }

      setMessage('Profile updated successfully!')
      setIsEditing(false)

      // Reload profile
      const { data: updatedProfile } = await supabase
        .from('profiles')
        .select('*')
        .eq('id', profile.id)
        .single()

      if (updatedProfile) {
        setProfile(updatedProfile)
      }
    } catch (error) {
      console.error('Error:', error)
      setMessage(
        error instanceof Error ? error.message : 'An error occurred'
      )
    } finally {
      setIsSaving(false)
    }
  }

  if (isLoading) {
    return <div className="text-center text-gray-500">Loading profile...</div>
  }

  return (
    <div className="space-y-6">
      <Link href="/dashboard" className="text-blue-600 hover:text-blue-700">
        ← Back to Dashboard
      </Link>

      <div className="mx-auto max-w-2xl rounded-lg border border-gray-200 bg-white p-8">
        <div className="flex items-center justify-between">
          <h1 className="text-3xl font-bold text-gray-900">My Profile</h1>
          <Button
            onClick={() => setIsEditing(!isEditing)}
            variant={isEditing ? 'outline' : 'default'}
          >
            {isEditing ? 'Cancel' : 'Edit Profile'}
          </Button>
        </div>

        {message && (
          <div
            className={`mt-4 rounded-lg p-4 ${
              message.includes('successfully')
                ? 'bg-green-50 text-green-700'
                : 'bg-red-50 text-red-700'
            }`}
          >
            {message}
          </div>
        )}

        <form onSubmit={handleSubmit} className="mt-8 space-y-6">
          {/* Account Information (Read-only) */}
          <div className="space-y-4 border-b border-gray-200 pb-6">
            <h2 className="text-lg font-semibold text-gray-900">
              Account Information
            </h2>
            <div className="space-y-2">
              <label className="block text-sm font-medium text-gray-700">
                Email
              </label>
              <p className="text-gray-900">{userData?.email}</p>
            </div>
            <div className="space-y-2">
              <label className="block text-sm font-medium text-gray-700">
                Member Since
              </label>
              <p className="text-gray-900">
                {userData?.created_at
                  ? new Date(userData.created_at).toLocaleDateString()
                  : 'N/A'}
              </p>
            </div>
          </div>

          {/* User Role */}
          <div className="space-y-4 border-b border-gray-200 pb-6">
            <h2 className="text-lg font-semibold text-gray-900">User Role</h2>
            <div className="space-y-2">
              <label className="block text-sm font-medium text-gray-900">
                What is your role? *
              </label>
              <select
                name="role"
                value={formData.role}
                onChange={handleChange}
                disabled={!isEditing}
                className="block w-full rounded-md border border-gray-300 px-3 py-2 text-gray-900 disabled:bg-gray-50 focus:border-blue-500 focus:outline-none focus:ring-1 focus:ring-blue-500"
              >
                <option value="both">Both Buyer and Seller</option>
                <option value="seller">Seller Only</option>
                <option value="buyer">Buyer Only</option>
              </select>
            </div>
          </div>

          {/* Company Information */}
          <div className="space-y-4">
            <h2 className="text-lg font-semibold text-gray-900">
              Company Information
            </h2>
            <div className="space-y-2">
              <label className="block text-sm font-medium text-gray-900">
                Company Name
              </label>
              <Input
                type="text"
                name="company_name"
                value={formData.company_name}
                onChange={handleChange}
                disabled={!isEditing}
                placeholder="Your company name"
              />
            </div>
            <div className="grid grid-cols-2 gap-4">
              <div className="space-y-2">
                <label className="block text-sm font-medium text-gray-900">
                  Industry
                </label>
                <Input
                  type="text"
                  name="company_industry"
                  value={formData.company_industry}
                  onChange={handleChange}
                  disabled={!isEditing}
                  placeholder="e.g., Manufacturing"
                />
              </div>
              <div className="space-y-2">
                <label className="block text-sm font-medium text-gray-900">
                  Location
                </label>
                <Input
                  type="text"
                  name="company_location"
                  value={formData.company_location}
                  onChange={handleChange}
                  disabled={!isEditing}
                  placeholder="City, State"
                />
              </div>
            </div>
            <div className="space-y-2">
              <label className="block text-sm font-medium text-gray-900">
                Phone
              </label>
              <Input
                type="tel"
                name="company_phone"
                value={formData.company_phone}
                onChange={handleChange}
                disabled={!isEditing}
                placeholder="(555) 123-4567"
              />
            </div>
            <div className="space-y-2">
              <label className="block text-sm font-medium text-gray-900">
                Description
              </label>
              <textarea
                name="company_description"
                value={formData.company_description}
                onChange={handleChange}
                disabled={!isEditing}
                placeholder="Tell us about your company..."
                className="block w-full rounded-md border border-gray-300 px-3 py-2 text-gray-900 disabled:bg-gray-50 focus:border-blue-500 focus:outline-none focus:ring-1 focus:ring-blue-500"
                rows={4}
              />
            </div>
          </div>

          {isEditing && (
            <Button type="submit" className="w-full" disabled={isSaving}>
              {isSaving ? 'Saving...' : 'Save Changes'}
            </Button>
          )}
        </form>
      </div>
    </div>
  )
}
