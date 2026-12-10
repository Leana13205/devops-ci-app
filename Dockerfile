FROM python:3.12-slim
LABEL org.opencontainers.image.source="https://github.com/Leana13205/devops-ci-app"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd --system --no-create-home app
COPY app ./app
USER app
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--access-logfile", "-", "app.app:app"]
