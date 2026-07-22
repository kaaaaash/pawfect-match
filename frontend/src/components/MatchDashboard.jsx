// The 'wow-factor' stat panel shown on each recommended pet.
function Stat({ label, value }) {
  return (
    <div className="bg-paw-50 rounded-lg px-2 py-1.5 text-center">
      <div className="text-[11px] text-paw-sub">{label}</div>
      <div className="text-sm font-semibold">{value}</div>
    </div>
  )
}

export default function MatchDashboard({ stats }) {
  if (!stats) return null
  const paws = '🐾'.repeat(Math.max(0, Math.round(stats.paw_meter || 0)))
  return (
    <div className="grid grid-cols-3 gap-2 mt-3">
      <Stat label="Compatibility" value={`${stats.compatibility}%`} />
      <Stat label="Paw meter" value={paws || '—'} />
      <Stat label="Monthly" value={`₹${stats.monthly_cost_inr}`} />
      <Stat label="Energy" value={stats.energy} />
      <Stat label="Apartment" value={`${stats.apartment_friendly}%`} />
      <Stat label="Beginner" value={`${stats.beginner_friendly}%`} />
    </div>
  )
}
