async def exercice_helper(exercice: dict) -> dict:
    return{
        "id": str(exercice["_id"]),
        "audio": exercice.get("audio"),
        "question": exercice.get("question"),
        "answer": exercice["answer"],
        "options": exercice.get("options", []),
        "image_options": exercice.get("image_options", []),
        "principal_image": exercice.get("principal_image"),
        "type": exercice["type"],
        "subtype": exercice.get("subtype")

    }
