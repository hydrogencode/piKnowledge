title: Run background jobs with Celery
keywords: celery arka plan gorevi, asenkron is kuyruk, uzun sureli islem python, task queue
1. Install celery along with a message broker like Redis to pass task messages.
2. Define a task function decorated with @app.task in your Celery app.
3. Call the task with .delay() from your main application to run it in the background.
4. Run a Celery worker process separately to actually execute queued tasks.
Pitfalls: tasks run in a separate process, so they can't directly share in-memory state with the calling application.
