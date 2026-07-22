import { useState } from 'react'
import { streamChat } from '../api.js'

export default function Chat({ petId = null }) {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [busy, setBusy] = useState(false)

  async function send() {
    if (!input.trim() || busy) return
    const userMsg = { role: 'user', content: input.trim() }
    const history = [...messages, userMsg]
    setMessages([...history, { role: 'assistant', content: '' }])
    setInput('')
    setBusy(true)
    try {
      await streamChat(history, (token) => {
        setMessages((prev) => {
          const copy = [...prev]
          copy[copy.length - 1] = {
            role: 'assistant',
            content: copy[copy.length - 1].content + token,
          }
          return copy
        })
      }, petId)
    } catch (e) {
      setMessages((prev) => [...prev, { role: 'assistant', content: `[Error] ${e.message}` }])
    } finally {
      setBusy(false)
    }
  }

  return (
    <div className="bg-white border border-paw-100 rounded-2xl p-4 shadow-sm flex flex-col h-96">
      <div className="flex-1 overflow-y-auto space-y-2 mb-3">
        {messages.length === 0 && (
          <p className="text-sm text-paw-sub">Ask me anything about pets or adoption 🐶</p>
        )}
        {messages.map((m, i) => (
          <div key={i} className={m.role === 'user' ? 'text-right' : 'text-left'}>
            <span className={`inline-block px-3 py-2 rounded-2xl text-sm ${m.role === 'user' ? 'bg-paw-accent text-white' : 'bg-paw-100'}`}>
              {m.content || '…'}
            </span>
          </div>
        ))}
      </div>
      <div className="flex gap-2">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && send()}
          placeholder="Type a question…"
          className="flex-1 border border-paw-100 rounded-xl px-3 py-2 text-sm"
        />
        <button onClick={send} disabled={busy} className="bg-paw-accent text-white px-4 rounded-xl text-sm disabled:opacity-50">
          Send
        </button>
      </div>
    </div>
  )
}
