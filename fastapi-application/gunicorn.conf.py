# Адрес и порт, на котором слушает Gunicorn
bind = "0.0.0.0:8000"

# Класс воркера (ASGI)
worker_class = "uvicorn.workers.UvicornWorker"

# Количество воркеров: 2*CPU+1, но для контейнера часто 2-4
workers = 4

# Таймауты
timeout = 60
graceful_timeout = 30
keepalive = 5

# Логи в stdout/stderr (чтобы было видно в docker logs)
accesslog = "-"
errorlog = "-"
loglevel = "info"

# Перезапуск воркера при утечке памяти (опционально)
max_requests = 1000
max_requests_jitter = 100

# Не менять текущую директорию (важно для импортов)
chdir = "/app"
