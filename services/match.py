from services.supabase_service import (
    supabase
)


def get_matches():

    response = (
        supabase
        .table("matches")
        .select("*")
        .order("fixture_date")
        .execute()
    )

    return response.data