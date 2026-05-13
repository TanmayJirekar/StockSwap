'use client'

import { Button } from '@/components/ui/button'
import Link from 'next/link'

export default function DashboardPage() {
  return (
    <div className="space-y-12">
      {/* Hero Section */}
      <div className="rounded-lg bg-gradient-to-r from-blue-600 to-blue-800 px-6 py-12 text-white">
        <h1 className="text-4xl font-bold">Welcome to StockSwap</h1>
        <p className="mt-2 text-xl text-blue-100">
          Buy, sell, and exchange dead stock with other businesses
        </p>
        <div className="mt-8 flex gap-4">
          <Link href="/dashboard/products">
            <Button size="lg" className="bg-white text-blue-600 hover:bg-gray-100">
              Browse Products
            </Button>
          </Link>
          <Link href="/dashboard/sell">
            <Button size="lg" variant="outline" className="border-white text-white hover:bg-blue-700">
              Start Selling
            </Button>
          </Link>
        </div>
      </div>

      {/* Quick Stats */}
      <div className="grid grid-cols-1 gap-6 md:grid-cols-3">
        <div className="rounded-lg border border-gray-200 bg-white p-6">
          <h3 className="text-sm font-medium text-gray-500">Active Listings</h3>
          <p className="mt-2 text-3xl font-bold text-gray-900">0</p>
        </div>
        <div className="rounded-lg border border-gray-200 bg-white p-6">
          <h3 className="text-sm font-medium text-gray-500">Completed Transactions</h3>
          <p className="mt-2 text-3xl font-bold text-gray-900">0</p>
        </div>
        <div className="rounded-lg border border-gray-200 bg-white p-6">
          <h3 className="text-sm font-medium text-gray-500">Unread Messages</h3>
          <p className="mt-2 text-3xl font-bold text-gray-900">0</p>
        </div>
      </div>

      {/* Features Section */}
      <div className="space-y-6">
        <h2 className="text-2xl font-bold text-gray-900">How It Works</h2>
        <div className="grid grid-cols-1 gap-6 md:grid-cols-3">
          <div className="rounded-lg border border-gray-200 bg-white p-6">
            <div className="mb-4 flex h-10 w-10 items-center justify-center rounded-lg bg-blue-100">
              <span className="text-xl font-bold text-blue-600">1</span>
            </div>
            <h3 className="font-semibold text-gray-900">List Your Stock</h3>
            <p className="mt-2 text-sm text-gray-600">
              Add photos and details about your dead stock inventory
            </p>
          </div>
          <div className="rounded-lg border border-gray-200 bg-white p-6">
            <div className="mb-4 flex h-10 w-10 items-center justify-center rounded-lg bg-blue-100">
              <span className="text-xl font-bold text-blue-600">2</span>
            </div>
            <h3 className="font-semibold text-gray-900">Connect with Buyers</h3>
            <p className="mt-2 text-sm text-gray-600">
              Message interested buyers and negotiate terms directly
            </p>
          </div>
          <div className="rounded-lg border border-gray-200 bg-white p-6">
            <div className="mb-4 flex h-10 w-10 items-center justify-center rounded-lg bg-blue-100">
              <span className="text-xl font-bold text-blue-600">3</span>
            </div>
            <h3 className="font-semibold text-gray-900">Complete Transaction</h3>
            <p className="mt-2 text-sm text-gray-600">
              Track and confirm your sales with our transaction system
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}
