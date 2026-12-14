FROM python:3.12-slim

WORKDIR /app

COPY server.py check_access.py ./
COPY web ./web
COPY init_db.py run_container.py ./

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

EXPOSE 8775

CMD ["sh", "-c", "python init_db.py /app/runtime && exec python run_container.py 8775"]
