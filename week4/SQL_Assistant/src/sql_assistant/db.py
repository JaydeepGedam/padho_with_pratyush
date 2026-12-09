import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[2] / "company.db"

SCHEMA = """
CREATE TABLE Department (
    dept_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    location TEXT
);
CREATE TABLE Employee (
    emp_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    dept_id INTEGER REFERENCES Department(dept_id),
    salary REAL,
    hire_date TEXT
);
CREATE TABLE Projects (
    project_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    dept_id INTEGER REFERENCES Department(dept_id),
    budget REAL,
    lead_emp_id INTEGER REFERENCES Employee(emp_id)
);
"""

SEED = """
INSERT INTO Department VALUES
    (1, 'Engineering', 'Bangalore'),
    (2, 'Sales', 'Mumbai'),
    (3, 'HR', 'Pune'),
    (4, 'Finance', 'Delhi');
INSERT INTO Employee VALUES
    (1, 'Asha Rao', 1, 185000, '2019-03-12'),
    (2, 'Rohan Mehta', 1, 162000, '2020-07-01'),
    (3, 'Priya Nair', 1, 210000, '2017-11-20'),
    (4, 'Vikram Shah', 2, 130000, '2021-01-15'),
    (5, 'Neha Iyer', 2, 145000, '2018-06-30'),
    (6, 'Arjun Patel', 3, 98000, '2022-02-10'),
    (7, 'Meera Joshi', 4, 175000, '2016-09-05'),
    (8, 'Karan Singh', 4, 152000, '2020-10-18'),
    (9, 'Sneha Kulkarni', 1, 138000, '2023-04-03'),
    (10, 'Ravi Kumar', 2, 121000, '2022-08-22');
INSERT INTO Projects VALUES
    (1, 'Chatbot Platform', 1, 500000, 3),
    (2, 'Data Warehouse', 1, 350000, 2),
    (3, 'Mobile App', 1, 280000, 9),
    (4, 'Q3 Sales Push', 2, 120000, 5),
    (5, 'Hiring Portal', 3, 60000, 6),
    (6, 'Audit Automation', 4, 200000, 7),
    (7, 'Budget Forecasting', 4, 150000, 8),
    (8, 'Partner Outreach', 2, 90000, 4);
"""


def init_db(path: Path = DB_PATH) -> None:
    """Create and seed the company DB if it does not exist yet."""
    if path.exists():
        return
    with sqlite3.connect(path) as conn:
        conn.executescript(SCHEMA + SEED)
    conn.close()


def get_readonly_connection(path: Path = DB_PATH) -> sqlite3.Connection:
    """Open the DB in SQLite read-only mode."""
    init_db(path)
    return sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)
