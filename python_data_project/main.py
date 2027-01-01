import csv
import sqlite3
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import requests

ROOT = Path(__file__).resolve().parent
DB = ROOT / "project.db"
CSV_FILE = ROOT / "users.csv"
CHART_FILE = ROOT / "student_averages.png"
OPEN_LIBRARY = "https://openlibrary.org/search.json"

# Sample student marks used for a local run when no API is selected.
SAMPLE_STUDENTS = [
    {"name": "Aarav", "scores": {"Math": 88, "English": 82, "Science": 91,
        "History": 78, "Computer": 95, "Physics": 86, "Chemistry": 89}},
    {"name": "Priya", "scores": {"Math": 94, "English": 91, "Science": 90,
        "History": 88, "Computer": 97, "Physics": 92, "Chemistry": 93}},
    {"name": "Rahul", "scores": {"Math": 76, "English": 84, "Science": 79,
        "History": 81, "Computer": 88, "Physics": 74, "Chemistry": 80}},
]


def init_db():
    with sqlite3.connect(DB) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
            email TEXT, age INTEGER)""")
        con.execute("""CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL,
            author TEXT, year INTEGER, book_key TEXT UNIQUE)""")
        con.execute("""CREATE TABLE IF NOT EXISTS student_scores(
            id INTEGER PRIMARY KEY AUTOINCREMENT, student_name TEXT NOT NULL,
            subject TEXT NOT NULL, score REAL NOT NULL)""")


def import_users():
    if not CSV_FILE.exists():
        print("users.csv not found.")
        return
    count = 0
    with CSV_FILE.open(encoding="utf-8-sig", newline="") as f, sqlite3.connect(DB) as con:
        reader = csv.DictReader(f)
        if not reader.fieldnames or not {"name", "email", "age"}.issubset(reader.fieldnames):
            raise ValueError("CSV headers must be name,email,age")
        for row in reader:
            name = (row.get("name") or "").strip()
            if name:
                age = int(row["age"]) if (row.get("age") or "").strip() else None
                con.execute("INSERT INTO users(name,email,age) VALUES(?,?,?)",
                            (name, row.get("email", "").strip(), age))
                count += 1
    print(f"Imported {count} users into project.db")


def search_books():
    query = input("Book title/author/keyword: ").strip()
    if not query:
        return
    response = requests.get(OPEN_LIBRARY, params={"q": query, "limit": 5}, timeout=15)
    response.raise_for_status()
    books = response.json().get("docs", [])
    with sqlite3.connect(DB) as con:
        for book in books:
            title = book.get("title", "Unknown title")
            authors = ", ".join((book.get("author_name") or [])[:3]) or "Unknown author"
            year, key = book.get("first_publish_year"), book.get("key")
            print(f"- {title} | {authors} | {year or 'Year unknown'}")
            if key:
                con.execute("""INSERT INTO books(title,author,year,book_key) VALUES(?,?,?,?)
                    ON CONFLICT(book_key) DO UPDATE SET title=excluded.title,
                    author=excluded.author, year=excluded.year""",
                    (title, authors, year, key))
    print(f"Found {len(books)} books; saved to database.")


def normalize(payload: Any):
    if isinstance(payload, dict):
        for key in ("students", "data", "results", "records"):
            if isinstance(payload.get(key), list):
                payload = payload[key]
                break
    if not isinstance(payload, list):
        raise ValueError("API response must contain a list of student records.")
    rows = []
    for item in payload:
        if not isinstance(item, dict):
            continue
        name = item.get("student_name") or item.get("name") or item.get("student")
        scores = item.get("scores") or item.get("marks") or item.get("subjects")
        if name and isinstance(scores, dict):
            for subject, score in scores.items():
                try:
                    rows.append((str(name), str(subject), float(score)))
                except (TypeError, ValueError):
                    continue
        elif name and item.get("subject") and isinstance(item.get("score"), (int, float)):
            rows.append((str(name), str(item["subject"]), float(item["score"])))
    if not rows:
        raise ValueError("No scores found. Check the API JSON format in README.md.")
    return rows


def load_scores():
    print("Student data source:")
    print("1. Use the sample hardcoded data (SAMPLE_STUDENTS)")
    print("2. Fetch student data from an API URL")
    source = input("Choose 1 or 2 [1]: ").strip() or "1"

    if source == "2":
        url = input("Student scores API URL: ").strip()
        if not url:
            print("No API URL entered; returning to menu.")
            return
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        payload = response.json()
        print("Loaded student scores from API.")
    elif source == "1":
        payload = SAMPLE_STUDENTS
        print("Loaded sample data from SAMPLE_STUDENTS.")
    else:
        print("Choose 1 or 2.")
        return

    rows = normalize(payload)
    with sqlite3.connect(DB) as con:
        con.execute("DELETE FROM student_scores")
        con.executemany(
            "INSERT INTO student_scores(student_name,subject,score) VALUES(?,?,?)", rows
        )
        results = con.execute("""SELECT student_name, AVG(score)
            FROM student_scores GROUP BY student_name ORDER BY AVG(score) DESC""").fetchall()

    print("\nStudent averages:")
    for name, average in results:
        print(f"{name}: {average:.2f}")

    if results:
        names, values = zip(*results)
        plt.figure(figsize=(9, 5))
        bars = plt.bar(names, values)
        plt.title("Student Average Scores")
        plt.xlabel("Student")
        plt.ylabel("Average score")
        plt.ylim(0, max(100, max(values) + 10))
        plt.xticks(rotation=20, ha="right")
        for bar, value in zip(bars, values):
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
                     f"{value:.1f}", ha="center", va="bottom")
        plt.tight_layout()
        plt.savefig(CHART_FILE, dpi=150)
        plt.close()
        print(f"Chart saved as {CHART_FILE.name}")


def show_users():
    with sqlite3.connect(DB) as con:
        rows = con.execute("SELECT id,name,email,age FROM users ORDER BY id").fetchall()
    if not rows:
        print("No users. Import users.csv first.")
    for row in rows:
        print(row)


def main():
    init_db()
    while True:
        print("\n=== Student & Library Data Project ===")
        print("1 Import CSV users | 2 Search Open Library | 3 Student scores + chart")
        print("4 Show users | 5 Exit")
        choice = input("Select: ").strip()
        try:
            if choice == "1":
                import_users()
            elif choice == "2":
                search_books()
            elif choice == "3":
                load_scores()
            elif choice == "4":
                show_users()
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Choose 1-5.")
        except (requests.RequestException, ValueError, OSError, sqlite3.Error) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
