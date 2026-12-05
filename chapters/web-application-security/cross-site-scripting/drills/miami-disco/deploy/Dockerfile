FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 PLAYWRIGHT_BROWSERS_PATH=/ms-playwright

WORKDIR /app

# libatomic1 is needed by Playwright and missing from the slim image.
COPY src/requirements.txt .
RUN apt-get update \
    && apt-get install -y --no-install-recommends libatomic1 \
    && pip install --no-cache-dir -r requirements.txt \
    && playwright install --with-deps --only-shell chromium \
    && rm -rf /var/lib/apt/lists/*

# The database starts empty and belongs to the user running the server.
COPY src/core/ .
RUN python manage.py migrate --noinput \
    && useradd --create-home ctf \
    && chown -R ctf /app

ARG FLAG
ENV FLAG=${FLAG}

USER ctf
EXPOSE 8080

# One worker with several threads: the bot loads pages from this same
# server while the /report/ request that started it is still running.
CMD ["gunicorn", "--workers", "1", "--threads", "8", "--timeout", "60", "--bind", ":8080", "core.wsgi"]
