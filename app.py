import os
import smtplib
from datetime import date
from email.message import EmailMessage
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, Response, render_template, request, redirect, url_for, flash, abort
from werkzeug.middleware.proxy_fix import ProxyFix

from data import PROFILE, SERVICES, SKILLS, PROJECTS, MOVED_PROJECTS

load_dotenv(Path(__file__).parent / ".env")

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-key")
# Trust the X-Forwarded-* headers Nginx sends, so generated URLs use https and the real host.
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

# The site's public address. Override with SITE_URL in .env if the domain ever changes.
# Search engines need one fixed address for canonical links and the sitemap.
SITE_URL = os.environ.get("SITE_URL", "https://www.richieoz.space").rstrip("/")


def site_url():
    return SITE_URL or request.url_root.rstrip("/")


def abs_url(path):
    return site_url() + path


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


def person_schema():
    """schema.org data that tells Google who this site is about."""
    base = site_url()
    return {
        "@type": "Person",
        "@id": base + "/#person",
        "name": PROFILE["name"],
        "url": base + "/",
        "image": abs_url(url_for("static", filename="images/image.jpeg")),
        "jobTitle": PROFILE["role"],
        "description": PROFILE["seo_description"],
        "email": "mailto:" + PROFILE["email"],
        "address": {
            "@type": "PostalAddress",
            "addressLocality": PROFILE["city"],
            "addressCountry": PROFILE["country_code"],
        },
        "alumniOf": {"@type": "CollegeOrUniversity", "name": PROFILE["education"]},
        "knowsAbout": [s for group in SKILLS.values() for s in group],
        "sameAs": [u for n, u in PROFILE["socials"].items() if n != "WhatsApp"],
    }


@app.context_processor
def inject_profile():
    base = site_url()
    graph = [
        {
            "@type": "WebSite",
            "@id": base + "/#website",
            "url": base + "/",
            "name": PROFILE["name"],
            "publisher": {"@id": base + "/#person"},
        },
        person_schema(),
    ]
    return {
        "p": PROFILE,
        "year": date.today().year,
        "site_url": base,
        "canonical": base + request.path,
        "abs_url": abs_url,
        "schema_graph": graph,
        "google_verification": os.environ.get("GOOGLE_SITE_VERIFICATION", ""),
    }


@app.route("/robots.txt")
def robots():
    body = f"User-agent: *\nAllow: /\n\nSitemap: {abs_url(url_for('sitemap'))}\n"
    return Response(body, mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap():
    pages = [url_for("home"), url_for("projects"), url_for("about"), url_for("contact")]
    pages += [url_for("project", slug=x["slug"]) for x in PROJECTS]
    xml = render_template("sitemap.xml", urls=[abs_url(u) for u in pages])
    return Response(xml, mimetype="application/xml")


@app.route("/google0bb6ef9479d7155b.html")
def google_verification_file():
    """Proves to Google Search Console that this site is mine. Keep it, or verification is lost."""
    return Response("google-site-verification: google0bb6ef9479d7155b.html", mimetype="text/html")


@app.route("/favicon.ico")
def favicon():
    return redirect(url_for("static", filename="icons/favicon-48.png"), code=301)


@app.route("/")
def home():
    return render_template("index.html", services=SERVICES, skills=SKILLS, projects=PROJECTS[:3])


@app.route("/projects")
def projects():
    return render_template("projects.html", projects=PROJECTS)


@app.route("/projects/<slug>")
def project(slug):
    if slug in MOVED_PROJECTS:
        return redirect(url_for("project", slug=MOVED_PROJECTS[slug]), code=301)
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