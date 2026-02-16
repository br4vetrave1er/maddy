# Docker Setup

Maddy is containerized for easy deployment.

## Components

The `docker-compose.yml` stack includes:

1.  **Agent (Maddy)**:
    - Runs the core LangGraph logic and FastAPI server.
    - Exposes API on port `1055`.
    - Mounts local source code for development (`/app`).

2.  **Open WebUI**:
    - Provides the user interface (ChatGPT-like).
    - Exposed on port `3000`.
    - Connects to Maddy via internal Docker network (`http://agent:1055/v1`).
    - **Note**: Runs in offline mode (`HF_HUB_OFFLINE=1`) by default to prevent large model downloads on startup.

## Running the Application

### Start
To start the entire stack:

```bash
docker compose up -d
```

### Logs
To view logs for Maddy (backend):

```bash
docker compose logs -f agent
```

To view logs for Open WebUI (frontend):

```bash
docker compose logs -f open-webui
```

### Rebuild
If you add dependencies to `requirements.txt`, rebuild the agent:

```bash
docker compose up -d --build agent
```
