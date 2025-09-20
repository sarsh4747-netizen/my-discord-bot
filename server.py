# This is a basic web server using Python's built-in http.server module.
# It is a good starting point to verify that your hosting environment is working.

# Import the necessary modules for the server.
import http.server
import socketserver

# Define the port number you want the server to listen on.
# Many hosting platforms, including Railway, use port 8000 by default.
PORT = 8000

# Create a handler class for the HTTP requests.
# This class defines how the server will respond to requests.
class MyRequestHandler(http.server.SimpleHTTPRequestHandler):
    # This method is called when the server receives a GET request.
    def do_GET(self):
        # Set the HTTP response code to 200 (OK).
        self.send_response(200)
        # Set the content type header to text/html.
        self.send_header("Content-type", "text/html")
        self.end_headers()
        # Write the HTML content to the response body.
        self.wfile.write(bytes("<h1>Hello, World!</h1>", "utf-8"))

# Create the server instance.
# It uses the defined port and our custom request handler.
with socketserver.TCPServer(("", PORT), MyRequestHandler) as httpd:
    print("Serving at port", PORT)
    
    # Start the server and keep it running indefinitely.
    # The serve_forever() method will handle incoming requests.
    httpd.serve_forever()
