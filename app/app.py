"""HTTP-интерфейс учебного приложения."""
from flask import Flask, jsonify

VERSION = "1.1.0-Lebedeva"


def create_app():
    """Создаёт Flask-приложение."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """Возвращает состояние процесса."""
        return jsonify(status="ok")

    @application.get("/")
    def index():
        """Возвращает версию приложения."""
        return jsonify(service="devops-ci-app", version=VERSION, status="running")

    return application


app = create_app()
