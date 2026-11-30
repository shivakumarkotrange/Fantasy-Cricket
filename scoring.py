"""
Scoring module for Fantasy Cricket Application.
Implements exact assignment scoring rules for batting, bowling, and fielding performance.
Handles division-by-zero safely.
"""

from typing import Dict, Any, List, Tuple


def calculate_batting_points(scored: int, faced: int, fours: int, sixes: int) -> float:
    """
    Calculates fantasy batting points based on runs, strike rate, boundaries, and milestones.
    
    Rules:
    - 1 point for every 2 runs.
    - Additional 5 points for half-century (50-99 runs).
    - Additional 10 points for century (>= 100 runs).
    - Strike rate (SR = scored / faced * 100):
        - 2 points for SR from 80 to 100.
        - Additional 4 points for SR > 100 (total 6 pts).
    - 1 point per four.
    - 2 points per six.
    """
    points = 0.0
    
    # 1 point for every 2 runs
    points += scored // 2

    # Milestone bonuses
    if scored >= 100:
        points += 10.0
    elif scored >= 50:
        points += 5.0

    # Strike rate points
    if faced > 0:
        strike_rate = (scored / faced) * 100.0
        if strike_rate > 100.0:
            points += 6.0  # 2 pts for 80-100 plus additional 4 pts
        elif strike_rate >= 80.0:
            points += 2.0

    # Boundary points
    points += fours * 1.0
    points += sixes * 2.0

    return points


def calculate_bowling_points(bowled: int, given: int, wkts: int) -> float:
    """
    Calculates fantasy bowling points based on wickets, economy rate, and haul bonuses.
    
    Rules:
    - 10 points per wicket.
    - Additional 5 points for 3 wickets (3-4 wickets).
    - Additional 10 points for 5 or more wickets (>= 5 wickets).
    - Economy rate (ER = runs_given / overs):
        - 4 points for ER between 3.5 and 4.5.
        - 7 points for ER between 2 and 3.5.
        - 10 points for ER below 2.
    """
    points = 0.0

    # Wicket points
    points += wkts * 10.0

    # Wicket haul bonuses
    if wkts >= 5:
        points += 10.0
    elif wkts >= 3:
        points += 5.0

    # Economy rate points (requires at least 1 ball bowled)
    if bowled > 0:
        overs = bowled / 6.0
        if overs > 0:
            economy_rate = given / overs
            if economy_rate < 2.0:
                points += 10.0
            elif 2.0 <= economy_rate <= 3.5:
                points += 7.0
            elif 3.5 < economy_rate <= 4.5:
                points += 4.0

    return points


def calculate_fielding_points(catches: int, stumping: int, ro: int) -> float:
    """
    Calculates fantasy fielding points for catches, stumpings, and run outs.
    
    Rules:
    - 10 points per catch.
    - 10 points per stumping.
    - 10 points per run out.
    """
    points = 0.0
    points += catches * 10.0
    points += stumping * 10.0
    points += ro * 10.0
    return points


def calculate_player_score(perf: Dict[str, Any]) -> float:
    """
    Calculates total fantasy points for a single player match performance dictionary.
    
    :param perf: Dictionary with keys: Scored, Faced, Fours, Sixes, Bowled, Given, Wkts, Catches, Stumping, RO.
    :return: Total float score.
    """
    scored = int(perf.get("Scored", 0))
    faced = int(perf.get("Faced", 0))
    fours = int(perf.get("Fours", 0))
    sixes = int(perf.get("Sixes", 0))

    bowled = int(perf.get("Bowled", 0))
    given = int(perf.get("Given", 0))
    wkts = int(perf.get("Wkts", 0))

    catches = int(perf.get("Catches", 0))
    stumping = int(perf.get("Stumping", 0))
    ro = int(perf.get("RO", 0))

    batting_pts = calculate_batting_points(scored, faced, fours, sixes)
    bowling_pts = calculate_bowling_points(bowled, given, wkts)
    fielding_pts = calculate_fielding_points(catches, stumping, ro)

    return batting_pts + bowling_pts + fielding_pts


def calculate_team_score(team_perf_list: List[Dict[str, Any]]) -> float:
    """
    Calculates aggregate fantasy score for an entire team of players.
    
    :param team_perf_list: List of performance dictionaries for team members.
    :return: Sum of player fantasy points.
    """
    total = 0.0
    for perf in team_perf_list:
        total += calculate_player_score(perf)
    return total
