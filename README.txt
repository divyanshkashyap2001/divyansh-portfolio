DIVYANSH KASHYAP - PYTHON / AI & MACHINE LEARNING PORTFOLIO
==========================================================

OVERVIEW
--------
This repository contains a single-page personal portfolio built with Python
and Flask. It presents the developer's background, skills, projects, education,
photography, and contact details. Portfolio project cards and gallery images
are loaded from local files, so most content updates do not require changing
the application code.


FEATURES
--------
- Responsive, single-page layout with navigation to each portfolio section.
- Introductory profile, animated avatar, social links, and downloadable resume.
- Skills grouped by programming/web, data, machine learning, developer tools,
  and GIS/geography.
- Project cards loaded from projects.json, including project title, type,
  description, status, technology stack, and optional repository URL.
- Wildlife and travel galleries populated automatically from image folders.
- Optional profile photo shown when static/photo.jpg is present.
- Contact links for email, phone, and location. The contact form opens the
  visitor's default email application with the message filled in; it does not
  send or store messages on a server.
- Responsive styling, interactive card/avatar effects, and reduced-motion
  support.
- Automatic backup of valid project data to projects.backup.json.


REQUIREMENTS
------------
- Python 3.9 or newer (Python 3.10+ recommended).
- pip, included with most Python installations.

Python packages are listed in requirements.txt:
- Flask - web application and templating.


LOCAL SETUP (WINDOWS / POWERSHELL)
----------------------------------
1. Open PowerShell in the folder containing app.py:

   cd "C:\path\to\divyansh_portfolio"

2. Create and activate a virtual environment:

   py -m venv .venv
   .\.venv\Scripts\Activate.ps1

   If PowerShell blocks activation, either allow scripts for the current
   terminal with an appropriate execution policy or use the interpreter
   directly in step 3:

   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   .\.venv\Scripts\python.exe app.py

3. Install dependencies:

   python -m pip install -r requirements.txt

4. Start the development server:

   python app.py

5. Open this address in a browser:

   http://127.0.0.1:5000

The app runs with Flask debug mode disabled by default. To enable the
development debugger in PowerShell, set FLASK_DEBUG to 1 for the current
terminal before starting the app:

   $env:FLASK_DEBUG = "1"
   python app.py

Turn it off again with:

   Remove-Item Env:FLASK_DEBUG

Do not enable debug mode on a public or production server.


PROJECT STRUCTURE
-----------------
app.py                       Flask routes and project/gallery loading
projects.json                Editable project-card data
projects.backup.json         Last successfully loaded project data
requirements.txt             Python package requirements
templates/index.html         Main page and Flask/Jinja template
static/style.css             Layout, styling, responsiveness, and animation
static/main.js               Navigation, contact form, and pointer effects
static/Divyansh_Kashyap_Resume.pdf
                             Resume downloaded from the hero section
static/photo.jpg             Optional personal photo (add this file)
static/wildlife/             Wildlife gallery images
static/travel/               Travel gallery images


EDITING PROJECTS
----------------
Edit projects.json. It must contain a JSON list (an array) of project objects.
For example:

[
  {
    "title": "Project title",
    "status": "Personal project",
    "description": "A short explanation of what the project does.",
    "stack": ["Python", "Flask"],
    "repo_url": "https://github.com/username/repository",
    "type": "Web"
  }
]

Available fields:
- title       Project heading. Defaults to "Untitled project".
- status      Short project status displayed beneath the description.
- description Project summary.
- stack       List of technology names; a single string is also accepted.
- repo_url    Optional URL for the repository. If blank or omitted, the card
              links to the portfolio owner's GitHub profile.
- type        Short category label, such as "Web" or "AI Assistant".

Separate objects with commas, but do not add a comma after the final object.
After saving, refresh the page. Projects are numbered in the order they appear.

When valid JSON is loaded, the app copies it to projects.backup.json. If
projects.json contains invalid JSON or cannot be read, the app prints an error
to the server console and attempts to display the last good backup instead.
If there is no backup yet, the project list is empty. Fix the JSON in
projects.json and refresh to restore the current data.


ADDING GALLERY PHOTOS
---------------------
Copy image files into the matching folder:

• Wildlife: static/wildlife/
• Travel:   static/travel/

Supported extensions are .jpg, .jpeg, .png, and .webp (extension matching is
case-insensitive). The app sorts images by filename and uses each filename as
the caption. Hyphens and underscores are converted to spaces, and the first
letter is capitalized. For example:

   quiet-among-the-trees.jpg  ->  Quiet among the trees

If a gallery folder has no supported images, the page displays its built-in
sample captions without image files. Use descriptive filenames for custom
captions.

To show a profile photo, add the file at exactly:

   static/photo.jpg

The image is optional. Without it, the portfolio displays the "DK" monogram.

To replace the resume, overwrite:

   static/Divyansh_Kashyap_Resume.pdf


CUSTOMIZING PAGE CONTENT
------------------------
Most text, section structure, contact details, and external profile links are
in templates/index.html. Update the styles in static/style.css and client-side
interactions in static/main.js. The browser title and description are also in
templates/index.html.

The contact form is intentionally frontend-only: on submit, JavaScript builds
a mailto link addressed to the email configured in the template. A visitor
must have an email application configured, and no server-side form processing
or message delivery is provided.


DEPLOYMENT NOTES
----------------
For production, use a WSGI server rather than Flask's built-in development
server. Gunicorn is one option for Linux/Unix hosting, but it is not included
in requirements.txt because the portfolio application does not import it.
If you choose Gunicorn, install it in the deployment environment:

   python -m pip install gunicorn
   gunicorn app:app

Configure the hosting platform to expose the server on its assigned port and
serve the project files. Keep FLASK_DEBUG unset or set to 0 in production.
The resume and gallery photos are served as static assets, so include them in
the deployment. If you deploy to Windows, use a WSGI server supported by that
host instead of assuming Gunicorn is available there.


TROUBLESHOOTING
---------------
- "ModuleNotFoundError: No module named 'flask'": activate the virtual
  environment and run python -m pip install -r requirements.txt.
- Port 5000 is already in use: stop the other local service or configure a
  different port in the app.run call for local development.
- Projects are missing: check that projects.json is valid JSON and begins
  with [ and ends with ]. Review the server console for a parse error.
- A gallery image is missing: check the folder, supported extension, and
  filename. Refresh after adding the file.
- The contact form does not send: it opens the visitor's email application;
  it is not a backend email service.


LICENSE
-------
No license is specified in this repository. Add a LICENSE file if you want to
grant explicit reuse or distribution permissions.
