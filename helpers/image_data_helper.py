def image_data_helper(image_data: dict) -> dict:
    return{
        "id": str(image_data["_id"]),
        "image_url": image_data["image_url"],
        "description": image_data["description"],
        "type": image_data["type"],
        "concept": image_data["concept"]
    }
