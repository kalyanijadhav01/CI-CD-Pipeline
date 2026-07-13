from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello DevOps! Welcome to my CI/CD Pipeline Project."

@app.route("/about")
def about():
    return "This project demonstrates CI/CD using GitHub Actions."

if __name__ == "__main__":
    app.run(debug=True)