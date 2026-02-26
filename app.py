from flask import Flask
import requests

app = Flask(__name__)

ESPN_NBA_URL = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard"
ESPN_NHL_URL = "https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/scoreboard"
ESPN_MLB_URL = "https://site.api.espn.com/apis/site/v2/sports/baseball/mlb/scoreboard"
ESPN_NFL_URL = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard"

def get_team_game(url, team_name):
    response = requests.get(url)
    data = response.json()

    for event in data.get("events", []):
        competition = event["competitions"][0]
        teams = competition["competitors"]
        home = teams[0]["team"]["displayName"]
        away = teams[1]["team"]["displayName"]
        home_score = teams[0].get("score", "0")
        away_score = teams[1].get("score", "0")
        status = event["status"]["type"]["description"]

        if team_name in home or team_name in away:
            return f"{away} {away_score} @ {home} {home_score} — {status}"

    return f"No {team_name} games today."

@app.route("/")
def home():
    return "Boston Sports Dashboard is running!"

@app.route("/celtics")
def celtics():
    return get_team_game(ESPN_NBA_URL, "Celtics")

@app.route("/bruins")
def bruins():
    return get_team_game(ESPN_NHL_URL, "Bruins")

@app.route("/redsox")
def redsox():
    return get_team_game(ESPN_MLB_URL, "Red Sox")

@app.route("/patriots")
def patriots():
    return get_team_game(ESPN_NFL_URL, "Patriots")

if __name__ == "__main__":
    app.run(debug=True)