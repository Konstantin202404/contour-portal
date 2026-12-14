# Контур — запуск в Docker Compose (инструкция)

## Что внутри
- `server.py` — серверная основа портала (SQLite, вход, сессии, /operator). **Не изменяется.**
- `web/` — интерфейс клиента и оператора.
- `init_db.py` — создание учебной базы при первом старте контейнера (без интерактивного пароля).
- `run_container.py` — запуск сервера внутри контейнера на `0.0.0.0` (server.py слушает 127.0.0.1).
- `Dockerfile`, `compose.yaml`, `.dockerignore` — сборка и запуск.

## Требования
- Docker Desktop (Windows) с Linux-контейнерами, Python 3.10+ не требуется для контейнера.

## Запуск
Вариант 1 — docker compose (если Compose на вашей машине работает стабильно):
```
docker compose up -d --build
```
Вариант 2 — docker run (гарантированный путь на Windows):
```
docker build -t contour-portal:latest .
docker run -d --name contour-portal -p 8775:8775 -v contour_runtime:/app/runtime contour-portal:latest
```
После старта: http://127.0.0.1:8775/ , оператор — http://127.0.0.1:8775/operator
Учётные записи: client-a, client-b, operator. Пароль: задайте `PORTAL_INIT_PASSWORD`
(≥10 символов) или возьмите сгенерированный из первого `docker logs contour-portal`.

## Проверка
```
curl http://127.0.0.1:8775/api/health      # {"ok": true, "mode": "local-training"}
docker ps                                  # контейнер contour-portal Up, 8775->8775
```
Сценарий в браузере:
1. Войти client-a. 2. Создать заявку. 3. Обновить страницу — заявка на месте.
4. client-b не видит чужую заявку. 5. /operator отвечает и меняет статус.

## Данные
SQLite в `/app/runtime` подключён как именованный том `contour_runtime` —
данные сохраняются при перезапуске и пересборке контейнера.
`./runtime` на хосте держать bind-mount не следует: путь с пробелами/кириллицей
на Windows ломает проброс. Используйте именованный том (как в compose.yaml).

## Остановка
```
docker stop contour-portal
# или
docker compose down
```
Удалить контейнер (данные тома останутся): `docker rm -f contour-portal`.
Удалить и данные: `docker volume rm contour_runtime`.

## Перенос на VPS (инструкция, без реального развёртывания)
1. На сервере (Ubuntu) установить Docker и Compose.
2. Скопировать репозиторий (или `git clone`).
3. Задать `PORTAL_INIT_PASSWORD`, выполнить `docker compose up -d --build`.
4. Открыть порт 8775 (или поставить Caddy перед контейнером для HTTPS/домена).
5. Проверить `/api/health` по публичному IP из инкогнито.
Все данные — вымышленные; настоящих персональных данных в портале нет.
