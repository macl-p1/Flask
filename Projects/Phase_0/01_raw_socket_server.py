"""
Step 1: An HTTP server using only a raw TCP socket.
Goal: see that HTTP is just plain text sent over a TCP connection.

Run:   python 01_raw_socket_server.py
Test:  open http://localhost:8001/ in a browser, or:  curl -v http://localhost:8001/hello
"""
import socket 

HOST , PORT = '127.0.0.1', 8001

# socket.socket() creates a new socket using the given address family, socket type and protocol number.
# socket.AF_INET is the address family for IPv4 , socket.SOCK_STREAM is the socket type for TCP (as opposed to UDP).
# creating a TCP socket using IPv4 addressing. This socket will be used to listen for incoming connections from clients. 
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# allow your program to immediately reclaim and reuse a network port right after the program stops or crashes.
# Without it, restarting your server quickly will usually fail with an Address already in use error.
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# bind the socket to the specified host and port, so it can listen for incoming connections on that address.
# traffic arriving at 127.0.0.1:8001 will be handled by this socket
server.bind((HOST, PORT))  

# Start listening for incoming connections.
# 5 = the "backlog": how many connections may wait in line while we are busy
# handling another one. Extra ones are refused.
server.listen(5)

# print msg to terminal so that we know server is running and listening for connections.
print(f"Listening on http://{HOST}:{PORT}")

# Loop forever, accepting connections and handling them one at a time.
while True:
    # wait for a connection, then accept it , return a client socket addr for server and clients address
    conn,addr = server.accept()  

    # recv(4096) reads up to 4096 bytes the client sent us.
    # Network data arrives as raw bytes, so .decode() turns bytes into a str (UTF-8).
    # This string IS the HTTP request: plain text.
    raw = conn.recv(4096).decode()

    # Some clients (e.g. browsers opening a spare connection) connect but send nothing.
    # An empty string is "falsy", so "not raw" is True when nothing was received.
    if not raw:
        # Close this client's connection; we have nothing to answer.
        conn.close()
        # "continue" jumps back to the top of the while loop to wait for the next client.
        continue


    print("-" * 40,"\nRAW REQUEST FORM",addr,"\n",raw)

    # HTTP request is a text string with lines separated by CRLF (\r\n).
    # The first line is the "request line", e.g. "GET /hello HTTP/1.1"
    request_line = raw.split("\r\n")[0]      

    # Split the request line on spaces into 3 parts and unpack them:
    #   method  -> "GET"
    #   path    -> "/hello"
    #   version -> "HTTP/1.1"
    method, path, version = request_line.split(" ")

    # "Routing": choose a response based on the path
    # If the path is exactly "/" (the home page)...
    if path == "/":
        # ...set the status text and the HTML body. We include the method to prove we parsed it.
        status, body = "200 OK", "<h1>Home</h1><p>You sent a " + method + " request.</p>"
    # Otherwise, if the path is "/hello"...
    elif path == "/hello":
        # ...answer with a different body.
        status, body = "200 OK", "<h1>Hello!</h1>"
    # Any other path is unknown to us...
    else:
        # ...so answer "404 Not Found", the standard "this doesn't exist" code.
        status, body = "404 Not Found", "<h1>404 - nothing here</h1>"

    # Building the HTTP response by hand: status line, headers, blank line, body.
    # The parentheses let one long string span several lines; Python joins
    # adjacent string literals together automatically.
    response = (
        # Status line: protocol version + status code + reason, ended by \r\n.
        f"HTTP/1.1 {status}\r\n"
        # Header telling the browser the body is HTML, encoded as UTF-8.
        f"Content-Type: text/html; charset=utf-8\r\n"
        # Header with the body size IN BYTES (not characters, hence .encode() first),
        # so the client knows exactly how much to read.
        f"Content-Length: {len(body.encode())}\r\n"
        # Header saying we'll close the connection after this response.
        f"Connection: close\r\n"
        # An empty line (just \r\n) marks the END of the headers.
        f"\r\n"
        # Everything after the blank line is the body.
        f"{body}"
    )

    # Convert the response string to bytes and send ALL of it to the client.
    # send() might send only part; sendall() keeps going until everything is sent.
    conn.sendall(response.encode())

    # Close this client's connection. The browser now displays the page.
    # The loop goes back to accept() and waits for the next request.
    conn.close()


# CAPITALS by convention are constants, variables that should not change.

# What is Socket ?
# one end of network connection, lowest level networking tool in python , IP + port number 

# Default ports for HHTP is 80 and HTTPS is 443

# loopback address is 127.0.0.1 , only program on our computer can connect to it, not from outside world.

# listening socket in our server is 127.0.0.1:8001 , while client socket of server is provided by server.accept 

