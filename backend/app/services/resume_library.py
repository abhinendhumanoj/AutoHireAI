import json
import os


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

LIBRARY_DIR = os.path.join(
    BASE_DIR,
    "resume_library"
)


def save_resume_metadata(role, data):

    os.makedirs(LIBRARY_DIR, exist_ok=True)

    file_path = os.path.join(
        LIBRARY_DIR,
        f"{role}.json"
    )

    with open(file_path, "w") as file:

        json.dump(
            data,
            file,
            indent=4
        )

    return file_path


def load_resume_metadata(role):

    file_path = os.path.join(
        LIBRARY_DIR,
        f"{role}.json"
    )

    if not os.path.exists(file_path):

        return None

    with open(file_path, "r") as file:

        return json.load(file)