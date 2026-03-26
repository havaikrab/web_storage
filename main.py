from http.server import BaseHTTPRequestHandler, HTTPServer

host_name = "localhost"
server_port = 8080

with open('contacts.html', 'r', encoding='utf-8') as file:
    contacts_page = file.read()

class MyServer(BaseHTTPRequestHandler):
    """Сервер интернет-магазина"""

    def do_GET(self) -> None:
        """Метод, возвращающий страницу "контакты" на любой get-запрос"""

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(bytes(contacts_page, "utf-8"))


    def do_POST(self) -> None:
        """Метод обработки post-запросов"""

        content_length = int(self.headers['Content-Length'])
        body = self.rfile.read(content_length)
        print(body)
        self.send_response(200)
        self.end_headers()

if __name__ == '__main__':
    storage_server = HTTPServer((host_name, server_port), MyServer)
    print(f"Server started http://{host_name}:{server_port}")
    try:
        storage_server.serve_forever()
    except KeyboardInterrupt:
        pass
    storage_server.server_close()
    print("Server stopped.")
