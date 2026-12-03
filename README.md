# Run the Project 
python manage.py runserver

# Reporter
<img width="1041" height="716" alt="Screenshot 2026-12-03 224548" src="https://github.com/user-attachments/assets/3da67710-9ef8-41a8-8b04-5660996c60f3" />

<img width="1121" height="370" alt="Screenshot 2026-12-03 224750" src="https://github.com/user-attachments/assets/e0c00e30-650a-4ddb-83c5-1966315a7a42" />
<img width="922" height="689" alt="Screenshot 2026-12-03 224615" src="https://github.com/user-attachments/assets/4a2dcba5-7e20-4d18-affc-f50417cb9530" />



# issues:
<img width="1000" height="564" alt="Screenshot 2026-12-03 221403" src="https://github.com/user-attachments/assets/be3ef0f4-cd7b-4e40-9b40-552fd125f61a" />
<img width="1117" height="774" alt="Screenshot 2026-12-03 220724" src="https://github.com/user-attachments/assets/cee6c250-bb85-4c1e-a7bc-234b73976349" />

<img width="994" height="752" alt="Screenshot 2026-12-03 220645" src="https://github.com/user-attachments/assets/267fa3b6-29e3-44ae-8c9a-e4dcd5e1c484" />
<img width="984" height="620" alt="Screenshot 2026-12-03 220606" src="https://github.com/user-attachments/assets/50835bb3-f00a-425d-8d28-c1a548d2540d" />


<img width="977" height="800" alt="Screenshot 2026-12-03 202127" src="https://github.com/user-attachments/assets/9c0bfd6a-7283-4c7d-bdc6-6272be6f1cfa" />

# Endpoints
GET /api/issues/ — List issues; filter by ?status=open or find one with ?id=1.
POST /api/issues/ — Validate and save a new issue.
GET /api/reporters/?id=1 — Find a reporter by ID.
POST /api/reporters/ — Validate and save a new reporter.


# Issues:
Added validation to prevent an issue from being created if its reporter ID does not exist.
Removed redundant logic.
