from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

host_name = "localhost"
server_port = 8080

with open('contacts.html', 'r', encoding='utf-8') as file:
    contacts_page = file.read()

class MyServer(BaseHTTPRequestHandler):
    """Сервер интернет-магазина"""

    def __create_response(self) -> dict:

        result = {'content': None, 'type': 'text/html'}
        if self.path.strip('/')[0: 6] == 'static':
            try:
                with open(self.path.strip('/'), 'r', encoding='utf-8') as static:
                    result['content'] = static.read()
            except FileNotFoundError:
                self.send_error(404, "File not found")
            content_type = self.path.split('.')[-1]
            if content_type == 'css':
                result['type'] = 'text/css'
            if content_type == 'js':
                result['type'] = 'application/javascript'
            if content_type == 'svg':
                result['type'] = 'image/svg+xml'
        elif self.path.strip('/')[0: 7] == 'catalog':
            with open('catalog.html', 'r', encoding='utf-8') as page:
                result['content'] = page.read()
        elif self.path.strip('/')[0: 8] == 'category':
            with open('category.html', 'r', encoding='utf-8') as page:
                result['content'] = page.read()
        elif self.path.strip('/')[0: 9] == 'main_page':
            with open('main_page.html', 'r', encoding='utf-8') as page:
                result['content'] = page.read()
        else:
            with open('contacts.html', 'r', encoding='utf-8') as page:
                result['content'] = page.read()
        return result



    def do_GET(self, ) -> None:
        """Метод, возвращающий страницу "контакты" на любой get-запрос"""

        response = self.__create_response()
        self.send_response(200)
        self.send_header("Content-type", response.get('type'))
        self.end_headers()
        self.wfile.write(bytes(response.get('content'), "utf-8"))



    def do_POST(self) -> None:
        """Метод обработки post-запросов"""

        content_length = int(self.headers['Content-Length'])
        body = self.rfile.read(content_length)
        body_str = body.decode('utf-8')
        result = dict()
        for k, v in parse_qs(body_str).items():
            result[k] = v[0]
        print(result)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(bytes(contacts_page, "utf-8"))

if __name__ == '__main__':
    storage_server = HTTPServer((host_name, server_port), MyServer)
    print(f"Server started http://{host_name}:{server_port}")
    try:
        storage_server.serve_forever()
    except KeyboardInterrupt:
        pass
    storage_server.server_close()
    print("Server stopped.")
