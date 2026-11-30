import { calculateBattingPoints, calculateBowlingPoints, calculateFieldingPoints, calculatePlayerScore } from "./web-scoring.mjs";

const STORAGE_KEY = "fantasy-cricket-teams-v1";
const CATEGORIES = ["BAT", "BWL", "AR", "WK"];
const DEFAULT_TEAMS = [{
  name: "Champions XI",
  players: ["Kohli", "Yuvraj", "Rahane", "Dhawan", "Rohit", "Bumrah", "Bhuvneshwar", "Ashwin", "Pandya", "Jadeja", "Dhoni"],
  value: 960
}];

const state = {
  data: null,
  filter: "ALL",
  search: "",
  selectedPlayers: [],
  teams: [],
  toastTimer: null
};

const elements = {
  playerList: document.querySelector("#player-list"),
  playerSearch: document.querySelector("#player-search"),
  poolCount: document.querySelector("#pool-count"),
  teamName: document.querySelector("#team-name"),
  selectedList: document.querySelector("#selected-list"),
  budgetFill: document.querySelector("#budget-fill"),
  budgetProgress: document.querySelector("#budget-progress"),
  pointsUsed: document.querySelector("#points-used"),
  validationHint: document.querySelector("#validation-hint"),
  scoreTeamSelect: document.querySelector("#score-team-select"),
  matchSelect: document.querySelector("#match-select"),
  scoreResult: document.querySelector("#score-result"),
  savedList: document.querySelector("#saved-list"),
  toast: document.querySelector("#toast")
};

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, (character) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    "\"": "&quot;",
    "'": "&#39;"
  })[character]);
}

function showToast(message, isError = false) {
  window.clearTimeout(state.toastTimer);
  elements.toast.textContent = message;
  elements.toast.classList.toggle("error", isError);
  elements.toast.classList.add("show");
  state.toastTimer = window.setTimeout(() => elements.toast.classList.remove("show"), 3200);
}

function loadSavedTeams() {
  try {
    const stored = window.localStorage.getItem(STORAGE_KEY);
    if (stored === null) {
      state.teams = DEFAULT_TEAMS.map((team) => ({ ...team, players: [...team.players] }));
      persistTeams(false);
      return;
    }
    const parsed = JSON.parse(stored);
    if (!Array.isArray(parsed)) {
      throw new TypeError("Saved squads must be a list.");
    }
    state.teams = parsed.filter((team) => (
      typeof team.name === "string"
      && Array.isArray(team.players)
      && Number.isFinite(team.value)
    ));
  } catch (error) {
    state.teams = [];
    showToast(`Could not read saved squads: ${error.message}`, true);
  }
}

function persistTeams(showSuccess = true) {
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state.teams));
    if (showSuccess) {
      showToast("Squad saved in this browser.");
    }
    return true;
  } catch (error) {
    showToast(`Could not save your squad: ${error.message}`, true);
    return false;
  }
}

function getPlayer(name) {
  return state.data.players.find((player) => player.name === name);
}

function getUsedPoints() {
  return state.selectedPlayers.reduce((total, player) => total + player.value, 0);
}

function getCategoryCounts() {
  return Object.fromEntries(CATEGORIES.map((category) => [
    category,
    state.selectedPlayers.filter((player) => player.category === category).length
  ]));
}

function renderStats() {
  const counts = getCategoryCounts();
  const used = getUsedPoints();
  const rolesCovered = CATEGORIES.filter((category) => counts[category] > 0).length;
  const budgetLeft = 1000 - used;
  document.querySelector("#stat-squad").innerHTML = `${state.selectedPlayers.length} <small>/ 11</small>`;
  document.querySelector("#stat-squad-foot").textContent = state.selectedPlayers.length === 11
    ? "Starting XI complete"
    : `${11 - state.selectedPlayers.length} more to complete your XI`;
  document.querySelector("#stat-budget").textContent = budgetLeft.toLocaleString();
  document.querySelector("#stat-roles").innerHTML = `${rolesCovered} <small>/ 4</small>`;
  document.querySelector("#stat-saved").textContent = state.teams.length;
  document.querySelector("#saved-count").textContent = state.teams.length;
}

function renderPlayers() {
  const selectedNames = new Set(state.selectedPlayers.map((player) => player.name));
  const query = state.search.trim().toLowerCase();
  const visiblePlayers = state.data.players.filter((player) => (
    (state.filter === "ALL" || player.category === state.filter)
    && (!query || player.name.toLowerCase().includes(query))
    && !selectedNames.has(player.name)
  ));
  elements.poolCount.textContent = visiblePlayers.length;

  if (visiblePlayers.length === 0) {
    elements.playerList.innerHTML = '<p class="empty-state">No available players match this search.</p>';
    return;
  }

  const cannotAddMore = state.selectedPlayers.length >= 11;
  elements.playerList.innerHTML = visiblePlayers.map((player) => `
    <article class="player-row">
      <div class="player-identity">
        <span class="player-avatar">${escapeHtml(player.name.slice(0, 2).toUpperCase())}</span>
        <span>
          <span class="player-name">${escapeHtml(player.name)}</span>
          <span class="player-meta">${player.matches} matches · ${Number(player.runs).toLocaleString()} career runs</span>
        </span>
      </div>
      <span class="role-pill ${escapeHtml(player.category)}">${escapeHtml(player.category)}</span>
      <span class="player-value">${player.value}<small>POINTS</small></span>
      <button class="add-button" type="button" data-add-player="${escapeHtml(player.name)}" aria-label="Add ${escapeHtml(player.name)}" ${cannotAddMore ? "disabled" : ""}>+</button>
    </article>
  `).join("");
}

function renderSquad() {
  const counts = getCategoryCounts();
  const used = getUsedPoints();
  const budgetPercent = Math.min(100, Math.max(0, (used / 1000) * 100));
  elements.pointsUsed.textContent = used.toLocaleString();
  elements.budgetFill.style.width = `${budgetPercent}%`;
  elements.budgetFill.classList.toggle("over-budget", used > 1000);
  elements.budgetProgress.setAttribute("aria-valuenow", String(Math.min(1000, used)));

  for (const category of CATEGORIES) {
    document.querySelector(`#count-${category}`).textContent = counts[category];
  }

  if (state.selectedPlayers.length === 0) {
    elements.selectedList.innerHTML = `
      <div class="empty-squad">
        <span class="empty-squad-mark">XI</span>
        <strong>Your draft starts here</strong>
        <span>Add players from the pool to build your squad.</span>
      </div>
    `;
  } else {
    elements.selectedList.innerHTML = state.selectedPlayers.map((player, index) => `
      <div class="selected-row">
        <span class="selected-index">${String(index + 1).padStart(2, "0")}</span>
        <span class="selected-player-name">${escapeHtml(player.name)} <span class="role-pill ${escapeHtml(player.category)}">${escapeHtml(player.category)}</span></span>
        <span class="selected-player-cost">${player.value} pts</span>
        <button class="remove-button" type="button" data-remove-player="${escapeHtml(player.name)}" aria-label="Remove ${escapeHtml(player.name)}">×</button>
      </div>
    `).join("");
  }

  const missingRoles = CATEGORIES.filter((category) => counts[category] === 0);
  let hint = `${state.selectedPlayers.length}/11 players selected`;
  if (state.selectedPlayers.length === 11 && missingRoles.length === 0 && used <= 1000) {
    hint = "Squad meets all requirements.";
    elements.validationHint.classList.add("ready");
  } else {
    if (missingRoles.length) {
      hint += ` · Need ${missingRoles.join(", ")}`;
    }
    if (used > 1000) {
      hint += " · Over budget";
    }
    elements.validationHint.classList.remove("ready");
  }
  elements.validationHint.textContent = hint;
  renderStats();
  renderPlayers();
}

function renderSavedTeams() {
  if (state.teams.length === 0) {
    elements.savedList.innerHTML = '<p class="empty-state">Your saved squads will show up here.</p>';
    elements.scoreTeamSelect.innerHTML = '<option value="">No saved squads</option>';
  } else {
    elements.savedList.innerHTML = state.teams.map((team) => `
      <article class="saved-card">
        <div>
          <span class="saved-team-name">${escapeHtml(team.name)}</span>
          <span class="saved-team-meta">${team.players.length} players · ${team.value} points</span>
        </div>
        <button class="load-button" type="button" data-load-team="${escapeHtml(team.name)}">Load squad</button>
      </article>
    `).join("");
    const selected = elements.scoreTeamSelect.value;
    elements.scoreTeamSelect.innerHTML = state.teams.map((team) => (
      `<option value="${escapeHtml(team.name)}">${escapeHtml(team.name)}</option>`
    )).join("");
    if (state.teams.some((team) => team.name === selected)) {
      elements.scoreTeamSelect.value = selected;
    }
  }
  renderStats();
}

function updateSavedTeams() {
  renderSavedTeams();
  renderSquad();
}

function saveCurrentTeam() {
  const name = elements.teamName.value.trim();
  if (!name) {
    showToast("Give your squad a name before saving.", true);
    elements.teamName.focus();
    return;
  }
  if (state.selectedPlayers.length !== 11) {
    showToast(`A squad needs exactly 11 players. You have ${state.selectedPlayers.length}.`, true);
    return;
  }
  const counts = getCategoryCounts();
  const missingRoles = CATEGORIES.filter((category) => counts[category] === 0);
  if (missingRoles.length) {
    showToast(`Add at least one player in every role. Missing: ${missingRoles.join(", ")}.`, true);
    return;
  }
  const value = getUsedPoints();
  if (value > 1000) {
    showToast(`Your squad is ${value - 1000} points over budget.`, true);
    return;
  }

  const savedTeam = {
    name,
    players: state.selectedPlayers.map((player) => player.name),
    value
  };
  const existingIndex = state.teams.findIndex((team) => team.name.toLowerCase() === name.toLowerCase());
  if (existingIndex >= 0) {
    state.teams[existingIndex] = savedTeam;
  } else {
    state.teams.push(savedTeam);
  }

  if (persistTeams()) {
    elements.teamName.value = name;
    updateSavedTeams();
  }
}

function startNewDraft() {
  if (state.selectedPlayers.length && !window.confirm("Start a new draft and discard the current unsaved selection?")) {
    return;
  }
  state.selectedPlayers = [];
  elements.teamName.value = "";
  renderSquad();
  elements.teamName.focus();
}

function addPlayer(name) {
  const player = getPlayer(name);
  if (!player || state.selectedPlayers.length >= 11) {
    return;
  }
  const used = getUsedPoints();
  if (used + player.value > 1000) {
    showToast(`Not enough budget. ${player.name} costs ${player.value}; you have ${1000 - used} left.`, true);
    return;
  }
  state.selectedPlayers.push({
    name: player.name,
    category: player.category,
    value: player.value
  });
  renderSquad();
}

function removePlayer(name) {
  state.selectedPlayers = state.selectedPlayers.filter((player) => player.name !== name);
  renderSquad();
}

function loadTeam(name) {
  const team = state.teams.find((savedTeam) => savedTeam.name === name);
  if (!team) {
    showToast("That saved squad could not be found.", true);
    return;
  }
  state.selectedPlayers = team.players.map((playerName) => getPlayer(playerName)).filter(Boolean).map((player) => ({
    name: player.name,
    category: player.category,
    value: player.value
  }));
  elements.teamName.value = team.name;
  renderSquad();
  document.querySelector("#builder").scrollIntoView({ behavior: "smooth" });
  showToast(`${team.name} loaded into the squad builder.`);
}

function scoreBreakdown(performance) {
  return {
    batting: calculateBattingPoints(performance),
    bowling: calculateBowlingPoints(performance),
    fielding: calculateFieldingPoints(performance)
  };
}

function calculateMatchScore() {
  const teamName = elements.scoreTeamSelect.value;
  const matchName = elements.matchSelect.value;
  const team = state.teams.find((savedTeam) => savedTeam.name === teamName);
  if (!team) {
    showToast("Save or select a squad before evaluating a score.", true);
    return;
  }

  const matchMap = new Map((state.data.performances[matchName] || []).map((performance) => [performance.player, performance]));
  const rows = team.players.map((name) => {
    const player = getPlayer(name);
    const performance = matchMap.get(name);
    const breakdown = performance ? scoreBreakdown(performance) : { batting: 0, bowling: 0, fielding: 0 };
    return {
      name,
      category: player?.category || "N/A",
      performance,
      ...breakdown,
      total: performance ? calculatePlayerScore(performance) : 0
    };
  });
  const total = rows.reduce((sum, row) => sum + row.total, 0);

  elements.scoreResult.innerHTML = `
    <div class="score-summary">
      <span>${escapeHtml(team.name)} · ${escapeHtml(matchName)}</span>
      <strong>${total.toFixed(1)} <small>PTS</small></strong>
    </div>
    <div class="score-table-wrap">
      <table class="score-table">
        <thead><tr><th>PLAYER</th><th>BAT</th><th>BOWL</th><th>FIELD</th><th>PERFORMANCE</th><th>POINTS</th></tr></thead>
        <tbody>
          ${rows.map((row) => `
            <tr>
              <td>${escapeHtml(row.name)} <span class="role-pill ${escapeHtml(row.category)}">${escapeHtml(row.category)}</span></td>
              <td>${row.batting.toFixed(1)}</td>
              <td>${row.bowling.toFixed(1)}</td>
              <td>${row.fielding.toFixed(1)}</td>
              <td class="score-detail">${row.performance
                ? `${row.performance.scored}(${row.performance.faced}) runs · ${row.performance.wickets} wkts · ${row.performance.catches} catches`
                : "Did not play / no match statistics"}</td>
              <td>${row.total.toFixed(1)}</td>
            </tr>
          `).join("")}
        </tbody>
      </table>
    </div>
  `;
}

function initialize() {
  loadSavedTeams();
  renderSavedTeams();
  for (const match of state.data.matches) {
    const option = document.createElement("option");
    option.value = match;
    option.textContent = match;
    elements.matchSelect.append(option);
  }
  elements.playerList.addEventListener("click", (event) => {
    const button = event.target.closest("[data-add-player]");
    if (button) {
      addPlayer(button.dataset.addPlayer);
    }
  });
  elements.selectedList.addEventListener("click", (event) => {
    const button = event.target.closest("[data-remove-player]");
    if (button) {
      removePlayer(button.dataset.removePlayer);
    }
  });
  elements.savedList.addEventListener("click", (event) => {
    const button = event.target.closest("[data-load-team]");
    if (button) {
      loadTeam(button.dataset.loadTeam);
    }
  });
  document.querySelector(".filters").addEventListener("click", (event) => {
    const button = event.target.closest("[data-category]");
    if (!button) {
      return;
    }
    state.filter = button.dataset.category;
    document.querySelectorAll(".filter-button").forEach((filterButton) => {
      filterButton.classList.toggle("active", filterButton === button);
    });
    renderPlayers();
  });
  elements.playerSearch.addEventListener("input", (event) => {
    state.search = event.target.value;
    renderPlayers();
  });
  document.querySelector("#save-team-button").addEventListener("click", saveCurrentTeam);
  document.querySelector("#new-squad-button").addEventListener("click", startNewDraft);
  document.querySelector("#calculate-score-button").addEventListener("click", calculateMatchScore);
  renderSquad();
}

async function loadData() {
  try {
    const response = await fetch("./data.json");
    if (!response.ok) {
      throw new Error(`Could not load player data (${response.status}).`);
    }
    state.data = await response.json();
    if (!Array.isArray(state.data.players) || !Array.isArray(state.data.matches) || !state.data.performances) {
      throw new TypeError("The player data file has an invalid format.");
    }
    initialize();
  } catch (error) {
    elements.playerList.innerHTML = '<p class="empty-state">The player pool could not be loaded. Refresh to try again.</p>';
    showToast(error.message, true);
  }
}

loadData();
