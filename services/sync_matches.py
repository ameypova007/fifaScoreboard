from football_api import (
    get_tomorrow_worldcup_matches
)

from supabase_service import (
    supabase
)


def sync_matches():

    matches = get_tomorrow_worldcup_matches()

    rows = []

    for match in matches:

        rows.append({
            "fixture_id":
                match["fixture"]["id"],

            "fixture_date":
                match["fixture"]["date"],

            "home_team":
                match["teams"]["home"]["name"],

            "away_team":
                match["teams"]["away"]["name"],

            "status":
                match["fixture"]["status"]["short"]
        })

    (
        supabase
        .table("matches")
        .upsert(rows)
        .execute()
    )

    print(
        f"Inserted {len(rows)} matches"
    )


if __name__ == "__main__":
    sync_matches()