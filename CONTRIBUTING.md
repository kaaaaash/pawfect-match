# Working together

## Branching
- `main` is always deployable.
- Create a branch per task: `git checkout -b feat/quiz-ui`
- Commit small, push, open a Pull Request into `main`.
- One teammate reviews, then merge.

## Suggested first tasks
- **Aaroh:** wire `/match` end-to-end, then Dockerize + deploy.
- **Sinchana:** expand `backend/app/data/pets.json` to 12–15 pets with royalty-free photos; polish the UI.
- **Marvel:** keep `backend/app/prompts.py` as the prompt log; draft Concept Note + Report.

## Don't commit secrets
- `.env` is gitignored. Only edit `.env.example` (no real keys).
