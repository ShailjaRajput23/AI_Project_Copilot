from flask import Flask, render_template, request, redirect, url_for

from llm import generate_project_plan

from database import (
    create_database,
    save_project,
    get_projects,
    get_project_by_id,
    delete_project,
    search_projects
)

app = Flask(__name__)

# Create database automatically
create_database()


# ==========================
# Home Page
# ==========================
@app.route("/")
def home():
    return render_template("index.html")


# ==========================
# Dashboard
# ==========================
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# ==========================
# About Page
# ==========================
@app.route("/about")
def about():
    return render_template("about.html")


# ==========================
# Generate Project
# ==========================
@app.route("/generate", methods=["POST"])
def generate():

    title = request.form.get("title")
    description = request.form.get("description")
    domain = request.form.get("domain")
    difficulty = request.form.get("difficulty")

    print("\n========== USER INPUT ==========")
    print("Title :", title)
    print("Description :", description)
    print("Domain :", domain)
    print("Difficulty :", difficulty)
    print("================================\n")

    output = generate_project_plan(
        title,
        description,
        domain,
        difficulty
    )

    save_project(
        title,
        description,
        domain,
        difficulty,
        output
    )

    return render_template(
        "project.html",
        title=title,
        output=output
    )


# ==========================
# History Page
# ==========================
@app.route("/history")
def history():

    projects = get_projects()

    return render_template(
        "history.html",
        projects=projects
    )


# ==========================
# View Project
# ==========================
@app.route("/project/<int:project_id>")
def view_project(project_id):

    project = get_project_by_id(project_id)

    if project is None:
        return "Project Not Found"

    return render_template(
        "project.html",
        title=project["title"],
        output=project["generated_plan"]
    )


# ==========================
# Delete Project
# ==========================
@app.route("/delete/<int:project_id>")
def delete(project_id):

    delete_project(project_id)

    return redirect(url_for("history"))


# ==========================
# Search Projects
# ==========================
@app.route("/search")
def search():

    keyword = request.args.get("keyword", "")

    if keyword.strip() == "":
        projects = get_projects()
    else:
        projects = search_projects(keyword)

    return render_template(
        "history.html",
        projects=projects
    )


# ==========================
# Run Application
# ==========================
if __name__ == "__main__":
    app.run(debug=True)