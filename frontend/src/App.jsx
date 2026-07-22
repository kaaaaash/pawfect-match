import { useEffect, useMemo, useState } from 'react'
import { getPets, matchPets } from './api.js'
import PetCard from './components/PetCard.jsx'
import Quiz from './components/Quiz.jsx'
import MatchResults from './components/MatchResults.jsx'
import Chat from './components/Chat.jsx'

export default function App() {
  const [pets, setPets] = useState([])
  const [view, setView] = useState('home') // home | quiz | results
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [chatPetId, setChatPetId] = useState(null)

  useEffect(() => {
    getPets().then((d) => setPets(d.pets)).catch(() => {})
  }, [])

  const petsById = useMemo(
    () => Object.fromEntries(pets.map((p) => [p.id, p])),
    [pets],
  )

  async function handleQuizComplete(answers) {
    setLoading(true)
    setError('')
    setView('results')
    try {
      setResult(await matchPets(answers))
    } catch (e) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen">
      <header className="px-6 py-4 flex items-center justify-between border-b border-paw-100 bg-white">
        <button onClick={() => setView('home')} className="text-xl font-bold">
          🐾 Pawfect Match
        </button>
        <button
          onClick={() => setView('quiz')}
          className="bg-paw-accent text-white px-4 py-2 rounded-xl text-sm"
        >
          Start matching
        </button>
      </header>

      <main className="max-w-5xl mx-auto px-6 py-8">
        {view === 'home' && (
          <>
            <section className="text-center py-10">
              <h1 className="text-4xl font-bold mb-3">Find your pawfect match</h1>
              <p className="text-paw-sub max-w-xl mx-auto mb-6">
                Answer a few lifestyle questions and our AI recommends the pets that truly fit your life — and explains why.
              </p>
              <button onClick={() => setView('quiz')} className="bg-paw-accent text-white px-6 py-3 rounded-xl">
                Take the lifestyle quiz
              </button>
            </section>
            <h2 className="font-semibold mb-3">Meet some adoptable pets</h2>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              {pets.map((p) => (
                <PetCard key={p.id} pet={p} onSelect={() => { setChatPetId(p.id); setView('results') }} />
              ))}
            </div>
          </>
        )}

        {view === 'quiz' && <Quiz onComplete={handleQuizComplete} />}

        {view === 'results' && (
          <div className="grid md:grid-cols-3 gap-6">
            <div className="md:col-span-2">
              {loading && <p className="text-paw-sub">Finding your matches… 🐾</p>}
              {error && (
                <div className="bg-red-50 border border-red-200 text-red-700 rounded-xl p-4 text-sm">
                  {error}
                </div>
              )}
              {!loading && !error && (
                <MatchResults result={result} petsById={petsById} onAskAbout={setChatPetId} />
              )}
            </div>
            <div>
              <h3 className="font-semibold mb-2">Ask the assistant</h3>
              <Chat petId={chatPetId} />
            </div>
          </div>
        )}
      </main>
    </div>
  )
}
