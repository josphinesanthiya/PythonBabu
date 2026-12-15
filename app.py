from flask import Flask
app=Flask(__name__)
@app.route("/")
def home():
  return "<h1>College FAQ Helper<h1><p>ltworks.</p>"
@app.route("/about")
def about():
  return "<h1>About</h1><p>This is a simple FAQ helper for college students.</p><p>builts by Josphine.</p>"
@app.route("/welcome")
def welcome():
     return "<h1>Welcome</h1><p>Welcome to the College FAQ Helper!</p>"
if __name__=="__main__":
  app.run(debug=True)