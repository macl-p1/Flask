from flask import Flask,render_template, request,redirect,url_for,flash,session

app = Flask(__name__)
app.secret_key = "flash-messages-secret-key"

@app.route("/login")
def login():
    session["username"] = "Gaurav"
    return "You are logged in as Gaurav"

@app.route("/dashboard")
def dashboard():
    if "username" in session:
        username = session["username"]
        return f"Welcome {username} to your dashboard"
    else:
        return redirect(url_for("login"))

@app.route("/logout")
def logout():
    session.pop("username", None)
    return "You are logged out"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact", methods=["GET","POST"])
def contact():
    if request.method == 'POST':
        name = request.form.get("name","").strip()
        email = request.form.get("email","").strip()
        age = request.form.get("age","").strip()

        errors = False
        if not name:
            flash("Name is Required","error")
            errors = True
        if not email:
            flash("Email is Required","error")
            errors = True
        if not age:
            flash("Age is Required","error")
            errors = True
        elif not age.isdigit():
            flash("Age Must be a Number","error")
            errors = True

        if not errors:
            flash(f"Thanks {name} for registering with us. Your age is {age} and email is {email}.","success")
            return redirect(url_for("contact"))
    return render_template("contact.html")

@app.route("/success")
def success():
    return "Registration Successful"

if __name__ == "__main__":
    app.run(debug=True)


# why do we need secret keys to setup ssessions in flask?
# what are cookies and sessions in flask?
