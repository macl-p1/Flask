from flask import Flask,render_template, request,redirect,url_for,flash

app = Flask(__name__)
app.secret_key = "flash-messages-secret-key"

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

# flash msg uses session mechanism to store messages that can be retrieved in the next request. 
# It is commonly used to provide feedback to users after form submissions or actions.
# flash message categories can be used to differentiate between different types of messages, such as success, error, warning, or info.
