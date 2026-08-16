# -*- coding: utf-8 -*-
import http.server
import socketserver
import socket
import sys

PORT = 8000

class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = dict(http.server.SimpleHTTPRequestHandler.extensions_map)
    extensions_map.update({
        '.webmanifest': 'application/manifest+json',
        '.js': 'text/javascript; charset=utf-8',
        '.html': 'text/html; charset=utf-8',
        '.json': 'application/json; charset=utf-8',
        '.png': 'image/png',
    })

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def log_message(self, fmt, *args):
        pass


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))
        return s.getsockname()[0]
    except Exception:
        return '127.0.0.1'
    finally:
        s.close()


def main():
    socketserver.TCPServer.allow_reuse_address = True
    for port in (PORT, 8080, 8123, 9000):
        try:
            with socketserver.TCPServer(('0.0.0.0', port), Handler) as httpd:
                print('=' * 56)
                print('Приложение «Отчёт по работе» запущено.')
                print()
                print('На телефоне (в той же сети Wi-Fi) откройте в Chrome:')
                print()
                print('    http://{0}:{1}'.format(lan_ip(), port))
                print()
                print('Затем: меню Chrome -> «Добавить на главный экран».')
                print('После установки сервер больше не нужен.')
                print()
                print('Для остановки закройте это окно.')
                print('=' * 56)
                httpd.serve_forever()
                return
        except OSError:
            continue
    print('Ошибка: не удалось запустить сервер (все порты заняты).')
    input('Нажмите Enter для выхода...')


if __name__ == '__main__':
    main()