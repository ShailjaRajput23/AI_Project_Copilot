import sqlite3

DATABASE_NAME = "project.db"


def get_connection():
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_database():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS projects (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        title TEXT NOT NULL,

        description TEXT NOT NULL,

        domain TEXT NOT NULL,

        difficulty TEXT NOT NULL,

        generated_plan TEXT NOT NULL,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


def save_project(title, description, domain, difficulty, generated_plan):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO projects
    (
        title,
        description,
        domain,
        difficulty,
        generated_plan
    )

    VALUES (?,?,?,?,?)
    """, (
        title,
        description,
        domain,
        difficulty,
        generated_plan
    ))

    conn.commit()
    conn.close()


def get_projects():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM projects
    ORDER BY id DESC
    """)

    projects = cursor.fetchall()

    conn.close()

    return projects


def get_project_by_id(project_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM projects
    WHERE id = ?
    """, (project_id,))

    project = cursor.fetchone()

    conn.close()

    return project


def delete_project(project_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM projects
    WHERE id = ?
    """, (project_id,))

    conn.commit()
    conn.close()


def search_projects(keyword):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM projects

    WHERE

    title LIKE ?
    OR description LIKE ?
    OR domain LIKE ?

    ORDER BY id DESC
    """, (
        f"%{keyword}%",
        f"%{keyword}%",
        f"%{keyword}%"
    ))

    results = cursor.fetchall()

    conn.close()

    return results