from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    """Display the CloudTrio project home page."""
    return render_template("index.html")


@app.route("/team")
def team():
    """Display the CloudTrio team members and Scrum roles."""
    return render_template("team.html")


@app.route("/checklist")
def checklist():
    """Display the cloud migration readiness checklist."""
    return render_template("checklist.html")


@app.route("/health")
def health():
    """Return the application's health status."""
    return {
        "status": "healthy",
        "service": "CloudTrio",
    }, 200


if __name__ == "__main__":
    app.run(debug=True)
