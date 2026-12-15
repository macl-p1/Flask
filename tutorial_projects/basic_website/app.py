from flask import Flask, render_template, abort

app = Flask(__name__)

COURSES = [
    {"id": 1, "title": "Python Basics", "level": "Beginner", "duration": "4 weeks", "price": 0,
     "description": "Learn variables, loops, functions and data structures from scratch.",
     "topics": ["Variables & types", "Control flow", "Functions", "Lists & dicts"]},
    {"id": 2, "title": "Flask Web Development", "level": "Intermediate", "duration": "6 weeks", "price": 49,
     "description": "Build web apps with routes, Jinja2 templates and forms.",
     "topics": ["Routing", "Jinja2 templates", "Forms", "Deployment"]},
    {"id": 3, "title": "HTML & CSS", "level": "Beginner", "duration": "3 weeks", "price": 0,
     "description": "Structure and style modern, responsive web pages.",
     "topics": ["Semantic HTML", "Flexbox", "Grid", "Responsive design"]},
    {"id": 4, "title": "SQL & Databases", "level": "Intermediate", "duration": "5 weeks", "price": 39,
     "description": "Design schemas and query data with SQL.",
     "topics": ["SELECT & filtering", "Joins", "Schema design", "Indexes"]},
]


@app.route("/")
def home():
    return render_template("index.html", courses=COURSES[:3])


@app.route("/courses")
def courses():
    return render_template("courses.html", courses=COURSES)


@app.route("/courses/<int:course_id>")
def course_detail(course_id):
    course = next((c for c in COURSES if c["id"] == course_id), None)
    if course is None:
        abort(404)
    return render_template("course_detail.html", course=course)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True)
