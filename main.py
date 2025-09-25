from dotenv import load_dotenv
from pprint import pprint
import os
import cfbd
import pandas as pd

load_dotenv(dotenv_path=".config/.env")
api_key = os.getenv("API_KEY")


# Configure Bearer authorization: apiKey
configuration = cfbd.Configuration(
    access_token = api_key
)


# Enter a context with an instance of the API client
with cfbd.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = cfbd.GamesApi(api_client)

    games = api_instance.get_games(year=2025, classification='fbs')

    g_data = pd.DataFrame.from_records([g.to_dict() for g in games])
    g_data.to_csv("Data/games_2025.csv", index=False)