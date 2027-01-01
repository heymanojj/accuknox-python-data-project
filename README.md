# AccuKnox Assignment — Manoj Madar

- **Assignment 1 (Python + SQLite project):** this repository — code in `python_data_project/`, run instructions and output screenshots below.
  - Task 4, most complex Python code I have written: this project, `python_data_project/main.py`.
  - Task 5, most complex database code I have written: Varli Site Manager (Firebase database with access rules) — https://varli-site-manager.pages.dev/ — and the SQLite code in this project.
- **Assignment 2 (LLM questions):** [ASSIGNMENT_2_LLM.md](ASSIGNMENT_2_LLM.md)
- **Assignment 3 (proud project):** [ASSIGNMENT_3_PROUD_PROJECT.md](ASSIGNMENT_3_PROUD_PROJECT.md)

**AI use declaration:** I used an AI assistant for guidance, documentation formatting, checking outputs, fixing the local student-API demo setup, and uploading to GitHub. The project, answers and video explanation are presented by me, and I can explain them.

---

# Student and Library Data Project

## Project overview

A menu-driven Python application that works with CSV files, an SQLite database, the Open Library Search API, and student marks. It can:

- import user details from a CSV file;
- search for books and save the results;
- load student marks from sample data or a JSON API;
- calculate each student's average marks and create a bar chart.

## 1. Open the project

1. Download and extract the ZIP file.
2. Open VS Code.
3. Select **File → Open Folder** and choose the extracted `MANOJ` folder.
4. Open the integrated terminal using **Ctrl + `**.

The folder layout is:

```text
MANOJ/
├── README.md
└── python_data_project/
    ├── main.py
    ├── requirements.txt
    ├── users.csv
    ├── students.json
    ├── README.md
    └── python_data_project/screenshots/
```

## 2. Install and run

Run these commands in the VS Code terminal, one at a time:

```bash
cd python_data_project
pip install -r requirements.txt
python main.py
```

On Windows, if `python` is not recognised, try `py main.py`.

Python 3.10 or newer is recommended. An internet connection is needed for book searches and API-based student data.

## 3. Use the program

When the program starts, a menu is displayed:

| Option | What it does |
|---|---|
| 1 | Imports users from `users.csv` into the database. |
| 2 | Searches for books using Open Library and saves the results. |
| 3 | Loads student marks, calculates averages, and creates a chart. |
| 4 | Displays users stored in the database. |
| 5 | Exits the program. |

The SQLite database (`project.db`) and chart (`student_averages.png`) are created in this project folder when needed.

## 4. Student marks: sample data or API

Choose option `3` from the menu. Then:

- Enter `1` to use the sample records currently defined in `SAMPLE_STUDENTS` in `main.py`.
- Enter `2` to enter the URL of a JSON API that provides student marks.

The application calculates the average for each student, prints the results, and saves `student_averages.png`.

### Expected API data

The API should return a JSON list in either of these formats.

**One record per student:**

```json
[
  {
    "name": "Asha",
    "scores": {
      "Math": 90,
      "English": 85,
      "Science": 92
    }
  }
]
```

**One record per subject:**

```json
[
  {"student_name": "Asha", "subject": "Math", "score": 90},
  {"student_name": "Asha", "subject": "English", "score": 85}
]
```

The API can also place the list inside a `students`, `data`, `results`, or `records` field. The exact URL and field names depend on the API specified for the assignment. If your course provides a particular API, use that API's URL and check its response format before running this option.

**Important:** `SAMPLE_STUDENTS` is local demonstration data. Choosing option `1` does not fetch live information. To use live data, choose option `2` and provide the assignment API URL.



### Run the student API locally

No public student-scores API was provided in the problem statement, so this project includes `students.json`. Serve it as a local API and use option 2:

```bash
python -m http.server 8765
```

Then run `python main.py`, choose `3`, choose `2`, and enter:

```text
http://127.0.0.1:8765/students.json
```

The program fetches the JSON over HTTP, calculates each student's average, saves the scores in SQLite, and creates `student_averages.png`.

## 5. Troubleshooting

- **`python` is not recognised:** try `py main.py` or check that Python is installed and added to PATH.
- **Package installation fails:** check your internet connection and run `python -m pip install -r requirements.txt`.
- **Book search fails:** check your internet connection; the book search uses the Open Library API.
- **Student API request fails:** check that the URL is correct and that the API is reachable.
- **No student marks found:** compare the API's JSON response with the examples above. The field names and structure must be supported by the program.

## References

- [Python documentation](https://docs.python.org/3/)
- [SQLite documentation](https://docs.python.org/3/library/sqlite3.html)
- [Requests documentation](https://requests.readthedocs.io/)
- [Matplotlib documentation](https://matplotlib.org/stable/contents.html)
- [Open Library Search API](https://openlibrary.org/developers/api)

## 6. Output screenshots

![CSV import and book search](python_data_project/screenshots/1-csv-import-and-book-search.png)

![Student averages and chart](python_data_project/screenshots/2-student-averages-and-chart.png)

![Show users and exit](python_data_project/screenshots/3-show-users-and-exit.png)

![Student averages chart](python_data_project/screenshots/4-student-averages-chart.png)
