import json
import os
import shutil
from pathlib import Path

from flask import Flask, render_template

app = Flask(__name__)
BASE = Path(__file__).parent
DATA, BACKUP = BASE / "projects.json", BASE / "projects.backup.json"
DEFAULTS = {"title": "Untitled project", "status": "", "description": "", "stack": [], "repo_url": "", "type": "Project"}


def read(path):
    items = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(items, list):
        raise ValueError("projects.json must be a list [ ... ]")
    projects = []
    for item in items:
        if not isinstance(item, dict):
            continue
        p = {**DEFAULTS, **item}
        stack = p["stack"] if isinstance(p["stack"], list) else [p["stack"]]
        p["stack"] = [str(s) for s in stack if s]
        p["number"] = f"{len(projects) + 1:02d}"
        projects.append(p)
    return projects


def load_projects():
    """A typo in projects.json never takes the site down: the last good copy is shown."""
    try:
        projects = read(DATA)
    except Exception as error:
        print("Mistake in projects.json:", error)
        return read(BACKUP) if BACKUP.exists() else []
    try:
        shutil.copyfile(DATA, BACKUP)
    except OSError:
        pass
    return projects


def shots(folder, captions):
    """Every image dropped into static/<folder> appears; the file name is its caption."""
    files = sorted(f for f in (BASE / "static" / folder).glob("*") if f.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"})
    if files:
        return [{"file": f"{folder}/{f.name}", "caption": f.stem.replace("-", " ").replace("_", " ").capitalize()} for f in files]
    return [{"file": "", "caption": c} for c in captions]


@app.route("/")
def home():
    galleries = [
        {"id": "wildlife", "title": "A closer look", "accent": "at the wild.",
         "shots": shots("wildlife", ["Quiet among the trees", "A pause on the branch", "Small details, softer light"])},
        {"id": "travel", "title": "The joy of", "accent": "finding a way.",
         "shots": shots("travel", ["Himalayan panorama", "Into the mountain trail", "Let the landscape lead"])},
    ]
    photo = (BASE / "static" / "photo.jpg").exists()
    return render_template("index.html", projects=load_projects(), galleries=galleries, photo=photo)


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
