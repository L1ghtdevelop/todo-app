FROM python:3.12-slim

WORKDIR /src/app

# Устанавливаем uv (менеджер зависимостей)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Копируем файлы зависимостей сначала (для кэширования слоёв)
COPY pyproject.toml uv.lock ./

# Копируем весь код
COPY . .
# Устанавливаем зависимости (без dev-зависимостей, если нужно)
RUN uv sync --frozen --no-dev


# Открываем порт (предположим, FastAPI на 8000)
EXPOSE 8000

# Запуск приложения
CMD ["uv", "run", "uvicorn", "src.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
