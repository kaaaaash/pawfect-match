import { useState } from 'react'

const QUESTIONS = [
  { key: 'home_type', label: 'Where do you live?', options: ['apartment', 'house', 'farm'] },
  { key: 'occupation', label: 'Your daily situation?', options: ['wfh', 'office', 'student'] },
  { key: 'daily_time', label: 'Time for a pet each day?', options: ['<1h', '1-3h', '3h+'] },
  { key: 'experience', label: 'Pet experience?', options: ['first-time', 'some', 'expert'] },
  { key: 'budget', label: 'Monthly budget?', options: ['low', 'medium', 'high'] },
  { key: 'pet_preference', label: 'Dog or cat?', options: ['dog', 'cat', 'either'] },
  { key: 'activity_level', label: 'Your activity level?', options: ['low', 'medium', 'high'] },
]

export default function Quiz({ onComplete }) {
  const [step, setStep] = useState(0)
  const [answers, setAnswers] = useState({})
  const q = QUESTIONS[step]

  function pick(value) {
    const next = { ...answers, [q.key]: value }
    setAnswers(next)
    if (step + 1 < QUESTIONS.length) {
      setStep(step + 1)
    } else {
      onComplete(next)
    }
  }

  return (
    <div className="max-w-lg mx-auto bg-white border border-paw-100 rounded-2xl p-6 shadow-sm">
      <div className="h-1.5 bg-paw-100 rounded-full mb-6">
        <div
          className="h-1.5 bg-paw-accent rounded-full transition-all"
          style={{ width: `${((step + 1) / QUESTIONS.length) * 100}%` }}
        />
      </div>
      <p className="text-sm text-paw-sub mb-1">Question {step + 1} of {QUESTIONS.length}</p>
      <h2 className="text-xl font-semibold mb-5">{q.label}</h2>
      <div className="grid gap-2">
        {q.options.map((opt) => (
          <button
            key={opt}
            onClick={() => pick(opt)}
            className="w-full text-left px-4 py-3 rounded-xl border border-paw-100 hover:border-paw-accent hover:bg-paw-accentSoft capitalize transition"
          >
            {opt}
          </button>
        ))}
      </div>
    </div>
  )
}
