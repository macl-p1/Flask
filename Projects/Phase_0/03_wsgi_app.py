"""
Step 3: A bare WSGI application.
WSGI is the agreement between a web SERVER (Gunicorn, wsgiref...) and a Python APP (Flask, Django...).

The whole rule:
  app(environ, start_response) -> iterable of bytes
    environ        = dict holding everything about the request
    start_response = function the app calls with (status, headers)

Run:   python 03_wsgi_app.py
Test:  curl -v "http://localhost:8003/anything?x=1"
"""
