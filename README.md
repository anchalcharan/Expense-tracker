## Expense Tracker (Python CLI)

This is a small command–line expense tracker written in Python.  
Users can:

- log daily expenses
- categorize expenses (for example: Food, Transport, Entertainment)
- set monthly budgets per category
- see total spending for a given month
- compare spending vs. budget for each category
- receive alerts when they are close to or over their budget

The focus is on clean Python code, SQL/ORM usage, and straightforward evaluation for internship screening.

---

### 1. Prerequisites

- **Python**: 3.10 or higher (3.11 recommended)
- **Pip**: installed and on your PATH

Optional:

- **Docker**: if you prefer running the app in a container.

---

### 2. Setup and Running the Application (Local Python)

From the project root (the folder containing `app.py`):

1. **Create a virtual environment (recommended)**

   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # on Windows
   # or
   source .venv/bin/activate  # on macOS / Linux
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the CLI application**

   ```bash
   python app.py
   ```

On first run, a SQLite file `expense_tracker.sqlite3` will be created in the project directory and default categories such as “Food”, “Transport”, and “Entertainment” will be inserted automatically.

---

### 3. Using the CLI

After starting `python app.py` you will see a menu similar to:

1. **Add expense**
2. **Set / update monthly budget**
3. **View monthly report**
4. **Exit**

- **Add expense**
  - Enter the date (press Enter to use today).
  - Enter the amount (positive number).
  - Choose a category from the list or create a new one.
  - Optionally add a short note.
  - The system will check the budget for that category in that month and display alerts:
    - when you exceed the budget
    - when you are near the limit (about 10% of budget remaining)

- **Set / update monthly budget**
  - Choose a category.
  - Choose year and month (defaults to the current year/month if you press Enter).
  - Enter the budget amount.
  - You can create or update budgets separately for different months.

- **View monthly report**
  - Select year and month.
  - The program will show:
    - total spending in that month
    - a table with per–category spending, budget, remaining amount, and status
    - any active alerts (over budget or near limit)

---

### 4. Database / ORM Details

- SQLite database file: `expense_tracker.sqlite3`
- ORM: **SQLAlchemy**
- Main models:
  - `Category`: holds category names (e.g., Food, Transport, Entertainment).
  - `Budget`: per–category, per–month budget with fields `(category_id, year, month, amount)`.
  - `Expense`: records each expense entry `(category_id, amount, spending_date, optional note)`.

The SQL/ORM logic lives in:

- `db.py`: database engine and session factory
- `models.py`: SQLAlchemy ORM models
- `services.py`: business logic for adding expenses, managing budgets, aggregating monthly totals, and building alerts

---

### 5. Running via Docker

If you have Docker installed, you can build and run the application without installing Python locally.

1. **Build the image**

   ```bash
   docker build -t expense-tracker .
   ```

2. **Run the container**

   ```bash
   docker run -it --rm -v "%cd%:/app" expense-tracker
   ```

   On macOS / Linux:

   ```bash
   docker run -it --rm -v "$(pwd):/app" expense-tracker
   ```

   Notes:
   - `-it` gives you an interactive terminal for the CLI.
   - `-v` mounts the current folder into the container so that the SQLite database file is persisted on your machine.

---

### 6. Manual Test Steps (for Evaluators)

You can use the following simple scenarios to validate the application.

- **Test 1 – Basic expense logging**
  1. Start the application.
  2. Choose “Add expense”.
  3. Use today’s date, amount `100`, category `Food`, note `Lunch`.
  4. Exit and re–run. Add another expense in the same category.
  5. Choose “View monthly report” for the current month and verify that total and category totals match what you entered.

- **Test 2 – Budget and alert when near limit**
  1. Start the application.
  2. Choose “Set / update monthly budget”.
  3. Select category `Entertainment`, month and year of your choice, and set budget `1000`.
  4. Add expenses in `Entertainment` (e.g., `900` and then `50`).
  5. After the second expense, the application should warn that you are near the limit (about 10% remaining).

- **Test 3 – Budget exceeded**
  1. With the same budget as above, add another `200` to `Entertainment`.
  2. Confirm that the CLI displays an alert that the budget has been exceeded.
  3. Open the monthly report and check that the status for that category is “Over budget”.

- **Test 4 – Multiple months**
  1. Set a budget for `Food` in two different months (e.g., January and February).
  2. Add expenses in different months using custom dates.
  3. Run the monthly report for each month separately and verify that totals and budgets are isolated per month.

These scenarios cover:

- logging expenses
- SQL/ORM operations
- monthly aggregation
- comparison of spending vs budget
- custom alerts near/over the budget threshold

---

### 7. Notes and Possible Extensions

- Email notifications or sharing expenses with a group (Splitwise–style) are not implemented, but the current structure (`services.py`) makes it straightforward to plug in:
  - additional alert channels (e.g., email, messaging)
  - more complex reporting or a web/UI layer on top of the same database
- The CLI is intentionally minimal so that the focus is on the Python and database logic.


