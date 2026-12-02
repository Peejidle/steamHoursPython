# Steam Hours (Python)

A small CLI that looks up how many hours you've played a game on Steam, both all-time and over the last two weeks.

This is a Python port of my Go project, [SteamHourChecker](https://github.com/Peejidle/SteamHourChecker). I rebuilt it to learn Python by translating something I already understood, so I could focus on how Python does things rather than on the logic itself.

## Usage

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv run main.py
```

You'll be asked for:

1. Your Steam Web API key (get one at <https://steamcommunity.com/dev/apikey>). Input is hidden.
2. Your 64-bit Steam ID (the long number starting with `7656...`).
3. The name of the game to check, exactly as it appears on Steam.

```
Name: Deadlock
Total Playtime: 579
Last 2 Weeks: 1
```

## What I learned coming from Go

- **No structs for JSON.** `response.json()` returns nested dicts and lists, so `parsedData.Response.Games` becomes `data["response"]["games"]`. Struct tags are gone; you use the JSON keys directly.
- **Missing keys aren't zero values.** Steam omits `playtime_2weeks` for games you haven't played recently. Go quietly filled in `0`; Python raised a `KeyError`. `dict.get(key, default)` restores the Go behavior.
- **`/` vs `//`.** In Python, `/` always returns a float, so integer division needs `//`.
- **`requests` builds the query string** from a `params` dict, including escaping, instead of string concatenation.
- **`if __name__ == "__main__":`** keeps the script from running when it's imported, which is what makes it testable.
- **`getpass`** from the standard library hides the API key as you type it.

## Next steps

- Error handling with `raise_for_status()` and `try`/`except`, to match the Go version's error messages
- Tests for `find_game`
