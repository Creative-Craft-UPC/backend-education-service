async def activity_helper(activity: dict) -> dict:
    return{
        "id": str(activity["_id"]),
        "instructions": activity["instructions"],
        "type": activity["type"],
        "subtype": activity.get("subtype"),
        "statement": activity["statement"],
        "audio": activity.get("audio"),
    }