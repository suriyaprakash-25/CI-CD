# CI-CD

A minimal Flask web app used to practise continuous deployment, with a Render blueprint and a Dockerfile.

## Overview

This is a small practice repository. It contains a one-route Flask application and the configuration needed to deploy it on [Render](https://render.com) as a Python web service. When the repository is connected to Render, each push to `main` can trigger a new build and deploy, which is the CI/CD workflow this repo was made to try out.

There is no application logic beyond a single page that returns a success message.

## What is in the repo

| File | Purpose |
| --- | --- |
| [app.py](app.py) | Flask app with one route (`/`) that returns the text "CI/CD Demo Successful ... hello everyone". Runs on `0.0.0.0:5000` when started directly. |
| [requirements.txt](requirements.txt) | Python dependencies: `flask` and `gunicorn` (unpinned). |
| [render.yaml](render.yaml) | Render blueprint: a web service named `cicd-demo`, Python runtime, build with `pip install -r requirements.txt`, start with `gunicorn app:app`. |
| [Dockerfile](Dockerfile) | Builds an `nginx:alpine` image that copies the repository into the nginx web root. See the note below. |

## Deployment flow

```mermaid
flowchart LR
    A["git push to main"] --> B["Render (render.yaml)"]
    B --> C["pip install -r requirements.txt"]
    C --> D["gunicorn app:app"]
    D --> E["GET / returns the demo message"]
```

## Tech stack

| Layer | Technologies |
| --- | --- |
| Application | Python, Flask |
| WSGI server | Gunicorn |
| Hosting config | Render blueprint (`render.yaml`) |
| Container | Docker (`nginx:alpine` base) |

## Getting started

### Run locally

Prerequisite: Python 3.

```bash
git clone https://github.com/suriyaprakash-25/CI-CD.git
cd CI-CD
pip install -r requirements.txt
python app.py
```

Open `http://localhost:5000` to see the message. To run it the same way Render does (Gunicorn is Unix-only, so use Linux, macOS or WSL):

```bash
gunicorn app:app
```

### Deploy on Render

1. Push the repository to GitHub.
2. In Render, create a new Blueprint from the repository; Render reads [render.yaml](render.yaml) and creates the `cicd-demo` web service.
3. Later pushes to the connected branch trigger automatic redeploys.

No environment variables are required.

## Limitations

- **The Dockerfile does not run the Flask app.** It serves the repository's files as static content with nginx, so a container built from it would not execute `app.py`. To containerise the Flask app, the image would need a Python base, `pip install -r requirements.txt` and a Gunicorn start command.
- There is no GitHub Actions workflow and there are no tests; the "CI/CD" part relies on Render's automatic deploys.
- Dependencies are not pinned to versions.

## Author

Built by [Suriyaprakash](https://github.com/suriyaprakash-25).
