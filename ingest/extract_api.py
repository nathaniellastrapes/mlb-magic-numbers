import requests
import logging

logger = logging.getLogger(__name__)

def get_standings(season_yr, league_id=None):
    if league_id is None:
        league_id = ["103", "104"]

    BASE_URL = "https://statsapi.mlb.com/api/v1/"
    endpoint = "standings" 

    url = BASE_URL + endpoint

    params = {
        "season": season_yr,
        "leagueId": league_id
    }

    headers = {"User-Agent": "mlb-magic-numbers exploration"}

    logger.info("Requesting standings for season=%s, leagueId=%s", season_yr, league_id)

    response = requests.get(url, params=params, headers=headers)

    if response.status_code != 200:
        logger.error("Request failed: status=%s url=%s", response.status_code, response.url)
        raise requests.exceptions.HTTPError(
        f"Request failed with status {response.status_code}: {response.url}"
    ) 
    
    data = response.json()

    logger.info("Retrieved standings payload for season=%s, leagueId=%s", season_yr, league_id)

    rows = []

    for division_block in data['records']:
        row_league_id = division_block['league']['id']
        row_division_id = division_block['division']['id']
        
        for team in division_block['teamRecords']:
            row = {
                "league_id": row_league_id,
                "division_id": row_division_id,
                "team_id": team['team']['id'],
                "team_name": team['team']['name'],
                "wins": team['wins'],
                "losses": team['losses'],
                "league_rank": team['leagueRank'],
                "division_rank": team['divisionRank']
            }
            rows.append(row)

    logger.info("Flattened %d team rows", len(rows))
    return rows

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    results = get_standings("2026")
    print(len(results))
    print(results[0])