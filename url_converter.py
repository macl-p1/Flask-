from flask import Flask
from uuid import UUID

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World"

@app.route("/user/<string:name>")
def user(name):
    return f"Welcome {name}"

@app.route("/price/<float:amount>")
def price(amount):
    return f"Price: {amount}"

@app.route("/files/<path:file_path>")
def files(file_path):
    return file_path

@app.route("/student/<uuid:user_id>")
def student(user_id):
    return str(user_id)

if __name__ == "__main__":
    app.run(debug=True)

# URL converter is used to specify the type of data that a dynamic URL parameter should accept
# use it when we need to accept int , float or path values via url
# path converter allows forward slashes (/) inside the parameter
# 1. URL converters help validate the type of URL parameters during route matching.
# 2. They make dynamic routing easier.
# 3. They prevent URLs with incompatible parameter types from matching a route.
# 4. The default converter is string.
# 5. Flask returns a 404 if no matching route is found.

# what is the diff b/w string and path converter
# why is string converter a default converter 
