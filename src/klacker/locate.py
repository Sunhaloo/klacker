# import the `json` module
import json

# import the `Path` class from the `pathlib` module
from pathlib import Path


# function to find a specific soundpack
def locate_pack(directory_path: Path, soundpack_name: str) -> Path:
    # create the full path for the soundpack
    soundpack_path: Path = directory_path / soundpack_name

    # check if the mouse soundpack actually exists
    if soundpack_path.is_dir():
        # meaning that the mouse soundpack has been located
        return soundpack_path

    else:
        # meaning that the soundpack is wrong ==> has not been found
        raise FileNotFoundError(f"'{soundpack_name}' soundpack has not been found!")


# function to load the `config.json` file from the soundpack
def load_config_file(config_path: Path):
    # open the `config.json` file to load it into memory
    with open(config_path, "r", encoding="utf-8") as json_file:
        # load the content of the JSON file into a variable
        json_data = json.load(json_file)

    # simply return the data inside the `config.json` file
    return json_data
