from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

HOST_NAME = "localhost"
SERVER_PORT = 8080


class MyServer(BaseHTTPRequestHandler):

    def _read_page(self, filename):
        # Чтение файла с помощью контекстного менеджера
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()

    def _send_html(self, html, status=200):
        self.send_response(status)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(bytes(html, "utf-8"))

    def do_GET(self):
        path = urlparse(self.path).path
        if path in ("/", "/index/"):
            filename = "index.html"
        elif path == "/catalog/" or path == "/category_1/":
            filename = "category_1.html"
        elif path == "/orders/":
            filename = "orders.html"
        elif path == "/contacts/":
            filename = "contacts.html"
        else:
            filename = "404.html"
            self._send_html(self._read_page(filename), status=404)
            return
        self._send_html(self._read_page(filename))

    def do_POST(self):
        content_length = int(self.headers["Content-Length"])
        body = self.rfile.read(content_length).decode("utf-8")
        data = parse_qs(body)
        print("Получен POST-запрос:")
        for key, value in data.items():
            print(f"  {key}: {value[0]}")
        self._send_html(self._read_page("contacts.html"))


if __name__ == "__main__":
    web_server = HTTPServer((HOST_NAME, SERVER_PORT), MyServer)
    print("Сервер запущен http://%s:%s" % (HOST_NAME, SERVER_PORT))

    try:
        web_server.serve_forever()
    except KeyboardInterrupt:
        pass

    web_server.server_close()
    print("Сервер остановлен.")
