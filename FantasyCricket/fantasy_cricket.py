"""
GUI module for Fantasy Cricket Application.
Loads PyQt5 UI, handles menu actions, list events, radio buttons, validation, 
team saving/opening, and fantasy score evaluation dialog.
Budget: 1000 points.
"""

import os
import sys
from typing import Dict, List, Tuple, Optional, Any

from PyQt5 import QtCore, QtGui, QtWidgets, uic
from PyQt5.QtWidgets import (
    QMainWindow, QDialog, QMessageBox, QInputDialog, QTableWidgetItem,
    QVBoxLayout, QHBoxLayout, QLabel, QComboBox, QPushButton, QTableWidget, QHeaderView
)

import database
import scoring


def get_ui_path(filename: str = "fantasy_cricket.ui") -> str:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_dir, filename)


class EvaluateScoreDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Evaluate Team Fantasy Score")
        self.resize(720, 500)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        
        header_layout = QHBoxLayout()
        
        header_layout.addWidget(QLabel("Select Team:"))
        self.combo_teams = QComboBox()
        header_layout.addWidget(self.combo_teams)
        
        header_layout.addWidget(QLabel("Select Match:"))
        self.combo_matches = QComboBox()
        header_layout.addWidget(self.combo_matches)
        
        self.btn_calculate = QPushButton("Calculate Score")
        self.btn_calculate.setStyleSheet("font-weight: bold; background-color: #2563eb; color: white; padding: 6px 12px;")
        self.btn_calculate.clicked.connect(self.calculate_score)
        header_layout.addWidget(self.btn_calculate)
        
        layout.addLayout(header_layout)

        self.table_score = QTableWidget()
        self.table_score.setColumnCount(4)
        self.table_score.setHorizontalHeaderLabels(["Player", "Category", "Match Performance", "Points"])
        self.table_score.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.table_score.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.table_score.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        self.table_score.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeToContents)
        layout.addWidget(self.table_score)

        self.lbl_total_score = QLabel("TOTAL TEAM SCORE: 0.0")
        self.lbl_total_score.setAlignment(QtCore.Qt.AlignCenter)
        self.lbl_total_score.setStyleSheet("font-size: 18px; font-weight: bold; color: #16a34a; padding: 10px;")
        layout.addWidget(self.lbl_total_score)

        self.setLayout(layout)
        self.populate_dropdowns()

    def populate_dropdowns(self):
        teams = database.load_teams()
        self.combo_teams.clear()
        if teams:
            self.combo_teams.addItems(teams)
        else:
            self.combo_teams.addItem("No saved teams")

        matches = database.get_matches()
        self.combo_matches.clear()
        self.combo_matches.addItems(matches)

    def calculate_score(self):
        selected_team_name = self.combo_teams.currentText()
        selected_match = self.combo_matches.currentText()

        if not selected_team_name or selected_team_name == "No saved teams":
            QMessageBox.warning(self, "Warning", "Please select a valid saved team.")
            return

        team_info = database.load_team(selected_team_name)
        if not team_info or not team_info.get("players"):
            QMessageBox.warning(self, "Error", f"Could not load team data for '{selected_team_name}'.")
            return

        team_players = team_info["players"]
        match_records = database.get_match_performance(selected_match)

        match_map = {rec["Player"]: rec for rec in match_records}

        self.table_score.setRowCount(0)
        total_score = 0.0

        for row_idx, player in enumerate(team_players):
            player_info = database.get_player_info(player)
            category = player_info["category"] if player_info else "N/A"
            
            perf = match_map.get(player)
            if perf:
                pts = scoring.calculate_player_score(perf)
                perf_desc = (
                    f"Runs: {perf['Scored']}({perf['Faced']}), 4s:{perf['Fours']}, 6s:{perf['Sixes']} | "
                    f"Wkts: {perf['Wkts']}, Overs: {perf['Bowled']//6}.{perf['Bowled']%6}, Runs: {perf['Given']} | "
                    f"Ctch:{perf['Catches']}, Stmp:{perf['Stumping']}, RO:{perf['RO']}"
                )
            else:
                pts = 0.0
                perf_desc = "Did not play / No match statistics"

            total_score += pts

            self.table_score.insertRow(row_idx)
            self.table_score.setItem(row_idx, 0, QTableWidgetItem(player))
            self.table_score.setItem(row_idx, 1, QTableWidgetItem(category))
            self.table_score.setItem(row_idx, 2, QTableWidgetItem(perf_desc))
            self.table_score.setItem(row_idx, 3, QTableWidgetItem(f"{pts:.1f}"))

        self.lbl_total_score.setText(f"TOTAL TEAM SCORE: {total_score:.1f}")


class FantasyCricketApp(QMainWindow):
    def __init__(self):
        super().__init__()
        ui_file = get_ui_path("fantasy_cricket.ui")
        if os.path.exists(ui_file):
            uic.loadUi(ui_file, self)
        else:
            raise FileNotFoundError(f"UI file not found: {ui_file}")

        self.team_name: Optional[str] = None
        self.available_points: int = 1000
        self.used_points: int = 0
        self.selected_players: List[Dict[str, Any]] = []

        database.create_database()

        self.setup_signals()

        self.set_active_state(enabled=False)

    def setup_signals(self):
        self.actionNew_Team.triggered.connect(self.on_new_team)
        self.actionOpen_Team.triggered.connect(self.on_open_team)
        self.actionSave_Team.triggered.connect(self.on_save_team)
        self.actionEvaluate_Score.triggered.connect(self.on_evaluate_score)
        self.actionExit.triggered.connect(self.close)

        self.radio_bat.toggled.connect(lambda: self.on_category_changed("BAT"))
        self.radio_bwl.toggled.connect(lambda: self.on_category_changed("BWL"))
        self.radio_ar.toggled.connect(lambda: self.on_category_changed("AR"))
        self.radio_wk.toggled.connect(lambda: self.on_category_changed("WK"))

        self.list_available.itemDoubleClicked.connect(self.on_add_player)
        self.list_selected.itemDoubleClicked.connect(self.on_remove_player)

    def set_active_state(self, enabled: bool):
        self.gbox_category.setEnabled(enabled)
        self.list_available.setEnabled(enabled)
        self.list_selected.setEnabled(enabled)

    def get_current_category(self) -> str:
        if self.radio_bat.isChecked():
            return "BAT"
        elif self.radio_bwl.isChecked():
            return "BWL"
        elif self.radio_ar.isChecked():
            return "AR"
        elif self.radio_wk.isChecked():
            return "WK"
        return "BAT"

    def count_category(self, category: str) -> int:
        return sum(1 for p in self.selected_players if p["category"].upper() == category.upper())

    def update_ui_summary(self):
        self.lbl_available_pts.setText(f"Available Points: {self.available_points}")
        self.lbl_used_pts.setText(f"Used Points: {self.used_points}")

        self.lbl_bat_count.setText(f"Batsmen (BAT): {self.count_category('BAT')}")
        self.lbl_bwl_count.setText(f"Bowlers (BWL): {self.count_category('BWL')}")
        self.lbl_ar_count.setText(f"Allrounders (AR): {self.count_category('AR')}")
        self.lbl_wk_count.setText(f"Wicket Keepers (WK): {self.count_category('WK')}")

        if self.team_name:
            self.lbl_team_name.setText(f"Team Name: {self.team_name}")
        else:
            self.lbl_team_name.setText("Team Name: None")

    def refresh_available_list(self):
        category = self.get_current_category()
        players = database.get_players_by_category(category)

        self.list_available.clear()
        selected_names = {p["player"] for p in self.selected_players}

        for player_name, value in players:
            if player_name not in selected_names:
                item_text = f"{player_name} ({value} pts)"
                item = QtWidgets.QListWidgetItem(item_text)
                item.setData(QtCore.Qt.UserRole, (player_name, value))
                self.list_available.addItem(item)

    def refresh_selected_list(self):
        self.list_selected.clear()
        for p in self.selected_players:
            item_text = f"{p['player']} ({p['category']}) - {p['value']} pts"
            item = QtWidgets.QListWidgetItem(item_text)
            item.setData(QtCore.Qt.UserRole, (p["player"], p["category"], p["value"]))
            self.list_selected.addItem(item)

    def on_new_team(self):
        text, ok = QInputDialog.getText(self, "New Team", "Enter Team Name:")
        if ok and text.strip():
            self.team_name = text.strip()
            self.available_points = 1000
            self.used_points = 0
            self.selected_players = []

            self.set_active_state(enabled=True)
            self.radio_bat.setChecked(True)
            self.refresh_available_list()
            self.refresh_selected_list()
            self.update_ui_summary()
            QMessageBox.information(self, "Success", f"New team '{self.team_name}' created! Select 11 players within budget.")
        elif ok:
            QMessageBox.warning(self, "Error", "Team name cannot be empty.")

    def on_open_team(self):
        teams = database.load_teams()
        if not teams:
            QMessageBox.information(self, "Open Team", "No saved teams found in database.")
            return

        team_name, ok = QInputDialog.getItem(self, "Open Team", "Select Team:", teams, 0, False)
        if ok and team_name:
            team_data = database.load_team(team_name)
            if team_data:
                self.team_name = team_data["name"]
                self.selected_players = []
                total_used = 0

                for player_name in team_data["players"]:
                    info = database.get_player_info(player_name)
                    if info:
                        self.selected_players.append(info)
                        total_used += info["value"]
                    else:
                        self.selected_players.append({"player": player_name, "category": "BAT", "value": 75})
                        total_used += 75

                self.used_points = total_used
                self.available_points = 1000 - self.used_points

                self.set_active_state(enabled=True)
                self.radio_bat.setChecked(True)
                self.refresh_available_list()
                self.refresh_selected_list()
                self.update_ui_summary()
                QMessageBox.information(self, "Success", f"Team '{self.team_name}' loaded successfully!")
            else:
                QMessageBox.critical(self, "Error", f"Failed to load team '{team_name}'.")

    def on_save_team(self):
        if not self.team_name:
            QMessageBox.warning(self, "Save Error", "No active team to save. Create or open a team first.")
            return

        total_count = len(self.selected_players)
        if total_count != 11:
            QMessageBox.warning(
                self, "Selection Violation",
                f"A complete team must have exactly 11 players.\nCurrent count: {total_count}."
            )
            return

        if self.count_category("BAT") < 1:
            QMessageBox.warning(self, "Selection Violation", "Team must contain at least 1 Batsman (BAT).")
            return

        if self.count_category("BWL") < 1:
            QMessageBox.warning(self, "Selection Violation", "Team must contain at least 1 Bowler (BWL).")
            return

        if self.count_category("AR") < 1:
            QMessageBox.warning(self, "Selection Violation", "Team must contain at least 1 All-Rounder (AR).")
            return

        if self.count_category("WK") < 1:
            QMessageBox.warning(self, "Selection Violation", "Team must contain at least 1 Wicket-Keeper (WK).")
            return

        if self.used_points > 1000:
            QMessageBox.warning(self, "Selection Violation", "Total player points value exceeds maximum budget of 1000.")
            return

        player_names = [p["player"] for p in self.selected_players]
        success = database.save_team(self.team_name, player_names, self.used_points)
        if success:
            QMessageBox.information(self, "Success", f"Team '{self.team_name}' saved successfully to database!")
        else:
            QMessageBox.critical(self, "Database Error", f"Failed to save team '{self.team_name}'.")

    def on_evaluate_score(self):
        dialog = EvaluateScoreDialog(self)
        dialog.exec_()

    def on_category_changed(self, category: str):
        if self.gbox_category.isEnabled():
            self.refresh_available_list()

    def on_add_player(self, item: QtWidgets.QListWidgetItem):
        data = item.data(QtCore.Qt.UserRole)
        if not data:
            return
        player_name, val = data
        category = self.get_current_category()

        if len(self.selected_players) >= 11:
            QMessageBox.warning(self, "Selection Violation", "Maximum 11 players allowed.")
            return

        if any(p["player"] == player_name for p in self.selected_players):
            QMessageBox.warning(self, "Selection Violation", "Player already selected.")
            return

        if self.available_points < val:
            QMessageBox.warning(
                self, "Selection Violation",
                f"Insufficient available points.\nPlayer cost: {val}, Available points: {self.available_points}."
            )
            return

        self.selected_players.append({"player": player_name, "category": category, "value": val})
        self.used_points += val
        self.available_points -= val

        self.refresh_available_list()
        self.refresh_selected_list()
        self.update_ui_summary()

    def on_remove_player(self, item: QtWidgets.QListWidgetItem):
        data = item.data(QtCore.Qt.UserRole)
        if not data:
            return
        player_name, category, val = data

        self.selected_players = [p for p in self.selected_players if p["player"] != player_name]
        self.used_points -= val
        self.available_points += val

        self.refresh_available_list()
        self.refresh_selected_list()
        self.update_ui_summary()
