# devops-ci-app

Flask: GET /, GET /health. CI: Pylint, pytest, Docker и GHCR.

Контракт /health: HTTP 200 и JSON со статусом ok.

Точка входа Gunicorn: app.app:app.
