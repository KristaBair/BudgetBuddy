# Budget Buddy 💰

A simple, practical web app for managing your money using the **50/30/20 budgeting rule**. Enter your monthly income, input your actual spending, and get instant AI-powered recommendations to help you stay on track.

---

## What It Does

- **Calculates** your ideal budget split based on your income
- **Compares** your actual spending to the 50/30/20 rule
- **Gives suggestions** on where you're overspending or undersaving
- **Saves** your budget plans so you can track them over time
- **Shows** all saved budgets on a dashboard with expandable AI suggestions

---

## The 50/30/20 Rule

| Category | % of Income | Examples |
|----------|-------------|---------|
| **Needs** | 50% | Rent, groceries, utilities, bills |
| **Wants** | 30% | Dining out, entertainment, subscriptions |
| **Savings** | 20% | Emergency fund, retirement, debt repayment |

**Example:** $3,000/month → $1,500 needs · $900 wants · $600 savings

---

## Pages

| Route | Description |
|-------|-------------|
| `/` | Home page — overview and quick start |
| `/budget` | Create a budget — enter income & spending, get suggestions |
| `/dashboard` | View all saved budgets with AI recommendations |

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.11 + Flask |
| Frontend | HTML, CSS, Vanilla JavaScript |
| Icons | Font Awesome 6 (CDN) |
| Storage | JSON file (`budgets.json`) |
| Production server | Gunicorn |
| Deployment | Replit Autoscale |

---

## Project Structure

```
budget-buddy/
├── main.py              # Flask app — all routes and budget logic
├── requirements.txt     # Python dependencies
├── budgets.json         # Saved budget data
├── templates/
│   ├── index.html       # Home / landing page
│   ├── budget.html      # Budget creation form
│   └── dashboard.html   # Saved budgets dashboard
└── static/
    └── style.css        # Shared base styles
```

---

## Running Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the app**
   ```bash
   python3 main.py
   ```

3. **Open in browser**
   ```
   http://localhost:5000
   ```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Home page |
| `GET` | `/budget` | Budget form |
| `POST` | `/budget` | Submit a budget, returns JSON with suggestions |
| `GET` | `/dashboard` | Dashboard page |
| `GET` | `/api/budgets` | Returns all saved budgets as JSON |

### POST `/budget` — Example Response

```json
{
  "status": "success",
  "data": {
    "income": 3000,
    "allocation": {
      "needs": 1500,
      "wants": 900,
      "savings": 600
    },
    "goals": "Build a $6,000 emergency fund",
    "suggestions": [
      "Your needs spending is within a healthy range.",
      "Great control on discretionary spending!",
      "Solid savings plan! You're meeting or exceeding the 20% rule."
    ]
  }
}
```

---

## Deployment

The app is configured for **Replit Autoscale** using Gunicorn:

```
gunicorn --bind 0.0.0.0:${PORT:-80} main:app
```

The `PORT` environment variable is set automatically by Replit in production. Locally, the app defaults to port `5000`.

---

## Dependencies

```
flask       # Web framework
gunicorn    # Production WSGI server
pdfkit      # PDF generation (available, not yet active)
```

---

*Built with Python and Flask · &copy; 2025 Budget Buddy*
