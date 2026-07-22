function Bar({ label, value }) {
  return (
    <div className="mb-2">
      <div className="flex justify-between text-sm">
        <span className="text-paw-sub">{label}</span>
        <span className="font-medium">{value}/100</span>
      </div>
      <div className="h-2 bg-paw-100 rounded-full">
        <div className="h-2 bg-paw-accent rounded-full" style={{ width: `${value}%` }} />
      </div>
    </div>
  )
}

export default function ReadinessMeter({ readiness }) {
  if (!readiness) return null
  return (
    <div className="bg-white border border-paw-100 rounded-2xl p-5 shadow-sm">
      <h3 className="font-semibold mb-3">Your Adoption Readiness</h3>
      <Bar label="Time" value={readiness.time} />
      <Bar label="Budget" value={readiness.budget} />
      <Bar label="Experience" value={readiness.experience} />
      <div className="mt-3 pt-3 border-t border-paw-100">
        <Bar label="Overall" value={readiness.overall} />
      </div>
    </div>
  )
}
