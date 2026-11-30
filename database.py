"""
Database module for Fantasy Cricket Application.
Handles SQLite3 database initialization, table creation, sample data insertion,
and CRUD operations for players, stats, teams, and match performance across Match 1 - Match 6.
Budget: 1000 points.
"""

import os
import sqlite3
from typing import List, Dict, Tuple, Optional, Any

DB_NAME = "fantasy_cricket.db"


def get_db_path(db_name: str = DB_NAME) -> str:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_dir, db_name)


def connect_database(db_path: Optional[str] = None) -> sqlite3.Connection:
    if db_path is None:
        db_path = get_db_path()
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        return conn
    except sqlite3.Error as err:
        print(f"Error connecting to database '{db_path}': {err}")
        raise err


def create_tables(conn: sqlite3.Connection) -> None:
    cursor = conn.cursor()
    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS players (
                player TEXT PRIMARY KEY,
                category TEXT NOT NULL,
                value INTEGER NOT NULL
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS stats (
                player TEXT PRIMARY KEY,
                matches INTEGER NOT NULL,
                runs INTEGER NOT NULL,
                [100s] INTEGER NOT NULL,
                [50s] INTEGER NOT NULL,
                value INTEGER NOT NULL,
                ctg TEXT NOT NULL,
                FOREIGN KEY (player) REFERENCES players (player)
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS teams (
                name TEXT PRIMARY KEY,
                players TEXT NOT NULL,
                value INTEGER NOT NULL
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS match (
                Match_ID TEXT NOT NULL,
                Player TEXT NOT NULL,
                Scored INTEGER NOT NULL,
                Faced INTEGER NOT NULL,
                Fours INTEGER NOT NULL,
                Sixes INTEGER NOT NULL,
                Bowled INTEGER NOT NULL,
                Maiden INTEGER NOT NULL,
                Given INTEGER NOT NULL,
                Wkts INTEGER NOT NULL,
                Catches INTEGER NOT NULL,
                Stumping INTEGER NOT NULL,
                RO INTEGER NOT NULL
            );
        """)

        conn.commit()
    except sqlite3.Error as err:
        conn.rollback()
        print(f"Database error while creating tables: {err}")
        raise err
    finally:
        cursor.close()


def insert_sample_data(conn: sqlite3.Connection) -> None:
    """Populates database with sample players, stats, teams, and 6 distinct matches performance data."""
    try:
        cursor = conn.cursor()
        
        # Check if match records exist for all 6 matches
        cursor.execute("SELECT COUNT(*) FROM match;")
        match_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM players;")
        player_count = cursor.fetchone()[0]
        
        # If dataset incomplete, refresh data
        if player_count < 15 or match_count < 90:
            cursor.execute("DELETE FROM players;")
            cursor.execute("DELETE FROM stats;")
            cursor.execute("DELETE FROM match;")
            cursor.execute("DELETE FROM teams;")
            conn.commit()

            try:
                from data.sample_data import SAMPLE_PLAYERS, SAMPLE_STATS, SAMPLE_MATCH_DATA, SAMPLE_TEAMS
            except ImportError:
                from .data.sample_data import SAMPLE_PLAYERS, SAMPLE_STATS, SAMPLE_MATCH_DATA, SAMPLE_TEAMS

            cursor.executemany(
                "INSERT INTO players (player, category, value) VALUES (?, ?, ?);",
                SAMPLE_PLAYERS
            )

            cursor.executemany(
                "INSERT INTO stats (player, matches, runs, [100s], [50s], value, ctg) VALUES (?, ?, ?, ?, ?, ?, ?);",
                SAMPLE_STATS
            )

            cursor.executemany("""
                INSERT INTO match (Match_ID, Player, Scored, Faced, Fours, Sixes, Bowled, Maiden, Given, Wkts, Catches, Stumping, RO)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
            """, SAMPLE_MATCH_DATA)

            cursor.executemany(
                "INSERT INTO teams (name, players, value) VALUES (?, ?, ?);",
                SAMPLE_TEAMS
            )

            conn.commit()
        cursor.close()
    except Exception as err:
        conn.rollback()
        print(f"Error inserting sample data: {err}")


def create_database(db_path: Optional[str] = None) -> None:
    conn = connect_database(db_path)
    try:
        create_tables(conn)
        insert_sample_data(conn)
    finally:
        conn.close()


def get_players_by_category(category: str) -> List[Tuple[str, int]]:
    conn = connect_database()
    cursor = conn.cursor()
    try:
        cat_map = {
            "BATSMAN": "BAT",
            "BAT": "BAT",
            "BOWLER": "BWL",
            "BWL": "BWL",
            "ALL-ROUNDER": "AR",
            "ALLROUNDER": "AR",
            "AR": "AR",
            "WICKET-KEEPER": "WK",
            "WICKETKEEPER": "WK",
            "WK": "WK"
        }
        std_cat = cat_map.get(category.upper(), category)
        
        cursor.execute("SELECT player, value FROM players WHERE UPPER(category) = ? ORDER BY player ASC;", (std_cat,))
        rows = cursor.fetchall()
        return [(row["player"], row["value"]) for row in rows]
    except sqlite3.Error as err:
        print(f"Database error in get_players_by_category: {err}")
        return []
    finally:
        cursor.close()
        conn.close()


def get_player_info(player_name: str) -> Optional[Dict[str, Any]]:
    conn = connect_database()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT player, category, value FROM players WHERE player = ?;", (player_name,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None
    except sqlite3.Error as err:
        print(f"Database error in get_player_info: {err}")
        return None
    finally:
        cursor.close()
        conn.close()


def get_player_stats(player_name: str) -> Optional[Dict[str, Any]]:
    conn = connect_database()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT player, matches, runs, [100s] as hundreds, [50s] as fifties, value, ctg FROM stats WHERE player = ?;", (player_name,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None
    except sqlite3.Error as err:
        print(f"Database error in get_player_stats: {err}")
        return None
    finally:
        cursor.close()
        conn.close()


def get_matches() -> List[str]:
    """Retrieves all distinct match IDs (Match 1 to Match 6) from match table."""
    conn = connect_database()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT DISTINCT Match_ID FROM match ORDER BY Match_ID ASC;")
        rows = cursor.fetchall()
        matches = [row["Match_ID"] for row in rows]
        if not matches:
            matches = [f"Match {i}" for i in range(1, 7)]
        return matches
    except sqlite3.Error as err:
        print(f"Database error in get_matches: {err}")
        return [f"Match {i}" for i in range(1, 7)]
    finally:
        cursor.close()
        conn.close()


def get_match_performance(match_id: str = "Match 1") -> List[Dict[str, Any]]:
    """Retrieves player performance statistics strictly for the specified match_id."""
    conn = connect_database()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT Player, Scored, Faced, Fours, Sixes, Bowled, Maiden, Given, Wkts, Catches, Stumping, RO
            FROM match
            WHERE Match_ID = ?;
        """, (match_id,))
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    except sqlite3.Error as err:
        print(f"Database error in get_match_performance: {err}")
        return []
    finally:
        cursor.close()
        conn.close()


def save_team(team_name: str, players_list: List[str], total_value: int) -> bool:
    conn = connect_database()
    cursor = conn.cursor()
    try:
        players_str = ", ".join(players_list)
        cursor.execute("""
            INSERT INTO teams (name, players, value)
            VALUES (?, ?, ?)
            ON CONFLICT(name) DO UPDATE SET
                players = excluded.players,
                value = excluded.value;
        """, (team_name, players_str, total_value))
        conn.commit()
        return True
    except sqlite3.Error as err:
        conn.rollback()
        print(f"Database error saving team '{team_name}': {err}")
        return False
    finally:
        cursor.close()
        conn.close()


def load_teams() -> List[str]:
    conn = connect_database()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT name FROM teams ORDER BY name ASC;")
        rows = cursor.fetchall()
        return [row["name"] for row in rows]
    except sqlite3.Error as err:
        print(f"Database error loading teams: {err}")
        return []
    finally:
        cursor.close()
        conn.close()


def load_team(team_name: str) -> Optional[Dict[str, Any]]:
    conn = connect_database()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT name, players, value FROM teams WHERE name = ?;", (team_name,))
        row = cursor.fetchone()
        if row:
            raw_players = row["players"]
            player_list = [p.strip() for p in raw_players.split(",") if p.strip()]
            return {
                "name": row["name"],
                "players": player_list,
                "value": row["value"]
            }
        return None
    except sqlite3.Error as err:
        print(f"Database error loading team '{team_name}': {err}")
        return None
    finally:
        cursor.close()
        conn.close()
