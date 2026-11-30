"""
Sample Data for Fantasy Cricket Application.
Contains exact PDF player catalog, statistics, and 6 distinct match performance datasets.
Budget: 1000 points.
"""

# Player catalog with exact PDF names, categories, and values
SAMPLE_PLAYERS = [
    # Batsmen (BAT)
    ("Kohli", "BAT", 120),
    ("Yuvraj", "BAT", 100),
    ("Rahane", "BAT", 100),
    ("Dhawan", "BAT", 85),
    ("Rohit", "BAT", 85),
    ("Kedar", "BAT", 90),

    # Bowlers (BWL)
    ("Ashwin", "BWL", 100),
    ("Umesh", "BWL", 110),
    ("Bumrah", "BWL", 60),
    ("Bhuvneshwar", "BWL", 75),

    # All-Rounders (AR)
    ("Axar", "AR", 100),
    ("Pandya", "AR", 75),
    ("Jadeja", "AR", 85),

    # Wicket-Keepers (WK)
    ("Dhoni", "WK", 75),
    ("Kartick", "WK", 75)
]

# Overall career stats matching exact PDF entries
SAMPLE_STATS = [
    # player, matches, runs, 100s, 50s, value, ctg
    ("Kohli", 189, 8257, 30, 45, 120, "BAT"),
    ("Yuvraj", 304, 8701, 14, 52, 100, "BAT"),
    ("Rahane", 90, 2962, 3, 24, 100, "BAT"),
    ("Dhawan", 139, 5674, 17, 29, 85, "BAT"),
    ("Rohit", 224, 9115, 29, 43, 85, "BAT"),
    ("Kedar", 73, 1389, 2, 6, 90, "BAT"),

    ("Ashwin", 111, 675, 0, 1, 100, "BWL"),
    ("Umesh", 75, 110, 0, 0, 110, "BWL"),
    ("Bumrah", 64, 19, 0, 0, 60, "BWL"),
    ("Bhuvneshwar", 114, 535, 0, 1, 75, "BWL"),

    ("Axar", 38, 181, 0, 0, 100, "AR"),
    ("Pandya", 54, 957, 0, 4, 75, "AR"),
    ("Jadeja", 165, 2296, 0, 12, 85, "AR"),

    ("Dhoni", 350, 10773, 10, 73, 75, "WK"),
    ("Kartick", 94, 1752, 0, 9, 75, "WK")
]

# Distinct match datasets for Match 1 through Match 6
# Format per row: (Match_ID, Player, Scored, Faced, Fours, Sixes, Bowled, Maiden, Given, Wkts, Catches, Stumping, RO)

SAMPLE_MATCH_DATA = [
    # --- MATCH 1 ---
    ("Match 1", "Kohli", 102, 110, 8, 2, 0, 0, 0, 0, 1, 0, 0),
    ("Match 1", "Yuvraj", 45, 50, 4, 1, 12, 0, 15, 1, 0, 0, 0),
    ("Match 1", "Rahane", 68, 75, 6, 0, 0, 0, 0, 0, 1, 0, 0),
    ("Match 1", "Dhawan", 55, 60, 7, 1, 0, 0, 0, 0, 0, 0, 0),
    ("Match 1", "Rohit", 85, 80, 9, 3, 0, 0, 0, 0, 0, 0, 0),
    ("Match 1", "Kedar", 32, 25, 3, 1, 18, 0, 16, 1, 0, 0, 0),
    ("Match 1", "Ashwin", 12, 10, 1, 0, 60, 1, 38, 3, 0, 0, 0),
    ("Match 1", "Umesh", 4, 5, 0, 0, 54, 1, 45, 2, 0, 0, 0),
    ("Match 1", "Bumrah", 2, 4, 0, 0, 60, 2, 25, 4, 0, 0, 0),
    ("Match 1", "Bhuvneshwar", 8, 10, 1, 0, 54, 1, 32, 2, 1, 0, 0),
    ("Match 1", "Axar", 18, 12, 1, 1, 48, 0, 36, 2, 1, 0, 0),
    ("Match 1", "Pandya", 42, 28, 3, 2, 36, 0, 30, 2, 0, 0, 0),
    ("Match 1", "Jadeja", 28, 20, 2, 1, 60, 1, 42, 3, 2, 0, 1),
    ("Match 1", "Dhoni", 56, 40, 4, 2, 0, 0, 0, 0, 2, 1, 0),
    ("Match 1", "Kartick", 24, 18, 2, 1, 0, 0, 0, 0, 1, 0, 0),

    # --- MATCH 2 ---
    ("Match 2", "Kohli", 48, 55, 5, 0, 0, 0, 0, 0, 0, 0, 0),
    ("Match 2", "Yuvraj", 78, 65, 6, 3, 18, 0, 20, 2, 0, 0, 0),
    ("Match 2", "Rahane", 15, 22, 1, 0, 0, 0, 0, 0, 0, 0, 0),
    ("Match 2", "Dhawan", 112, 98, 12, 4, 0, 0, 0, 0, 1, 0, 0),
    ("Match 2", "Rohit", 140, 115, 14, 6, 0, 0, 0, 0, 0, 0, 0),
    ("Match 2", "Kedar", 18, 12, 2, 1, 0, 0, 0, 0, 0, 0, 0),
    ("Match 2", "Ashwin", 6, 8, 0, 0, 60, 0, 28, 4, 0, 0, 0),
    ("Match 2", "Umesh", 0, 2, 0, 0, 48, 0, 52, 1, 0, 0, 0),
    ("Match 2", "Bumrah", 0, 1, 0, 0, 60, 0, 18, 5, 1, 0, 0),
    ("Match 2", "Bhuvneshwar", 14, 15, 1, 0, 60, 0, 36, 3, 0, 0, 0),
    ("Match 2", "Axar", 8, 6, 0, 0, 60, 0, 26, 3, 0, 0, 0),
    ("Match 2", "Pandya", 65, 35, 4, 4, 30, 0, 28, 1, 0, 0, 0),
    ("Match 2", "Jadeja", 45, 30, 3, 2, 48, 0, 30, 2, 0, 0, 0),
    ("Match 2", "Dhoni", 82, 50, 7, 3, 0, 0, 0, 0, 3, 0, 0),
    ("Match 2", "Kartick", 12, 10, 1, 0, 0, 0, 0, 0, 0, 1, 0),

    # --- MATCH 3 ---
    ("Match 3", "Kohli", 122, 105, 11, 3, 0, 0, 0, 0, 2, 0, 0),
    ("Match 3", "Yuvraj", 12, 15, 1, 0, 0, 0, 0, 0, 0, 0, 0),
    ("Match 3", "Rahane", 88, 92, 8, 1, 0, 0, 0, 0, 0, 0, 0),
    ("Match 3", "Dhawan", 32, 28, 4, 0, 0, 0, 0, 0, 0, 0, 0),
    ("Match 3", "Rohit", 22, 18, 3, 1, 0, 0, 0, 0, 0, 0, 0),
    ("Match 3", "Kedar", 54, 40, 5, 2, 24, 0, 18, 2, 0, 0, 0),
    ("Match 3", "Ashwin", 18, 14, 2, 0, 60, 0, 42, 2, 0, 0, 0),
    ("Match 3", "Umesh", 12, 8, 1, 0, 60, 0, 34, 3, 0, 0, 0),
    ("Match 3", "Bumrah", 1, 3, 0, 0, 60, 0, 22, 3, 0, 0, 0),
    ("Match 3", "Bhuvneshwar", 22, 18, 2, 0, 60, 0, 28, 4, 0, 0, 0),
    ("Match 3", "Axar", 26, 20, 2, 1, 36, 0, 22, 1, 0, 0, 0),
    ("Match 3", "Pandya", 15, 10, 1, 0, 48, 0, 40, 2, 0, 0, 0),
    ("Match 3", "Jadeja", 12, 10, 1, 0, 60, 0, 24, 4, 1, 0, 0),
    ("Match 3", "Dhoni", 34, 25, 3, 1, 0, 0, 0, 0, 1, 1, 0),
    ("Match 3", "Kartick", 42, 30, 4, 2, 0, 0, 0, 0, 0, 0, 0),

    # --- MATCH 4 ---
    ("Match 4", "Kohli", 72, 68, 7, 1, 0, 0, 0, 0, 1, 0, 0),
    ("Match 4", "Yuvraj", 34, 30, 3, 1, 12, 0, 12, 1, 0, 0, 0),
    ("Match 4", "Rahane", 42, 48, 4, 0, 0, 0, 0, 0, 0, 0, 0),
    ("Match 4", "Dhawan", 78, 70, 8, 2, 0, 0, 0, 0, 0, 0, 0),
    ("Match 4", "Rohit", 64, 52, 6, 3, 0, 0, 0, 0, 0, 0, 0),
    ("Match 4", "Kedar", 25, 20, 2, 1, 0, 0, 0, 0, 0, 0, 0),
    ("Match 4", "Ashwin", 5, 6, 0, 0, 60, 0, 30, 3, 0, 0, 0),
    ("Match 4", "Umesh", 8, 6, 1, 0, 48, 0, 38, 3, 0, 0, 0),
    ("Match 4", "Bumrah", 0, 2, 0, 0, 60, 0, 19, 4, 0, 0, 0),
    ("Match 4", "Bhuvneshwar", 4, 5, 0, 0, 60, 0, 30, 3, 0, 0, 0),
    ("Match 4", "Axar", 32, 22, 3, 1, 48, 0, 30, 2, 0, 0, 0),
    ("Match 4", "Pandya", 52, 30, 5, 3, 36, 0, 24, 2, 0, 0, 0),
    ("Match 4", "Jadeja", 38, 24, 3, 1, 60, 0, 36, 2, 1, 0, 0),
    ("Match 4", "Dhoni", 45, 32, 4, 2, 0, 0, 0, 0, 2, 0, 0),
    ("Match 4", "Kartick", 18, 15, 2, 0, 0, 0, 0, 0, 1, 0, 0),

    # --- MATCH 5 ---
    ("Match 5", "Kohli", 15, 18, 2, 0, 0, 0, 0, 0, 0, 0, 0),
    ("Match 5", "Yuvraj", 56, 42, 5, 2, 0, 0, 0, 0, 0, 0, 0),
    ("Match 5", "Rahane", 104, 110, 10, 1, 0, 0, 0, 0, 0, 0, 0),
    ("Match 5", "Dhawan", 14, 12, 2, 0, 0, 0, 0, 0, 0, 0, 0),
    ("Match 5", "Rohit", 185, 130, 18, 9, 0, 0, 0, 0, 0, 0, 0),
    ("Match 5", "Kedar", 42, 28, 4, 2, 0, 0, 0, 0, 0, 0, 0),
    ("Match 5", "Ashwin", 22, 16, 2, 0, 60, 0, 48, 1, 0, 0, 0),
    ("Match 5", "Umesh", 15, 10, 1, 0, 54, 0, 48, 4, 0, 0, 0),
    ("Match 5", "Bumrah", 4, 5, 0, 0, 60, 0, 32, 2, 0, 0, 0),
    ("Match 5", "Bhuvneshwar", 12, 10, 1, 0, 60, 0, 26, 3, 0, 0, 0),
    ("Match 5", "Axar", 45, 30, 4, 1, 36, 0, 28, 1, 0, 0, 0),
    ("Match 5", "Pandya", 78, 40, 6, 5, 24, 0, 20, 1, 0, 0, 0),
    ("Match 5", "Jadeja", 52, 35, 4, 2, 60, 0, 38, 2, 0, 0, 0),
    ("Match 5", "Dhoni", 68, 45, 6, 3, 0, 0, 0, 0, 1, 0, 0),
    ("Match 5", "Kartick", 35, 22, 3, 2, 0, 0, 0, 0, 0, 0, 0),

    # --- MATCH 6 ---
    ("Match 6", "Kohli", 95, 82, 9, 2, 0, 0, 0, 0, 1, 0, 0),
    ("Match 6", "Yuvraj", 22, 20, 2, 1, 0, 0, 0, 0, 0, 0, 0),
    ("Match 6", "Rahane", 52, 58, 5, 0, 0, 0, 0, 0, 0, 0, 0),
    ("Match 6", "Dhawan", 88, 76, 9, 2, 0, 0, 0, 0, 0, 0, 0),
    ("Match 6", "Rohit", 42, 35, 4, 2, 0, 0, 0, 0, 0, 0, 0),
    ("Match 6", "Kedar", 10, 8, 1, 0, 0, 0, 0, 0, 0, 0, 0),
    ("Match 6", "Ashwin", 28, 20, 3, 0, 60, 0, 35, 3, 0, 0, 0),
    ("Match 6", "Umesh", 6, 4, 1, 0, 60, 0, 32, 3, 0, 0, 0),
    ("Match 6", "Bumrah", 0, 0, 0, 0, 60, 0, 15, 5, 0, 0, 0),
    ("Match 6", "Bhuvneshwar", 18, 12, 2, 0, 60, 0, 28, 2, 0, 0, 0),
    ("Match 6", "Axar", 14, 10, 1, 0, 48, 0, 24, 3, 0, 0, 0),
    ("Match 6", "Pandya", 24, 15, 2, 1, 36, 0, 25, 2, 0, 0, 0),
    ("Match 6", "Jadeja", 64, 42, 5, 3, 60, 0, 32, 3, 1, 0, 0),
    ("Match 6", "Dhoni", 74, 48, 8, 2, 0, 0, 0, 0, 2, 0, 0),
    ("Match 6", "Kartick", 55, 38, 5, 2, 0, 0, 0, 0, 0, 1, 0)
]

# Pre-populated sample team for testing (11 players total value = 950, leaving 50 points available)
SAMPLE_TEAMS = [
    ("Champions XI", "Kohli, Yuvraj, Rahane, Dhawan, Rohit, Bumrah, Bhuvneshwar, Ashwin, Pandya, Jadeja, Dhoni", 950)
]
