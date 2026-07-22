export default function PetCard({ pet, onSelect }) {
  return (
    <button
      onClick={() => onSelect?.(pet)}
      className="text-left bg-white border border-paw-100 rounded-2xl overflow-hidden shadow-sm hover:shadow-md transition"
    >
      <img src={pet.photo} alt={pet.name} className="w-full h-40 object-cover" />
      <div className="p-3">
        <div className="flex items-center justify-between">
          <h3 className="font-semibold">{pet.name}</h3>
          <span className="text-xs text-paw-sub capitalize">{pet.species}</span>
        </div>
        <p className="text-sm text-paw-sub">{pet.breed} · {pet.age}</p>
        <div className="mt-2 flex flex-wrap gap-1">
          {(pet.tags || []).slice(0, 3).map((t) => (
            <span key={t} className="text-[11px] bg-paw-100 text-paw-sub px-2 py-0.5 rounded-full">{t}</span>
          ))}
        </div>
      </div>
    </button>
  )
}
