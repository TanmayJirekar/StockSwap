'use client'

import { createClient } from '@/lib/supabase/client'
import { useEffect, useState } from 'react'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { useRouter } from 'next/navigation'
import Link from 'next/link'

interface Product {
  id: string
  name: string
  description: string
  quantity: number
  unit_price: number
  condition: string
  location: string
  negotiable: boolean
  created_at: string
  user_id: string
  profiles: {
    id: string
  }
}

export default function ProductDetailPage({
  params,
}: {
  params: { id: string }
}) {
  const [product, setProduct] = useState<Product | null>(null)
  const [isLoading, setIsLoading] = useState(true)
  const [quantity, setQuantity] = useState(1)
  const [currentUser, setCurrentUser] = useState<any>(null)
  const router = useRouter()

  useEffect(() => {
    const loadProduct = async () => {
      try {
        const supabase = createClient()

        // Get current user
        const {
          data: { user },
        } = await supabase.auth.getUser()
        setCurrentUser(user)

        // Load product
        const { data, error } = await supabase
          .from('products')
          .select(
            'id, name, description, quantity, unit_price, condition, location, negotiable, created_at, user_id, profiles(id)'
          )
          .eq('id', params.id)
          .single()

        if (error) {
          console.error('Error loading product:', error)
        } else {
          setProduct(data)
        }
      } catch (error) {
        console.error('Error:', error)
      } finally {
        setIsLoading(false)
      }
    }

    loadProduct()
  }, [params.id])

  const handleBuyNow = async () => {
    if (!currentUser) {
      router.push('/auth/login')
      return
    }

    if (!product) return

    try {
      const supabase = createClient()

      // Get buyer's profile
      const { data: buyerProfile } = await supabase
        .from('profiles')
        .select('id')
        .eq('id', currentUser.id)
        .single()

      if (!buyerProfile) {
        alert('Profile not found. Please complete your profile.')
        return
      }

      // Create transaction
      const { data: transaction, error } = await supabase
        .from('transactions')
        .insert([
          {
            seller_id: product.user_id,
            buyer_id: currentUser.id,
            product_id: product.id,
            quantity,
            total_price: product.unit_price * quantity,
            status: 'pending',
          },
        ])
        .select()
        .single()

      if (error) {
        alert('Error creating transaction: ' + error.message)
      } else {
        // Create or get conversation
        const { data: conversation } = await supabase
          .from('conversations')
          .select('id')
          .eq('seller_id', product.user_id)
          .eq('buyer_id', currentUser.id)
          .single()

        if (conversation) {
          router.push(`/dashboard/messages/${conversation.id}`)
        } else {
          const { data: newConversation } = await supabase
            .from('conversations')
            .insert([
              {
                seller_id: product.user_id,
                buyer_id: currentUser.id,
              },
            ])
            .select()
            .single()

          if (newConversation) {
            router.push(`/dashboard/messages/${newConversation.id}`)
          }
        }
      }
    } catch (error) {
      console.error('Error:', error)
      alert('An error occurred. Please try again.')
    }
  }

  if (isLoading) {
    return (
      <div className="text-center text-gray-500">Loading product...</div>
    )
  }

  if (!product) {
    return (
      <div className="text-center">
        <h1 className="text-2xl font-bold text-gray-900">Product not found</h1>
        <Link href="/dashboard/products">
          <Button className="mt-4">Back to Products</Button>
        </Link>
      </div>
    )
  }

  const isOwnProduct = currentUser?.id === product.user_id

  return (
    <div className="space-y-6">
      <Link href="/dashboard/products" className="text-blue-600 hover:text-blue-700">
        ← Back to Products
      </Link>

      <div className="grid grid-cols-1 gap-8 md:grid-cols-3">
        {/* Product Image */}
        <div className="md:col-span-2">
          <div className="aspect-square bg-gray-200 rounded-lg"></div>
        </div>

        {/* Product Details */}
        <div className="space-y-6 rounded-lg border border-gray-200 bg-white p-6">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">{product.name}</h1>
            <div className="mt-2 flex gap-2">
              <span className="inline-block rounded bg-gray-100 px-3 py-1 text-sm font-medium text-gray-700">
                {product.condition}
              </span>
              <span className="inline-block rounded bg-gray-100 px-3 py-1 text-sm text-gray-600">
                {product.location}
              </span>
            </div>
          </div>

          <div>
            <p className="text-4xl font-bold text-gray-900">
              ${product.unit_price.toFixed(2)}
            </p>
            <p className="mt-1 text-sm text-gray-600">per unit</p>
          </div>

          <div className="space-y-2">
            <p className="text-sm font-medium text-gray-700">Available Quantity</p>
            <p className="text-2xl font-bold text-gray-900">{product.quantity}</p>
          </div>

          {!isOwnProduct && (
            <div className="space-y-4">
              <div className="space-y-2">
                <label className="text-sm font-medium text-gray-700">
                  Quantity to Purchase
                </label>
                <Input
                  type="number"
                  min="1"
                  max={product.quantity}
                  value={quantity}
                  onChange={(e) =>
                    setQuantity(
                      Math.min(
                        Math.max(1, parseInt(e.target.value) || 1),
                        product.quantity
                      )
                    )
                  }
                />
              </div>
              <div className="rounded-lg bg-blue-50 p-3">
                <p className="text-sm text-gray-600">Total Price</p>
                <p className="text-2xl font-bold text-gray-900">
                  ${(product.unit_price * quantity).toFixed(2)}
                </p>
              </div>
              <Button onClick={handleBuyNow} size="lg" className="w-full">
                Buy Now
              </Button>
              <p className="text-xs text-gray-600">
                By clicking "Buy Now", you&apos;ll create a transaction and open
                a conversation with the seller.
              </p>
            </div>
          )}

          {isOwnProduct && (
            <div className="rounded-lg bg-gray-50 p-4 text-center">
              <p className="text-sm text-gray-600">This is your product</p>
            </div>
          )}
        </div>
      </div>

      {/* Product Description */}
      <div className="rounded-lg border border-gray-200 bg-white p-6">
        <h2 className="text-xl font-bold text-gray-900">Description</h2>
        <p className="mt-4 text-gray-600">{product.description}</p>
      </div>

      {/* Product Info */}
      <div className="rounded-lg border border-gray-200 bg-white p-6">
        <h2 className="text-xl font-bold text-gray-900">Product Information</h2>
        <dl className="mt-4 space-y-4">
          <div className="flex justify-between">
            <dt className="font-medium text-gray-700">Condition</dt>
            <dd className="text-gray-900">{product.condition}</dd>
          </div>
          <div className="flex justify-between">
            <dt className="font-medium text-gray-700">Location</dt>
            <dd className="text-gray-900">{product.location}</dd>
          </div>
          <div className="flex justify-between">
            <dt className="font-medium text-gray-700">Price Negotiable</dt>
            <dd className="text-gray-900">{product.negotiable ? 'Yes' : 'No'}</dd>
          </div>
          <div className="flex justify-between">
            <dt className="font-medium text-gray-700">Listed</dt>
            <dd className="text-gray-900">
              {new Date(product.created_at).toLocaleDateString()}
            </dd>
          </div>
        </dl>
      </div>
    </div>
  )
}
