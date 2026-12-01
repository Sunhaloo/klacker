from .locate import locate_pack, load_config_file

from .audio import (
    build_timings_dict,
    decode_audio_file,
    build_array_index_dict,
    play_specific_key_sound,
)

# import the `json` module
import json

# import the `Path` class from the `pathlib` module
from pathlib import Path

# "constants" that will hold the directories related to the soundpacks
SOUNDPACK_DIR: Path = Path(__file__).parents[2] / "soundpacks"
MOUSE_SOUNDPACK_DIR: Path = SOUNDPACK_DIR / "mouses"
KB_SOUNDPACK_DIR: Path = SOUNDPACK_DIR / "keyboards"


# our main function that will be responsible for handling the main program
def main() -> None:
    print("Hello from klacker!")

    # INFO: testing out the locate directories
    print(locate_pack(MOUSE_SOUNDPACK_DIR, "win-xp-clicks"))
    print(locate_pack(KB_SOUNDPACK_DIR, "wallhack-k-001"))

    # mouse soundpack path
    win_xp_clicks = locate_pack(MOUSE_SOUNDPACK_DIR, "win-xp-clicks")

    # keyboard soundpack path
    wallhack_k_001 = locate_pack(KB_SOUNDPACK_DIR, "wallhack-k-001")

    try:
        # load the mouse soundpacks `config.json` file
        win_xp_clicks_json = load_config_file(win_xp_clicks / "config.json")

        # build our own version of the timing dictionary
        win_xp_clicks_timing_dict = build_timings_dict(
            win_xp_clicks_json["definitions"]
        )

        print(win_xp_clicks_timing_dict)

        win_xp_clicks_decoded = decode_audio_file(
            win_xp_clicks / win_xp_clicks_json["audio_file"]
        )

        win_clicks_array_indices = build_array_index_dict(
            win_xp_clicks_timing_dict, win_xp_clicks_decoded
        )

        print(win_clicks_array_indices)

        play_specific_key_sound(
            win_clicks_array_indices, "MouseLeft", win_xp_clicks_decoded
        )

        # load the keyboard soundpacks `config.json` file
        wallhack_k_001_json = load_config_file(wallhack_k_001 / "config.json")

        wallhack_k_001_timing_dict = build_timings_dict(
            wallhack_k_001_json["definitions"]
        )

        print(wallhack_k_001_timing_dict["KeyW"])

        wallhack_k_001_decoded = decode_audio_file(
            wallhack_k_001 / wallhack_k_001_json["audio_file"]
        )

        wallhack_k_001_array_indices = build_array_index_dict(
            wallhack_k_001_timing_dict, wallhack_k_001_decoded
        )

        print(wallhack_k_001_array_indices["KeyW"])

        play_specific_key_sound(
            wallhack_k_001_array_indices, "KeyW", wallhack_k_001_decoded
        )

        play_specific_key_sound(
            wallhack_k_001_array_indices, "Space", wallhack_k_001_decoded
        )

    # if the `config.json` file for the soundpack has not been found
    except FileNotFoundError:
        print("File `config.json` has not been found!")

    # if there are some kind of syntax error in the JSON file
