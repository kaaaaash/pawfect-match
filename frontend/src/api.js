// Central API helper. In dev, Vite proxies /api to the backend.
const BASE = import.meta.env.VITE_API_BASE || ''

export async function getPets(params = {}) {
  const q = new URLSearchParams(params).toString()
  const r = await fetch(`${BASE}/api/pets${q ? `?${q}` : ''}`)
  if (!r.ok) throw new Error('Failed to load pets')
  return r.json()
}

export async function matchPets(answers) {
  const r = await fetch(`${BASE}/api/match`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(answers),
  })
  if (!r.ok) {
    const detail = await r.json().catch(() => ({}))
    throw new Error(detail.detail || 'Match failed')
  }
  return r.json()
}

// Streams plain-text tokens from the backend and calls onToken for each chunk.
export async function streamChat(messages, onToken, petId = null) {
  const r = await fetch(`${BASE}/api/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ messages, pet_id: petId }),
  })
  const reader = r.body.getReader()
  const decoder = new TextDecoder()
  for (;;) {
    const { done, value } = await reader.read()
    if (done) break
    onToken(decoder.decode(value, { stream: true }))
  }
}
