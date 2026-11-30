export function calculateBattingPoints({ scored = 0, faced = 0, fours = 0, sixes = 0 }) {
  let points = Math.floor(scored / 2);

  if (scored >= 100) {
    points += 10;
  } else if (scored >= 50) {
    points += 5;
  }

  if (faced > 0) {
    const strikeRate = (scored / faced) * 100;
    if (strikeRate > 100) {
      points += 6;
    } else if (strikeRate >= 80) {
      points += 2;
    }
  }

  return points + fours + (sixes * 2);
}

export function calculateBowlingPoints({ bowled = 0, given = 0, wickets = 0 }) {
  let points = wickets * 10;

  if (wickets >= 5) {
    points += 10;
  } else if (wickets >= 3) {
    points += 5;
  }

  if (bowled > 0) {
    const economyRate = given / (bowled / 6);
    if (economyRate < 2) {
      points += 10;
    } else if (economyRate <= 3.5) {
      points += 7;
    } else if (economyRate <= 4.5) {
      points += 4;
    }
  }

  return points;
}

export function calculateFieldingPoints({ catches = 0, stumpings = 0, runOuts = 0 }) {
  return (catches + stumpings + runOuts) * 10;
}

export function calculatePlayerScore(performance) {
  return calculateBattingPoints(performance)
    + calculateBowlingPoints(performance)
    + calculateFieldingPoints(performance);
}
