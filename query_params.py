from flask import Flask , request

app = Flask(__name__)

@app.route("/")
def home():
    return "Home Page"
@app.route("/search")
def search():
    name = request.args.get("name","Guest")
    course = request.args.get("course","Python")
    return f"Hello, {name}! You are enrolled in {course}."

if __name__ == "__main__":
    app.run(debug=True)


# what is query params
# What is the need of default params
# What does ? and & tell us about query params key value pairs
