from flask import Flask,render_template,request

app = Flask(__name__)

@app.route("/")
def home(): 
    name = "Gaurav"
    age = 21
    return render_template("index.html", name=name , age=age)

if __name__ == "__main__":
    app.run(debug=True)