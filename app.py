from flask import Flask
# creating object of flask and storing it in a variable
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World"

# debugger set to true so we dont need to restart our application after making changes all the time
# and we need to termiante it manually 
if __name__ == "__main__":
    app.run(debug=True)

# What is __name__
# why we need flask , why not some other framework 
# why should we create a virtual env ?
# why we need debugger mode ?

