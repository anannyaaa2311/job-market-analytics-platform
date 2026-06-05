from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

@app.route("/jobs")
def get_jobs():
    conn = sqlite3.connect("jobs.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT title, company, location, salary, skills
        FROM jobs
    """)

    rows = cursor.fetchall()

    conn.close()

    jobs = []

    for row in rows:
        jobs.append({
            "title": row[0],
            "company": row[1],
            "location": row[2],
            "salary": row[3],
            "skills": row[4]
        })

    return jsonify(jobs)

if __name__ == "__main__":
    app.run(debug=True)