КОНТУР — ИСХОДНИКИ ПРАКТИКИ (сборка для передачи)

Назначение: клиентский портал вымышленной студии «Контур».
Клиент входит, создаёт заявки и переписывается с оператором; оператор видит
все учебные заявки и меняет статусы (new -> in_progress -> done).

Состав репозитория:
- server.py — серверная основа (Python + SQLite), НЕ изменяется
- check_access.py — 16 автотестов серверной основы
- web/ — index.html, app.js, style.css (клиент), operator.html, operator.js (оператор)
- brief.txt, API.txt, Проверки.txt, AGENTS.md — требования и проверки
- Запустить.cmd — запуск локально (python server.py)
- init_db.py, run_container.py — для контейнерного запуска
- Dockerfile, compose.yaml, .dockerignore — сборка и запуск в Docker

Локальный запуск (без Docker):
    python server.py
    Адрес: http://127.0.0.1:8775  (оператор: /operator)
    При первом запуске задаётся учебный пароль от 10 символов.

Запуск в Docker:
    docker build -t contour-portal:latest .
    docker run -d --name contour-portal -p 8775:8775 -v contour_runtime:/app/runtime contour-portal:latest

Тесты серверной основы:
    python check_access.py        # 16 проверок во временной базе

Данные: runtime/ (SQLite). В репозиторий и Git не входит, при контейнере — том contour_runtime.
Секретов нет: портал внешних API и моделей не вызывает.
Доступы и пароли вымышленные; настоящие персональные данные не использовать.
