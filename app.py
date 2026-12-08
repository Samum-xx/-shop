from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs


class ContactsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # читаем страницу «Контакты» из файла
        with open("contacts.html", "r", encoding="utf-8") as file:
            html = file.read()

        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

    def do_POST(self):
        # принимаем данные формы и печатаем их в консоль
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8")
        data = parse_qs(body)

        print("Получен POST-запрос:")
        for key, value in data.items():
            print(f"{key}: {value[0]}")

        # после приёма данных снова показываем страницу «Контакты»
        self.do_GET()


server = HTTPServer(("localhost", 8080), ContactsHandler)
print("Сервер запущен на http://localhost:8080")
server.serve_forever()
