import ReadinessMeter from './ReadinessMeter.jsx'
import MatchDashboard from './MatchDashboard.jsx'

export default function MatchResults({ result, petsById, onAskAbout }) {
  if (!result) return null
  const { matches = [], readiness, not_recommended = [], note } = result

  return (
    <div className="space-y-5">
      <ReadinessMeter readiness={readiness} />

      {note && <p className="text-sm text-paw-sub italic">{note}</p>}

      <div className="space-y-4">
        {matches.map((m) => {
          const pet = petsById[m.id] || {}
          return (
            <div key={m.id} className="bg-white border border-paw-100 rounded-2xl p-4 shadow-sm">
              <div className="flex gap-4">
                {pet.photo && (
                  <img src={pet.photo} alt={m.name} className="w-24 h-24 rounded-xl object-cover" />
                )}
                <div className="flex-1">
                  <div className="flex items-center justify-between">
                    <h3 className="font-semibold text-lg">{m.name}</h3>
                    <span className="text-sm font-bold text-paw-accent">{m.fit_score}% fit</span>
                  </div>
                  <p className="text-sm text-paw-sub">{pet.breed} · {pet.age}</p>
                  <ul className="list-disc pl-5 mt-1 text-sm">
                    {(m.reasons || []).map((r, i) => <li key={i}>{r}</li>)}
                  </ul>
                </div>
              </div>
              <MatchDashboard stats={m.stats} />
              <button
                onClick={() => onAskAbout?.(m.id)}
                className="mt-3 text-sm text-paw-accent hover:underline"
              >
                Ask about {m.name} →
              </button>
            </div>
          )
        })}
      </div>

      {not_recommended.length > 0 && (
        <div className="bg-paw-50 border border-paw-100 rounded-2xl p-4">
          <h3 className="font-semibold mb-2">Why not these?</h3>
          <ul className="list-disc pl-5 text-sm text-paw-sub">
            {not_recommended.map((n) => (
              <li key={n.id}><span className="font-medium text-paw-ink">{n.name}</span> — {n.reason}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}
