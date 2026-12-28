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

# "images" are files in static/images/ with a short description of each.
# The first one is shown large at the top of the project page.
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
        "images": [
            ("projects/deploydiary-home.webp", "DeployDiary home page"),
            ("projects/deploydiary-post.webp", "A DeployDiary blog post"),
        ],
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
                       "who talk back in Pidgin: Guy Man, Area Boy and Oga Chairman.",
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
        "images": [
            ("projects/streetbet-rivals.webp", "Choosing a rival and a buy-in in StreetBet"),
            ("projects/streetbet-home.webp", "StreetBet welcome page"),
        ],
        "tags": ["React", "Flask", "SQLite", "AWS EC2", "S3", "Nginx"],
        "link": "https://9jastreetgame.online/",
    },
    {
        "slug": "strefia",
        "title": "Strefia",
        "kind": "Educational game",
        "summary": "A free classroom game where students learn economics by running a stall in a Nigerian street market.",
        "description": "Students start with play money and seven market days to grow it. Each morning "
                       "they read the news, buy stock and set a price. Then they watch shoppers choose "
                       "between their stall and their rivals, and find out why in the evening report. "
                       "The name comes from street and afia (or ahia), the Igbo word for market. "
                       "It was called Market Day before.",
        "details": [
            "A 3D street market where shoppers walk up, compare prices and buy",
            "Three products that behave differently: puff-puff, zobo and phone chargers",
            "Computer rivals with their own pricing styles: cheapest, premium and copycat",
            "Evening reports that explain ideas like demand, shortage and competition",
            "A class page where teachers can see each student's decisions",
            "Free lesson pages on demand and supply, inflation and price controls",
        ],
        "built_with": "The game is a React app that runs in the browser, with the market drawn in "
                      "Three.js. Flask handles accounts, pages and saved results, with PostgreSQL on "
                      "Amazon RDS. It runs on EC2 behind Nginx, and CloudFront delivers it over HTTPS.",
        "images": [
            ("projects/strefia-market.webp", "Shoppers choosing between four stalls in Strefia"),
            ("projects/strefia-morning.webp", "Setting a price and buying stock in the morning"),
            ("projects/strefia-evening.webp", "The evening report, explaining what happened and why"),
        ],
        "tags": ["React", "Three.js", "Flask", "PostgreSQL", "AWS EC2", "RDS", "CloudFront", "Nginx"],
        "link": "https://strefia.deploydiary.com/",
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
        "images": [
            ("projects/portfolio-home.webp", "Portfolio home page"),
            ("projects/portfolio-dark.webp", "Projects page in dark mode"),
        ],
        "tags": ["Flask", "AWS EC2", "Nginx", "Git"],
        "link": "",
    },
]

# Old project addresses that may still be in Google or in shared links, and where they go now.
MOVED_PROJECTS = {
    "business-simulator": "strefia",
    "market-day": "strefia",
}
