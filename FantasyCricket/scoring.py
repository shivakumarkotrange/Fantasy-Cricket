"""
Scoring module for Fantasy Cricket Application.
Implements exact assignment scoring rules for batting, bowling, and fielding performance.
Handles division-by-zero safely.
"""

from typing import Dict, Any, List, Tuple


def calculate_batting_points(scored: int, faced: int, fours: int, sixes: int) -> float:
    points = 0.0
    points += scored // 2

    if scored >= 100:
        points += 10.0
    elif scored >= 50:
        points += 5.0

    if faced > 0:
        strike_rate = (scored / faced) * 100.0
        if strike_rate > 100.0:
            points += 6.0
        elif strike_rate >= 80.0:
            points += 2.0

    points += fours * 1.0
    points += sixes * 2.0

    return points


def calculate_bowling_points(bowled: int, given: int, wkts: int) -> float:
    points = 0.0

    points += wkts * 10.0

    if wkts >= 5:
        points += 10.0
    elif wkts >= 3:
        points += 5.0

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
    points = 0.0
    points += catches * 10.0
    points += stumping * 10.0
    points += ro * 10.0
    return points


def calculate_player_score(perf: Dict[str, Any]) -> float:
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
    total = 0.0
    for perf in team_perf_list:
        total += calculate_player_score(perf)
    return total
