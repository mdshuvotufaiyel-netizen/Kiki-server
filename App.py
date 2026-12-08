from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Kiki Server!"

if __name__ == "__main__":
    app.run()
