"""Инициализация учебной базы при первом старте контейнера.

server.py при отсутствии базы спрашивает пароль интерактивно (getpass),
что в контейнере без TTY невозможно (EOFError). Этот хелпер создаёт базу
заранее со случайным (или заданным) учебным паролем из переменной
PORTAL_INIT_PASSWORD. Значение выводится один раз при создании — сохраните
его отдельно; в код и Git пароль не попадает.
"""
import os
import secrets
import sys
from pathlib import Path

import server


def main():
    data_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('/app/runtime')
    db = data_dir / 'portal.sqlite3'
    if db.exists():
        print('База уже существует, инициализация не требуется:', db)
        return 0
    password = os.environ.get('PORTAL_INIT_PASSWORD') or secrets.token_urlsafe(12)
    if len(password) < 10:
        print('PORTAL_INIT_PASSWORD должен быть не короче 10 символов', file=sys.stderr)
        return 1
    data_dir.mkdir(parents=True, exist_ok=True)
    server.initialize(db, password)
    print('База создана:', db)
    print('УЧЕБНЫЙ ПАРОЛЬ (учётные записи client-a, client-b, operator):', password)
    print('Сохраните пароль отдельно. В этот вывод он попал один раз.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
