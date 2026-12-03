# Run the Project 
python manage.py runserver

# Reporter
![alt text](<Screenshot 2026-12-03 224615-1.png>) ![alt text](<Screenshot 2026-12-03 224750-1.png>)
![alt text](<Screenshot 2026-12-03 224548.png>) ![alt text](<Screenshot 2026-12-03 224603.png>)

# issues:
![alt text](<Screenshot 2026-12-03 220724.png>) ![alt text](<Screenshot 2026-12-03 221403.png>)
![alt text](<Screenshot 2026-12-03 220543.png>) ![alt text](<Screenshot 2026-12-03 220645.png>) ![alt text](<Screenshot 2026-12-03 220606.png>)

# Endpoints
GET /api/issues/ — List issues; filter by ?status=open or find one with ?id=1.
POST /api/issues/ — Validate and save a new issue.
GET /api/reporters/?id=1 — Find a reporter by ID.
POST /api/reporters/ — Validate and save a new reporter.


# Issues:
Added validation to prevent an issue from being created if its reporter ID does not exist.
Removed redundant logic.