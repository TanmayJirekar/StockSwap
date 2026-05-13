'use client'

import { createClient } from '@/lib/supabase/client'
import { useEffect, useState } from 'react'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import Link from 'next/link'

interface Product {
  id: string
  name: string
  description: string
  quantity: number
  unit_price: number
  condition: string
  location: string
  created_at: string
  profiles: {
    id: string
  }
}

export default function ProductsPage() {
  const [products, setProducts] = useState<Product[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [searchQuery, setSearchQuery] = useState('')
  const [categoryFilter, setCategoryFilter] = useState('all')

  useEffect(() => {
    const loadProducts = async () => {
      try {
        const supabase = createClient()
        
        let query = supabase
          .from('products')
          .select('id, name, description, quantity, unit_price, condition, location, created_at, profiles(id)')
          .eq('status', 'active')
          .order('created_at', { ascending: false })

        if (searchQuery) {
          query = query.or(`name.ilike.%${searchQuery}%,description.ilike.%${searchQuery}%`)
        }

        const { data, error } = await query

        if (error) {
          console.error('Error loading products:', error)
        } else {
          setProducts(data || [])
        }
      } catch (error) {
        console.error('Error:', error)
      } finally {
        setIsLoading(false)
      }
    }

    const debounceTimer = setTimeout(() => {
      loadProducts()
    }, 300)

    return () => clearTimeout(debounceTimer)
  }, [searchQuery])

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold text-gray-900">Browse Products</h1>
        <Link href="/dashboard/sell">
          <Button>List a Product</Button>
        </Link>
      </div>

      {/* Search and Filters */}
      <div className="space-y-4 rounded-lg border border-gray-200 bg-white p-6">
        <div className="flex flex-col gap-4 md:flex-row">
          <div className="flex-1">
            <Input
              type="text"
              placeholder="Search products..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="w-full"
            />
          </div>
          <select
            value={categoryFilter}
            onChange={(e) => setCategoryFilter(e.target.value)}
            className="rounded-md border border-gray-300 px-4 py-2 text-gray-900"
          >
            <option value="all">All Categories</option>
            <option value="electronics">Electronics</option>
            <option value="textiles">Textiles</option>
            <option value="machinery">Machinery</option>
            <option value="furniture">Furniture</option>
            <option value="other">Other</option>
          </select>
        </div>
      </div>

      {/* Products Grid */}
      {isLoading ? (
        <div className="text-center text-gray-500">Loading products...</div>
      ) : products.length === 0 ? (
        <div className="rounded-lg border border-dashed border-gray-300 bg-gray-50 p-12 text-center">
          <p className="text-gray-600">No products found</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
          {products.map((product) => (
            <Link
              key={product.id}
              href={`/dashboard/products/${product.id}`}
              className="group rounded-lg border border-gray-200 bg-white transition-shadow hover:shadow-lg"
            >
              <div className="aspect-video bg-gray-200"></div>
              <div className="p-4">
                <h3 className="font-semibold text-gray-900 group-hover:text-blue-600">
                  {product.name}
                </h3>
                <p className="mt-1 line-clamp-2 text-sm text-gray-600">
                  {product.description}
                </p>
                <div className="mt-4 flex items-center justify-between">
                  <span className="text-lg font-bold text-gray-900">
                    ${product.unit_price.toFixed(2)}
                  </span>
                  <span className="text-sm text-gray-500">
                    Qty: {product.quantity}
                  </span>
                </div>
                <div className="mt-2 flex items-center gap-2">
                  <span className="inline-block rounded bg-gray-100 px-2 py-1 text-xs font-medium text-gray-700">
                    {product.condition}
                  </span>
                  <span className="inline-block rounded bg-gray-100 px-2 py-1 text-xs text-gray-600">
                    {product.location}
                  </span>
                </div>
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  )
}
