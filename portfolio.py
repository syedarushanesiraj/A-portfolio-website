from flask import Flask, render_template, request, redirect, url_for, flash
import csv, os

app = Flask(__name__)
app.secret_key = "dev-key"

@app.route("/")
def index():
    projects = [
        {"title": "Project A", "description": "Project A description", "link": "#"},
        {"title": "Project B", "description": "Project B description", "link": "#"}
    ]
    return render_template("index.html", projects=projects)

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form["name"]
    email = request.form["email"]
    message = request.form["message"]

    os.makedirs("data", exist_ok=True)
    file_path = "data/contacts.csv"

    new_file = not os.path.exists(file_path)
    with open(file_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["name", "email", "message"])
        writer.writerow([name, email, message])

    return render_template("thanks.html", name=name)

if __name__ == "__main__":
    app.run(debug=True)
