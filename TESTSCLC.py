from flask import Flask
import json
app = Flask(__name__)

with open("data.json", "r") as file:
    data = json.load(file)

@app.route("/")
def index():
    name = data["candidates"][0]["name"]
    return f"Hello {name}"

if __name__ == "__main__":
    app.run(debug = True)