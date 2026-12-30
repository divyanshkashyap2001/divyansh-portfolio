# Divyansh Kashyap | Python Developer & AI/ML Portfolio

A personal developer portfolio built using **Python and Flask**, showcasing my technical skills, projects, education, professional background, and photography.

The portfolio provides a responsive single-page experience with interactive elements, project cards, and image galleries.

## About the Project

This website is my personal portfolio, designed to present my development journey and technical work in a clean and accessible format.

Project information is managed through a JSON file, while gallery images are loaded from local folders.

## Features

- Responsive single-page portfolio.
- Professional introduction and developer profile.
- Skills categorized by technology and domain.
- Project cards dynamically loaded from `projects.json`.
- Downloadable resume.
- Wildlife and travel photography galleries.
- Interactive navigation and visual effects.
- Responsive styling and reduced-motion support.
- Social and contact links.
- Optional profile photograph.
- Automatic backup of valid project data.
- Frontend-based contact form using an email application.

## Technologies Used

| Category | Technologies |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| Data | JSON |
| Development | Git, GitHub |
| Design | Responsive CSS, CSS animations |

## Project Structure

## Project Structure

```text
divyansh_portfolio/
|
|-- app.py
|-- projects.json
|-- requirements.txt
|-- README.md
|-- .gitignore
|
|-- templates/
|   |-- index.html
|
|-- static/
    |-- style.css
    |-- main.js
    |-- Divyansh_Kashyap_Resume.pdf
    |
    |-- travel/
    |   |-- landscape.jpg
    |   |-- mountain.jpg
    |   |-- road.jpg
    |
    |-- wildlife/
        |-- deer.jpg
        |-- forest.jpg
        |-- sparrow.jpg
```
## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/divyanshkashyap2001/divyansh-portfolio.git
cd divyansh-portfolio
```

### 2. Create a virtual environment

```bash
py -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

### 6. Open in browser

```text
http://127.0.0.1:5000
```

## Managing Projects

Project cards are managed through:

```text
projects.json
```

Add or edit project information using JSON objects.

Example:

```json
[
  {
    "title": "Project Name",
    "status": "Personal Project",
    "description": "A short description of the project.",
    "stack": ["Python", "Flask"],
    "repo_url": "https://github.com/username/repository",
    "type": "Web Application"
  }
]
```

Save the file and refresh the portfolio to display updated project information.

## Photography Gallery

Add your photographs to the following folders:

- `static/wildlife/`
- `static/travel/`

Supported image formats:

- JPG
- JPEG
- PNG
- WEBP

Image filenames are used to generate gallery captions.

An optional profile photograph can be added as:

```text
static/photo.jpg
```

## Customization

The main portfolio content and external profile links are maintained in:

- `templates/index.html` — Page content and structure.
- `static/style.css` — Styling, layout and animations.
- `static/main.js` — Client-side interactions.
- `projects.json` — Project information.

## Deployment Notes

For production deployment, use a suitable WSGI server rather than Flask's built-in development server.

Keep Flask debug mode disabled in production and configure the hosting platform according to its deployment requirements.

The contact form currently uses a `mailto` link. It does not provide server-side message processing or email delivery.

## Developer

**Divyansh Kashyap**

Python Developer | AI & Machine Learning

GitHub: [divyanshkashyap2001](https://github.com/divyanshkashyap2001)

Portfolio: [Add your deployed portfolio URL here]

---

*This project is maintained as a personal developer portfolio.*