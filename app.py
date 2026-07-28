from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/team", methods=["GET", "POST"])
def team():
    skill = ""
    if request.method == "POST":
        skill = request.form.get("skill", "")
    return render_template("team.html", skill=skill)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
