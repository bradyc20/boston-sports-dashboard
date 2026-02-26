from flask import Flask, render_template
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
            return {"game": f"{away} {away_score} @ {home} {home_score}", "status": status}

    return {"game": "No game today", "status": ""}

@app.route("/")
def home():
    teams = [
        {"name": "Boston Celtics", **get_team_game(ESPN_NBA_URL, "Celtics")},
        {"name": "Boston Bruins", **get_team_game(ESPN_NHL_URL, "Bruins")},
        {"name": "Boston Red Sox", **get_team_game(ESPN_MLB_URL, "Red Sox")},
        {"name": "New England Patriots", **get_team_game(ESPN_NFL_URL, "Patriots")},
    ]
    return render_template("index.html", teams=teams)

if __name__ == "__main__":
    app.run(debug=True)