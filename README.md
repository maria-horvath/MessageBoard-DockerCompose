# Message Board

![CI](https://github.com/maria-horvath/MessageBoard-DockerCompose/actions/workflows/ci.yml/badge.svg)

A simple message board web app built with Python and Flask, storing messages in PostgreSQL.
The whole stack runs in Docker containers orchestrated with Docker Compose, and a GitHub Actions pipeline checks every change.

## Features

- Post messages through a web page
- List all saved messages with timestamps
- Messages persist in a PostgreSQL database (Docker volume)
- App waits for the database to be ready on startup

## Tech stack

- **Backend:** Python 3.11, Flask
- **Database:** PostgreSQL 15
- **Containerization:** Docker, Docker Compose
- **CI:** GitHub Actions (Gitleaks secret detection, Docker build, publish to GitHub Container Registry)


## Project structure

```
.
├── app.py                  # Flask app and API endpoints
├── requirements.txt        # Python dependencies
├── templates/index.html    # Message board page
├── static/style.css        # CSS
├── Dockerfile              # Image for the web app
├── docker-compose.yml      # Web app + PostgreSQL
├── .env.example            # Template for required environment variables
└── .github/workflows/ci.yml
```

## Getting started

**Prerequisites:** Docker and Docker Compose

1. Clone the repository:
   ```bash
   git clone https://github.com/maria-horvath/MessageBoard-DockerCompose.git
   cd MessageBoard-DockerCompose
   ```
2. Create your environment file and set a password:
   ```bash
   cp .env.example .env
   ```
3. Start the stack – either with the prebuilt image from GitHub Container Registry:
   ```bash
   docker compose up
   ```
   or build the image locally from source:
   ```bash
   docker compose up --build
   ```
4. Open http://localhost:5000

To stop: `Ctrl+C`, then `docker compose down` (add `-v` to also delete the database volume).

## API endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET    | `/`      | Message board page |
| POST   | `/write` | Save a message. Body: `{"text": "Hello"}` |
| GET    | `/read`  | List all messages as JSON |

Example:
```bash
curl -X POST http://localhost:5000/write \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello"}'
curl http://localhost:5000/read
```

## CI pipeline

On every pull request and every push to `main`, GitHub Actions:

1. **Secret detection** – scans the full git history with Gitleaks
2. **Build** – verifies that the Docker image builds successfully

When a version tag (e.g. `v1.0.0`) is pushed, the image is also published to
`ghcr.io/maria-horvath/messageboard-dockercompose:<version>`.

Each step only runs if the previous one succeeded.

## Releasing a new version

```bash
git tag -a v1.1.0 -m "Release v1.1.0"
git push origin v1.1.0
```

Then update the image version in `docker-compose.yml`.