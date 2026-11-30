# Fantasy Cricket Final Project

A complete, submission-ready **Fantasy Cricket** desktop application built using Python 3, PyQt5, and SQLite3 according to the Internshala Final Project PDF specifications.

The repository also includes a browser-based version in `index.html`, with the same player catalog, squad rules, and match scoring. The desktop application remains available through `python main.py`.

## Web App (Vercel)

The web version is a static site and does not need a build step or npm dependencies. From the repository root, run `vercel` and follow the prompts, or import the GitHub repository in the Vercel dashboard. Use the repository root as the project root and the **Other** framework preset. Vercel serves `index.html` and `data.json` directly.

The browser version supports player search and role filters, drafting and saving valid 11-player squads, loading saved squads, and calculating scores for all six sample matches. Saved squads use this browser's local storage; they are not shared across browsers or devices.

Run the scoring tests with:

```bash
node --test tests/web-scoring.test.mjs
```

---

## Project Description

Fantasy Cricket is a desktop application where users can create their dream cricket squad of 11 players within a 1000-point budget constraint. The application enforces team composition validation rules, allows saving and loading teams to/from an SQLite3 database, and evaluates real fantasy match scores based on standard batting, bowling, and fielding rules.

---

## Technologies Used

- **Python 3**
- **PyQt5** (GUI Layout & Dialogs)
- **SQLite3** (Relational Database Storage)
- **Qt Designer XML** (`.ui` interface design)

---

## Project Structure

```
FantasyCricket/
│
├── main.py                 # Application entry point
├── fantasy_cricket.py      # PyQt5 GUI MainWindow & EvaluateScoreDialog logic
├── database.py             # Reusable SQLite database CRUD operations
├── scoring.py              # Fantasy score calculation engine
├── fantasy_cricket.ui      # Qt Designer UI layout definition
├── fantasy_cricket.db      # SQLite3 Database file (auto-generated)
├── requirements.txt        # Dependency specification (PyQt5)
├── README.md               # User guide and project documentation
└── data/
    └── sample_data.py      # PDF cricket player dataset
```

---

## Database Tables

The SQLite database (`fantasy_cricket.db`) contains 4 tables:

1. **`players`**: `player` (TEXT PRIMARY KEY), `category` (TEXT), `value` (INTEGER).
2. **`stats`**: `player` (TEXT), `matches` (INTEGER), `runs` (INTEGER), `100s` (INTEGER), `50s` (INTEGER), `value` (INTEGER), `ctg` (TEXT).
3. **`teams`**: `name` (TEXT PRIMARY KEY), `players` (TEXT), `value` (INTEGER).
4. **`match`**: `Match_ID` (TEXT), `Player` (TEXT), `Scored` (INTEGER), `Faced` (INTEGER), `Fours` (INTEGER), `Sixes` (INTEGER), `Bowled` (INTEGER), `Maiden` (INTEGER), `Given` (INTEGER), `Wkts` (INTEGER), `Catches` (INTEGER), `Stumping` (INTEGER), `RO` (INTEGER).

### Exact PDF Player Catalog & Points Values:
- **Batsmen (BAT)**: Kohli (120), Yuvraj (100), Rahane (100), Dhawan (85), Rohit (85), Kedar (90)
- **Bowlers (BWL)**: Ashwin (100), Umesh (110), Bumrah (60), Bhuvneshwar (75)
- **All-Rounders (AR)**: Axar (100), Pandya (75), Jadeja (85)
- **Wicket-Keepers (WK)**: Dhoni (75), Kartick (75)

---

## Fantasy Scoring Rules

### Batting
- **Runs**: 1 point per 2 runs scored (`runs // 2`).
- **Half-Century Bonus**: +5 points for scoring 50–99 runs.
- **Century Bonus**: +10 points for scoring 100+ runs.
- **Strike Rate Bonus**:
  - +2 points for Strike Rate between 80 and 100.
  - +6 points (+2 base + 4 additional) for Strike Rate > 100.
- **Boundaries**: +1 point per four, +2 points per six.

### Bowling
- **Wickets**: 10 points per wicket.
- **3-Wicket Haul**: +5 additional points for 3–4 wickets.
- **5-Wicket Haul**: +10 additional points for 5+ wickets.
- **Economy Rate Bonus** (minimum 1 ball bowled):
  - +10 points for Economy Rate < 2.0.
  - +7 points for Economy Rate between 2.0 and 3.5.
  - +4 points for Economy Rate between 3.5 and 4.5.

### Fielding
- **Catches**: +10 points per catch.
- **Stumpings**: +10 points per stumping.
- **Run Outs**: +10 points per run out.

---

## Installation & Setup

1. Ensure Python 3 is installed.
2. Install dependencies using `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

---

## How to Run

Execute the main entry script from the project root:

```bash
python main.py
```

---

## How to Use the Application

### 1. Creating a New Team
1. Click **Manage Teams -> New Team** (or `Ctrl+N` / Toolbar button).
2. Enter a unique team name in the popup dialog.
3. The category selection and player list will be enabled with 1000 Available Points.

### 2. Selecting Players
1. Select a player category radio button (`BAT`, `BWL`, `AR`, `WK`).
2. Double-click a player name in the left **Available Players** list to add them to your team.
3. Points update dynamically: Available Points decrease and Used Points increase.
4. Double-click a player in the right **Selected Players** list to remove them.

### 3. Team Validation Rules
When saving a team, the application validates:
- Team size must be **exactly 11 players**.
- Budget must **not exceed 1000 points**.
- Must contain **at least 1 Batsman (BAT)**.
- Must contain **at least 1 Bowler (BWL)**.
- Must contain **at least 1 All-Rounder (AR)**.
- Must contain **at least 1 Wicket-Keeper (WK)**.

If any rule is violated, an informative `QMessageBox` pop-up will explain the error.

### 4. Saving & Opening Teams
- Click **Save Team** (`Ctrl+S`) to store your validated squad in the SQLite database.
- Click **Open Team** (`Ctrl+O`) to load any previously saved team for editing.

### 5. Evaluating Fantasy Scores
1. Click **Evaluate Score** (`Ctrl+E`).
2. Select a saved team and a match from the drop-down menus.
3. Click **Calculate Score**.
4. The table displays breakdown points per player and the **TOTAL TEAM SCORE**.
