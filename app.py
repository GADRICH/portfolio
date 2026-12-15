import os
import smtplib
from datetime import date
from email.message import EmailMessage
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for, flash, abort

from data import PROFILE, SERVICES, SKILLS, PROJECTS

load_dotenv(Path(__file__).parent / ".env")

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-key")


def send_email(name, email, message):
    """Plain helper function. It has NO @app.route above it."""
    msg = EmailMessage()
    msg["Subject"] = f"Portfolio message from {name}"
    msg["From"] = os.environ["MAIL_USERNAME"]
    msg["To"] = os.environ["MAIL_TO"]
    msg["Reply-To"] = email
    msg.set_content(f"Name: {name}\nEmail: {email}\n\n{message}")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=15) as server:
        server.login(os.environ["MAIL_USERNAME"], os.environ["MAIL_PASSWORD"])
        server.send_message(msg)


@app.context_processor
def inject_profile():
    return {"p": PROFILE, "year": date.today().year}


@app.route("/")
def home():
    return render_template("index.html", services=SERVICES, skills=SKILLS, projects=PROJECTS[:3])


@app.route("/projects")
def projects():
    return render_template("projects.html", projects=PROJECTS)


@app.route("/projects/<slug>")
def project(slug):
    i = next((n for n, x in enumerate(PROJECTS) if x["slug"] == slug), None)
    if i is None:
        abort(404)
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    return render_template("project.html", item=PROJECTS[i], next_item=nxt)


@app.route("/about")
def about():
    return render_template("about.html", skills=SKILLS, projects=PROJECTS)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        if request.form.get("website"):          # hidden spam trap
            return redirect(url_for("contact"))
        if not (name and email and message):
            flash("Please fill in your name, email and message.", "danger")
        else:
            try:
                send_email(name, email, message)
                flash(f"Thank you, {name}! I will get back to you soon.", "success")
                return redirect(url_for("contact"))
            except Exception as e:
                app.logger.error("Email failed: %s", e)
                flash("Sorry, your message could not be sent. Please try again.", "danger")
    return render_template("contact.html")


@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)