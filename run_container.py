"""Контейнерный запуск портала.

server.py штатно слушает 127.0.0.1 (локальная учебная основа). Внутри
контейнера это недоступно через публикацию порта Docker, поэтому здесь
поднимаем тот же PortalServer на 0.0.0.0. Проверка Host/Origin в server.py
при этом не меняется: origin всё равно 127.0.0.1:<port>, и браузер на хосте
открывает http://127.0.0.1:<port> — заголовки совпадают.

server.py не изменяется (по правилам проекта).
"""
import sys
from pathlib import Path

import server

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8775
data_dir = Path('/app/runtime')
db = data_dir / 'portal.sqlite3'
web = Path('/app/web')

srv = server.PortalServer(("0.0.0.0", PORT), db, web)
print(f"Учебный портал (контейнер): http://127.0.0.1:{PORT}")
print(f"Окно оператора: http://127.0.0.1:{PORT}/operator")
sys.stdout.flush()
try:
    srv.serve_forever()
except KeyboardInterrupt:
    pass
finally:
    srv.server_close()
