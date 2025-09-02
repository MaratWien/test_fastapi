from celery import Celery

# celery -A app.tasks._celery:celery_app worker --loglevel=INFO --pool=solo
# celery -A app.tasks._celery:celery_app flower
celery_app = Celery(
    "tasks",
    broker="redis://localhost:6379",
    include=["app.tasks.tasks"]
)
