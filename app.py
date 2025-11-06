from http.server import SimpleHTTPRequestHandler, HTTPServer

PORT = 8080

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        message = "<h1>¡Hola Mundo desde el contenedor de Angel! 🐳</h1>"
        self.wfile.write(message.encode("utf-8"))

if __name__ == "__main__":
    print(f"Servidor corriendo en el puerto {PORT}...")
    server = HTTPServer(("0.0.0.0", PORT), Handler)
    server.serve_forever()
