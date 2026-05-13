'use client'

import { createClient } from '@/lib/supabase/client'
import { useEffect, useState } from 'react'
import Link from 'next/link'

interface Conversation {
  id: string
  seller_id: string
  buyer_id: string
  last_message_at: string
  created_at: string
  seller?: {
    id: string
  }
  buyer?: {
    id: string
  }
}

export default function MessagesPage() {
  const [conversations, setConversations] = useState<Conversation[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [currentUser, setCurrentUser] = useState<any>(null)

  useEffect(() => {
    const loadConversations = async () => {
      try {
        const supabase = createClient()

        // Get current user
        const {
          data: { user },
        } = await supabase.auth.getUser()
        setCurrentUser(user)

        if (!user) return

        // Load conversations
        const { data, error } = await supabase
          .from('conversations')
          .select('id, seller_id, buyer_id, last_message_at, created_at')
          .or(`seller_id.eq.${user.id},buyer_id.eq.${user.id}`)
          .order('last_message_at', { ascending: false, nullsFirst: false })

        if (error) {
          console.error('Error loading conversations:', error)
        } else {
          setConversations(data || [])
        }
      } catch (error) {
        console.error('Error:', error)
      } finally {
        setIsLoading(false)
      }
    }

    loadConversations()
  }, [])

  const getOtherUserRole = (conversation: Conversation) => {
    if (currentUser?.id === conversation.seller_id) {
      return 'buyer'
    }
    return 'seller'
  }

  const getOtherUserId = (conversation: Conversation) => {
    if (currentUser?.id === conversation.seller_id) {
      return conversation.buyer_id
    }
    return conversation.seller_id
  }

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold text-gray-900">Messages</h1>

      {isLoading ? (
        <div className="text-center text-gray-500">Loading messages...</div>
      ) : conversations.length === 0 ? (
        <div className="rounded-lg border border-dashed border-gray-300 bg-gray-50 p-12 text-center">
          <p className="text-gray-600">No conversations yet</p>
          <p className="mt-2 text-sm text-gray-500">
            Start by browsing products and making an offer
          </p>
        </div>
      ) : (
        <div className="space-y-3">
          {conversations.map((conversation) => (
            <Link
              key={conversation.id}
              href={`/dashboard/messages/${conversation.id}`}
              className="block rounded-lg border border-gray-200 bg-white p-4 transition-shadow hover:shadow-md"
            >
              <div className="flex items-center justify-between">
                <div>
                  <p className="font-semibold text-gray-900">
                    {getOtherUserRole(conversation).charAt(0).toUpperCase() +
                      getOtherUserRole(conversation).slice(1)}
                  </p>
                  <p className="text-sm text-gray-600">
                    ID: {getOtherUserId(conversation).slice(0, 8)}...
                  </p>
                </div>
                <div className="text-right">
                  <p className="text-sm text-gray-500">
                    {conversation.last_message_at
                      ? new Date(conversation.last_message_at).toLocaleDateString()
                      : 'Started ' +
                        new Date(conversation.created_at).toLocaleDateString()}
                  </p>
                </div>
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  )
}
