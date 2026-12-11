from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World"
@app.route("/about")
def about():
    return "Welcome to About page"
@app.route("/users")
def users():
    return "Welcome to users page"\
# dynamic parameter
@app.route("/user/<name>")
def user(name):
    return f"Welcome {name}"
@app.route("/student/<name>/<course>")
def student(name,course):
    return f"{name} is learning {course}"

if __name__ == "__main__":
    app.run(debug=True)

# What is url mapping
# what is routing 
# what is @app.route

# do we need a separate page for all the users ? why not ? 
# how do we use dynamic routing for above problem 
# do we need to send all dynamic params ? what if we forget some ?
# variable name that is being received as dynamic param and what we are 
