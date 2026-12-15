"""
Step 2: The same idea using Python's built-in http.server.
The library parses the raw text for you; you still do routing, forms and responses yourself.

Run:   python 02_http_server.py
Test:
  curl -v "http://localhost:8002/greet?name=Ajay"
  curl -v -X POST -d "name=Ajay&age=21" http://localhost:8002/submit
  curl -v http://localhost:8002/api/status
  curl -v http://localhost:8002/old-page        (a redirect)
"""
