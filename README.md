# aletterfor.me 💌

> Write a letter to your future self. It arrives exactly when you want.

A minimal, open-source  repository for Write now, receive later.
No accounts. No distractions. Only you and time.

---

## What it does

- ✍️ Write a letter to yourself (or make it public)
- 📅 Choose when to receive it — 3 months, 6 months, 1 year, or custom
- 📬 Get it delivered to your email exactly on that day
- 🌍 Browse anonymous public letters from strangers

---

## Tech Stack

- **Backend** — Python, FastAPI
- **Database** — SQLite (local) → Neon Postgres (production)
- **Email** — Resend API
- **Scheduler** — APScheduler
- **Frontend** — Vanilla HTML/CSS
- **Hosting** — Railway (backend), Vercel (frontend)

---

## Getting Started (Local)
```bash
git clone https://github.com/yourname/aletterfor-me.git
cd aletterfor-me
cd backend
pip install -r requirements.txt
cp .env.example .env        # add your API keys
python main.py
```

---

## Environment Variables
```
DATABASE_URL=your_neon_postgres_url
RESEND_API_KEY=your_resend_key
```

---

## Roadmap

- [x] Write and schedule a letter
- [x] Email delivery on exact date
- [x] Public letters feed
- [ ] Letters to others (deliver on their birthday etc)
- [ ] Mood + song + snapshot capture at time of writing
- [ ] Voice note letters
- [ ] Mobile app

---

## License

MIT — free to use, fork, build on.

---

## Why I built this

Because I wanted a place to talk to my future self.
No algorithm. No likes. Only a letter and time.
