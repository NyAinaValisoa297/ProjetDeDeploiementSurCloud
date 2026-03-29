from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Bonjour</h1><p>Bienvenue sur votre site web</p>"

if __name__ == "__main__":
    app.run(debug=True)

