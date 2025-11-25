import socket
import threading
import time

class SimpleWebServer:
    def __init__(self, host='127.0.0.1', port=8080):
        self.host = host
        self.port = port
        self.server_socket = None

    def start(self):
        """Starts the server and listens for incoming connections."""
        # Step 1: Create the socket (The 'Phone' line)
        # AF_INET means we use IPv4, SOCK_STREAM means we use TCP (reliable data)
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Step 2: Set options to prevent "Address already in use" errors if you restart quickly
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        try:
            # Step 3: Bind (Assign the phone number/Port)
            self.server_socket.bind((self.host, self.port))
            
            # Step 4: Listen (Wait for incoming calls)
            self.server_socket.listen(5)
            print(f"[*] Server started on http://{self.host}:{self.port}")
            print("[*] Press Ctrl+C to stop the server.")

            while True:
                # Step 5: Accept connection (Pick up the phone)
                client_sock, client_addr = self.server_socket.accept()
                print(f"[+] Accepted connection from {client_addr[0]}:{client_addr[1]}")
                
                # Step 6: Handle client in a separate thread (Multitasking)
                # This allows us to handle multiple users at the exact same time
                client_handler = threading.Thread(
                    target=self.handle_client,
                    args=(client_sock,)
                )
                client_handler.start()

        except KeyboardInterrupt:
            print("\n[!] Server is shutting down...")
        finally:
            if self.server_socket:
                self.server_socket.close()

    def handle_client(self, client_socket):
        """Handles the HTTP request processing for a single client."""
        try:
            # Step 1: Receive data (Listen to what the browser says)
            # We receive up to 1024 bytes and decode them from binary to text
            request_data = client_socket.recv(1024).decode('utf-8')
            
            if not request_data:
                return

            # Step 2: Parse the request
            # A request looks like: "GET /about HTTP/1.1"
            request_lines = request_data.split('\r\n')
            request_line = request_lines[0]
            
            try:
                method, path, _ = request_line.split()
            except ValueError:
                client_socket.close()
                return

            print(f"    Request: {method} {path}")

            # Step 3: Routing (Decide what to show based on the address)
            if path == '/':
                response_body = self.get_html_content("Home", "Welcome to your Beginner Python Server!")
                response = self.build_response(200, "OK", response_body)

            elif path == '/about':
                response_body = self.get_html_content("About", "This server helps you learn how the web works.")
                response = self.build_response(200, "OK", response_body)

            elif path == '/test/info':
                # NEW: Show the user their own request headers (User-Agent, etc.)
                # This helps you see exactly what your browser sends to us!
                info_text = f"<h3>Your Browser Sent This Data:</h3><pre>{request_data}</pre>"
                response_body = self.get_html_content("Request Info", info_text, color="blue")
                response = self.build_response(200, "OK", response_body)

            elif path == '/test/redirect':
                # NEW: Test a Redirect (HTTP 302)
                # We send a special header 'Location' that tells the browser to go elsewhere
                response = (
                    "HTTP/1.1 302 Found\r\n"
                    "Location: /about\r\n"
                    "Connection: close\r\n"
                    "\r\n"
                )
                print("    -> Redirecting client to /about")

            elif path == '/test/error':
                # NEW: Simulate a Server Error (HTTP 500)
                raise Exception("This is a fake error for testing!")

            elif path == '/api/time':
                json_content = f'{{"time": "{time.ctime()}"}}'
                response = (
                    "HTTP/1.1 200 OK\r\n"
                    "Content-Type: application/json\r\n"
                    f"Content-Length: {len(json_content)}\r\n"
                    "\r\n"
                    f"{json_content}"
                )
            else:
                # 404 Not Found
                response_body = self.get_html_content("404", "Page not found.", color="red")
                response = self.build_response(404, "Not Found", response_body)

            # Step 4: Send the response back
            client_socket.sendall(response.encode('utf-8'))

        except Exception as e:
            # Handle server crashes gracefully
            print(f"[-] Error handling client: {e}")
            error_body = self.get_html_content("500 Error", f"Internal Server Error: {e}", color="red")
            response = self.build_response(500, "Internal Server Error", error_body)
            client_socket.sendall(response.encode('utf-8'))
            
        finally:
            client_socket.close()

    def build_response(self, status_code, status_text, body):
        """Constructs a raw HTTP response string."""
        return (
            f"HTTP/1.1 {status_code} {status_text}\r\n"
            "Content-Type: text/html\r\n"
            f"Content-Length: {len(body)}\r\n"
            "Connection: close\r\n"
            "\r\n"
            f"{body}"
        )

    def get_html_content(self, title, message, color="#333"):
        """A simple helper to generate HTML string."""
        return f"""
        <html>
            <head>
                <title>{title}</title>
                <style>
                    body {{ font-family: sans-serif; text-align: center; margin-top: 50px; background-color: #f4f4f4; }}
                    .container {{ background: white; padding: 50px; border-radius: 10px; display: inline-block; box-shadow: 0 0 10px rgba(0,0,0,0.1); }}
                    h1 {{ color: {color}; }}
                    a {{ text-decoration: none; color: white; background: #007BFF; padding: 8px 15px; border-radius: 5px; margin: 0 5px; }}
                    a:hover {{ background: #0056b3; }}
                    pre {{ text-align: left; background: #eee; padding: 10px; border-radius: 5px; overflow-x: auto; }}
                </style>
            </head>
            <body>
                <div class="container">
                    <h1>{title}</h1>
                    <div>{message}</div>
                    <hr>
                    <nav>
                        <a href="/">Home</a>
                        <a href="/about">About</a>
                        <a href="/test/info">See Headers</a>
                        <a href="/test/redirect">Test Redirect</a>
                        <a href="/test/error">Test Error</a>
                        <a href="/bad-link">Test 404</a>
                    </nav>
                </div>
            </body>
        </html>
        """

if __name__ == "__main__":
    server = SimpleWebServer()
    server.start()