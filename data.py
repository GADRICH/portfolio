# EDIT THIS FILE to change your site content. No other file needs touching.

PROFILE = {
    "name": "Richard Ozoeze",
    "role": "Web Developer & Aspiring Cloud Engineer",
    "tagline": "I build practical web apps and put them live on AWS.",
    "bio": "I design and build web projects with Python, Flask and React, then deploy "
           "and run them myself on AWS. I like clean code, simple tools, and "
           "projects that people actually use.",
    # What Google shows under your name in search results (aim for 120-160 characters).
    "seo_description": "Richard Ozoeze is a web developer and aspiring cloud engineer in Enugu, "
                       "Nigeria, building Python, Flask and React apps and deploying them on AWS.",
    "email": "ozoezegadite@gmail.com",
    "location": "Enugu, Nigeria",
    "city": "Enugu",
    "country_code": "NG",
    "education": "University of Nigeria, Nsukka",
    "status": "Available for projects",
    # Short "right now" facts shown under the homepage intro.
    "now": [
        ("Building", "Flask web apps"),
        ("Learning", "AWS Cloud Practitioner"),
    ],
    "socials": {
        "GitHub": "https://github.com/Gadrich",
        "LinkedIn": "https://linkedin.com/in/richard-ozoeze",
        "WhatsApp": "https://wa.me/2347062486933",
    },
    # "cv": "files/richard-ozoeze-cv.pdf",   # put the file in static/files/ and uncomment
}

SERVICES = [
    ("Web development", "Fast, mobile-friendly sites and apps built with Flask, HTML, CSS and JavaScript."),
    ("Deployment", "Taking your app live on AWS with Nginx, Gunicorn and HTTPS."),
    ("Keeping it running", "Backups to S3, server updates, DNS and fixing things when they break."),
]

SKILLS = {
    "Frontend": ["React", "JavaScript", "HTML & CSS", "Bootstrap 5"],
    "Backend": ["Python", "Flask", "SQLAlchemy", "PostgreSQL", "SQLite", "Celery"],
    "Cloud & ops": ["AWS EC2", "AWS S3", "Linux (Ubuntu)", "Nginx", "Gunicorn", "systemd", "DNS & HTTPS", "Git & GitHub"],
}

PROJECTS = [
    {
        "slug": "deploydiary",
        "title": "DeployDiary",
        "kind": "Blog platform",
        "summary": "A full blog platform I built to learn AWS by running something real on it.",
        "description": "DeployDiary is my blog about cloud and deployment, and the blog itself is the "
                       "project. Anyone can read and comment without an account, and I write, edit and "
                       "moderate everything from my own admin area.",
        "details": [
            "Private admin area with a Markdown editor and cover image uploads",
            "Comments that wait for my approval before they appear",
            "Search across posts, tags and categories",
            "Light and dark mode, with a layout that works on phones",
            "Sitemap, RSS feed and search-friendly post pages",
        ],
        "built_with": "React on the front and a Flask API on the back, with hand-written SQL to "
                      "PostgreSQL on Amazon RDS. S3 stores the site files and images, CloudFront "
                      "delivers them over HTTPS, the API runs on EC2, and Route 53 handles the domain.",
        "lessons": "Getting separate AWS services to work as one site. CloudFront has to send page "
                   "requests to S3 and API requests to EC2, the database must stay private so only "
                   "the server can reach it, and image uploads need exactly the right permissions.",
        "tags": ["React", "Flask", "PostgreSQL", "AWS EC2", "RDS", "S3", "CloudFront", "Route 53"],
        "link": "https://deploydiary.com/",
    },
    {
        "slug": "streetbet",
        "title": "StreetBet",
        "kind": "Web game",
        "summary": "A number-guessing game with Naija flavour and AI rivals who talk back in Pidgin, live on AWS.",
        "description": "I built a game, then put it live on AWS. You pick a number from 1 to 5, back it "
                       "with your naira (play money only, no real betting) and take on three AI rivals "
                       "who talk back in Pidgin: Mama Put, Area Boy and Oga Chairman.",
        "details": [
            "A wallet that keeps what you win, plus a daily bonus",
            "Bank and friend loans for when you go broke",
            "Friends, chat and online duels",
            "20 trophies and leaderboards",
            "Light and dark mode, and guest mode so you can play without signing up",
        ],
        "built_with": "React on the front, Flask and SQLite on the back, running on an AWS EC2 server "
                      "with Nginx, Gunicorn, HTTPS and nightly backups to S3, shipped through GitHub.",
        "lessons": "The hardest parts were not the game rules. They were the things nobody sees: DNS "
                   "that would not resolve, a firewall rule that locked out my own connection, and an "
                   "old server still answering on the same port. Each one taught me more than a "
                   "tutorial could.",
        "tags": ["React", "Flask", "SQLite", "AWS EC2", "S3", "Nginx"],
        "link": "https://9jastreetgame.online/",
    },
    {
        "slug": "business-simulator",
        "title": "Business Simulation Platform",
        "kind": "Web application",
        "summary": "An educational Flask app where secondary school students run a pretend business.",
        "description": "A classroom tool that lets secondary school students make business decisions "
                       "and see the results. Built to make economics and entrepreneurship hands-on.",
        "details": [
            "Separate teacher and admin dashboards",
            "Student notifications and a monthly decision phase",
            "Six Nigerian business types to choose from",
            "A Pidgin mini-game for extra engagement",
        ],
        "tags": ["Flask", "SQLAlchemy", "PostgreSQL", "Celery"],
        "link": "",
    },
    {
        "slug": "portfolio-site",
        "title": "This Portfolio",
        "kind": "Website",
        "summary": "A Flask site with a working contact form, deployed on an Ubuntu EC2 server.",
        "description": "The site you are reading. A small Flask app with a contact form that sends "
                       "email, a light and dark theme, and a responsive layout.",
        "details": [
            "Served by Gunicorn behind Nginx on Ubuntu (AWS EC2)",
            "Kept running with systemd",
            "Code managed in Git",
        ],
        "tags": ["Flask", "AWS EC2", "Nginx", "Git"],
        "link": "",
    },
    {
        "slug": "landing-page",
        "title": "Startup Landing Page",
        "kind": "Website",
        "summary": "A one-page site with a waitlist form, deployed on AWS.",
        "description": "A responsive landing page using Flask and Bootstrap 5, served by Gunicorn "
                       "and Nginx on an Ubuntu EC2 server.",
        "details": [],
        "tags": ["Flask", "Bootstrap", "AWS"],
        "link": "",
    },
]
