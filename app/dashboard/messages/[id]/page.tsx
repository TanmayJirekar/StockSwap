'use client'

import { createClient } from '@/lib/supabase/client'
import { useEffect, useState, useRef } from 'react'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import Link from 'next/link'

interface Message {
  id: string
  conversation_id: string
  sender_id: string
  content: string
  created_at: string
}

interface Conversation {
  id: string
  seller_id: string
  buyer_id: string
  created_at: string
}

export default function ConversationPage({
  params,
}: {
  params: { id: string }
}) {
  const [conversation, setConversation] = useState<Conversation | null>(null)
  const [messages, setMessages] = useState<Message[]>([])
  const [newMessage, setNewMessage] = useState('')
  const [isLoading, setIsLoading] = useState(true)
  const [isSending, setIsSending] = useState(false)
  const [currentUser, setCurrentUser] = useState<any>(null)
  const messagesEndRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    const loadData = async () => {
      try {
        const supabase = createClient()

        // Get current user
        const {
          data: { user },
        } = await supabase.auth.getUser()
        setCurrentUser(user)

        // Load conversation
        const { data: convData, error: convError } = await supabase
          .from('conversations')
          .select('id, seller_id, buyer_id, created_at')
          .eq('id', params.id)
          .single()

        if (convError) {
          console.error('Error loading conversation:', convError)
        } else {
          setConversation(convData)
        }

        // Load messages
        const { data: msgData, error: msgError } = await supabase
          .from('messages')
          .select('id, conversation_id, sender_id, content, created_at')
          .eq('conversation_id', params.id)
          .order('created_at', { ascending: true })

        if (msgError) {
          console.error('Error loading messages:', msgError)
        } else {
          setMessages(msgData || [])
        }
      } catch (error) {
        console.error('Error:', error)
      } finally {
        setIsLoading(false)
      }
    }

    loadData()

    // Set up realtime subscription
    const supabase = createClient()
    const subscription = supabase
      .channel(`conversation:${params.id}`)
      .on(
        'postgres_changes',
        {
          event: 'INSERT',
          schema: 'public',
          table: 'messages',
          filter: `conversation_id=eq.${params.id}`,
        },
        (payload) => {
          const newMsg = payload.new as Message
          setMessages((prev) => [...prev, newMsg])
        }
      )
      .subscribe()

    return () => {
      subscription.unsubscribe()
    }
  }, [params.id])

  // Scroll to bottom when messages change
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const handleSendMessage = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!newMessage.trim() || !currentUser) return

    setIsSending(true)
    try {
      const supabase = createClient()

      // Insert message
      const { error } = await supabase.from('messages').insert([
        {
          conversation_id: params.id,
          sender_id: currentUser.id,
          content: newMessage,
        },
      ])

      if (error) {
        console.error('Error sending message:', error)
      } else {
        // Update conversation's last message timestamp
        await supabase
          .from('conversations')
          .update({ last_message_at: new Date().toISOString() })
          .eq('id', params.id)

        setNewMessage('')
      }
    } catch (error) {
      console.error('Error:', error)
    } finally {
      setIsSending(false)
    }
  }

  if (isLoading) {
    return <div className="text-center text-gray-500">Loading conversation...</div>
  }

  if (!conversation) {
    return (
      <div className="text-center">
        <h1 className="text-2xl font-bold text-gray-900">Conversation not found</h1>
        <Link href="/dashboard/messages">
          <Button className="mt-4">Back to Messages</Button>
        </Link>
      </div>
    )
  }

  const otherUserRole =
    currentUser?.id === conversation.seller_id ? 'buyer' : 'seller'

  return (
    <div className="flex h-screen flex-col space-y-4 rounded-lg border border-gray-200 bg-white">
      {/* Header */}
      <div className="border-b border-gray-200 p-4">
        <Link href="/dashboard/messages" className="text-blue-600 hover:text-blue-700">
          ← Back to Messages
        </Link>
        <p className="mt-2 text-lg font-semibold text-gray-900">
          Conversation with {otherUserRole.charAt(0).toUpperCase() + otherUserRole.slice(1)}
        </p>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto space-y-4 p-4">
        {messages.length === 0 ? (
          <div className="text-center text-gray-500">
            No messages yet. Start the conversation!
          </div>
        ) : (
          messages.map((message) => (
            <div
              key={message.id}
              className={`flex ${
                message.sender_id === currentUser?.id
                  ? 'justify-end'
                  : 'justify-start'
              }`}
            >
              <div
                className={`max-w-xs rounded-lg px-4 py-2 ${
                  message.sender_id === currentUser?.id
                    ? 'bg-blue-600 text-white'
                    : 'bg-gray-100 text-gray-900'
                }`}
              >
                <p>{message.content}</p>
                <p
                  className={`mt-1 text-xs ${
                    message.sender_id === currentUser?.id
                      ? 'text-blue-100'
                      : 'text-gray-500'
                  }`}
                >
                  {new Date(message.created_at).toLocaleTimeString([], {
                    hour: '2-digit',
                    minute: '2-digit',
                  })}
                </p>
              </div>
            </div>
          ))
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Input */}
      <form onSubmit={handleSendMessage} className="border-t border-gray-200 p-4">
        <div className="flex gap-2">
          <Input
            type="text"
            placeholder="Type a message..."
            value={newMessage}
            onChange={(e) => setNewMessage(e.target.value)}
            disabled={isSending}
            className="flex-1"
          />
          <Button type="submit" disabled={isSending || !newMessage.trim()}>
            {isSending ? 'Sending...' : 'Send'}
          </Button>
        </div>
      </form>
    </div>
  )
}
