import requests
from getpass import getpass


def main():
    api_key = getpass(
        "Welcome to Steam Hour Checker.\n"
        "First enter your personal steam API key.(NEVER SHARE THIS) ",
    )
    steam_id = input(
        "Second, enter your steamID(The numbers in your profile link without the rest of the link. just the numbers)\n"
    )
    game_name = input("Now what game do you want to check?\n")

    data = get_data(api_key, steam_id)

    find_game(data["response"]["games"], game_name)


def get_data(api_key, steam_id):
    params = {
        "key": api_key,
        "steamid": steam_id,
        "include_appinfo": "true",
        "include_played_free_games": "true",
    }

    base_url = "https://api.steampowered.com/IPlayerService/GetOwnedGames/v0001/"
    response = requests.get(base_url, params=params)
    return response.json()


def find_game(games, game_name):
    for game in games:
        if game["name"] == game_name:
            forever_hours = game["playtime_forever"] // 60
            weeks_hours = game.get("playtime_2weeks", 0) // 60

            print(
                f"Name: {game_name}\nTotal Playtime: {forever_hours}\nLast 2 Weeks: {weeks_hours}\n"
            )
            return
    print("No game found, check for typos or try again")


if __name__ == "__main__":
    main()
