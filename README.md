# BinGo

BinGo is a gamified waste-management platform that rewards people for disposing waste responsibly and helps the community discover nearby dustbins.

---

## Key Features
- Selfie-based proof of waste disposal with automated verification
- Points, streaks, missions and a leaderboard to drive engagement
- Nearby dustbin discovery and user-submitted dustbin locations
- Rewards redemption system backed by a transaction history
- Daily quiz feature and in-app chat/support
- Scalable stack: React (Vite) frontend, Node.js/Express backend, MongoDB, Python AI module for image checks

---

## Quick Start (development)
Prerequisites:
- Node.js (16+), npm
- Python 3.9+ and pip (for AI image verifier)
- MongoDB running locally or a cloud MongoDB URI

1. Client

```bash
cd client
npm install
npm run dev
```

2. Server

```bash
cd server
npm install
npm run dev
```

3. AI / Image Verification (optional local)

```bash
cd ai_backend
python -m pip install -r requirements.txt
python app.py
```

4. Environment variables (example)

Create `.env` files for `server` and `ai_backend` with keys such as:

- `MONGO_URI` — MongoDB connection string
- `VITE_SERVER_URL` — URL of the running backend for the client
- `GOOGLE_API_KEY` — (optional) for generative AI features
- Clerk configuration keys for authentication

---

## Project Structure (high level)
- `client/` — React + Vite frontend
- `server/` — Node.js + Express API and routes
- `ai_backend/` — Python image verification and AI utilities
- `PROJECT_OVERVIEW.txt` — project summary + interview Q&A (added)

See `client/README.md` for a client-specific README and development notes.

---

## Deployment notes
- The server contains a `Procfile` used for simple Heroku-style deployments.
- Ensure `MONGO_URI` and auth keys are set in your hosting environment.

---

## Contributing
- Fork and create feature branches
- Keep changes small and focused; open a PR with a clear description
- Run linters and tests locally before submitting

---

## Interview & Project Prep
This repository already includes `PROJECT_OVERVIEW.txt` with a detailed project summary and a set of interview questions and short answers (MongoDB, tech stack, product questions). Review that file for interview preparation.

---

## License & Contact
This project does not include a license file by default — add a `LICENSE` if you plan to open-source it.

If you want this README to include badges (build, coverage), screenshots, or CI/deploy examples, tell me which services you use and I will add them.
