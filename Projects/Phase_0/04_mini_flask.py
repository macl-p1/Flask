"""
Step 4: Build a tiny "Flask" on top of WSGI.
This is the bridge to Phase 1. Once this makes sense, Flask stops being magic.

Run:   python 04_mini_flask.py
Test:
  curl http://localhost:8004/
  curl http://localhost:8004/user/ajay
  curl -X POST -d "msg=hi" http://localhost:8004/echo
  curl -v http://localhost:8004/echo        (GET is not allowed -> 405)
  curl -v http://localhost:8004/nope        (404)
"""
