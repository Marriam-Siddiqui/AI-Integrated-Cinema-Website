# AI-Integrated Cinema Website

A small full-stack cinema website prototype with movie browsing, informational pages, and a chat-style assistant for sample movie genres and showtimes.

## Features

- React pages for home, movies, an assistant, about, and contact.
- Django REST endpoints for a sample movie list and assistant responses.
- A lightweight scikit-learn Naive Bayes intent classifier trained from in-file examples.
- Vite development server with React Router.

The assistant uses a small hard-coded movie catalogue and local sample training data. It does not call an external AI service or provide live cinema schedules.

## Technology

- Frontend: React 19, React Router, Vite, Axios
- Backend: Python, Django, Django REST Framework, NumPy, scikit-learn
- Development: npm and Django's development server

## Requirements

- Python 3.10 or newer
- Node.js 20 or newer with npm

The backend does not currently include a dependency lockfile or `requirements.txt`; install the packages used by the project explicitly.

## Setup and run

From the repository root, install the backend packages and start Django:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install Django djangorestframework django-cors-headers numpy scikit-learn
python manage.py migrate
python manage.py runserver
```

In a second terminal, install and start the frontend:

```powershell
npm ci
npm run dev
```

Open the local URL printed by Vite. The frontend calls the Django API at `http://127.0.0.1:8000`.

## API

- `GET /api/movies/` returns the sample movie list.
- `POST /api/chat/` accepts a JSON `message` and returns a sample assistant response.

## Project layout

```text
api/          Django REST endpoints and sample movie data
cinema_ai/    Django project configuration
src/          React pages and components
manage.py     Django management entry point
```

## Development

Run the frontend linter with `npm run lint`. Backend tests can be run with `python manage.py test`.

This repository is a learning prototype, not a production booking or recommendation service. Configure Django's secret key, debug mode, allowed hosts, and API access appropriately before deploying.
