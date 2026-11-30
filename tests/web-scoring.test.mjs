import test from "node:test";
import assert from "node:assert/strict";

import {
  calculateBattingPoints,
  calculateBowlingPoints,
  calculateFieldingPoints,
  calculatePlayerScore
} from "../web/web-scoring.mjs";

test("batting scoring matches milestone, strike-rate, and boundary rules", () => {
  assert.equal(calculateBattingPoints({ scored: 102, faced: 100, fours: 8, sixes: 2 }), 79);
  assert.equal(calculateBattingPoints({ scored: 40, faced: 50, fours: 2, sixes: 1 }), 26);
  assert.equal(calculateBattingPoints({ scored: 50, faced: 0, fours: 0, sixes: 0 }), 30);
});

test("bowling scoring handles wicket hauls and economy thresholds", () => {
  assert.equal(calculateBowlingPoints({ bowled: 6, given: 1, wickets: 3 }), 45);
  assert.equal(calculateBowlingPoints({ bowled: 6, given: 2, wickets: 0 }), 7);
  assert.equal(calculateBowlingPoints({ bowled: 6, given: 3.5, wickets: 0 }), 7);
  assert.equal(calculateBowlingPoints({ bowled: 6, given: 4.5, wickets: 0 }), 4);
  assert.equal(calculateBowlingPoints({ bowled: 6, given: 5, wickets: 0 }), 0);
  assert.equal(calculateBowlingPoints({ bowled: 0, given: 0, wickets: 5 }), 60);
});

test("fielding and full-player totals include all scoring categories", () => {
  const performance = {
    scored: 56,
    faced: 40,
    fours: 4,
    sixes: 2,
    bowled: 0,
    given: 0,
    wickets: 0,
    catches: 2,
    stumpings: 1,
    runOuts: 0
  };
  assert.equal(calculateFieldingPoints(performance), 30);
  assert.equal(calculatePlayerScore(performance), 77);
});
