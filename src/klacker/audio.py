# import the `miniaudio` library in order to perform audio stuff
import miniaudio

# import the `Path` class from the `pathlib` module
from pathlib import Path


# function to build a dictionary of key and timings
def build_timings_dict(definitions_dictionary: dict[str, dict]):
    # create a our dictionary to hold the timings
    # NOTE: this is being done in order to not need to read from the file
    key_timings: dict[str, list[float]] = {}

    # iterate through the dictionary of key / mouse definitions
    for key, value in definitions_dictionary.items():
        # build our dictionary of timings
        # NOTE: `value` itself is a dictionary --> hence the `["timing"][0]`
        key_timings[key] = value["timing"][0]

    # return the fully built dictionary
    return key_timings


# function to decode an audio file at the start once
# NOTE: made a wrapper function around `miniaudio.decode_file` so that I import 'miniaudio' only once
def decode_audio_file(audio_path: Path):
    return miniaudio.decode_file(audio_path, miniaudio.SampleFormat.FLOAT32)


# function to build the array index in order to play specific audio parts
def build_array_index_dict(key_timings: dict[str, list[float]], decode_audio_file):
    # create a dictionary that will hold the associated array indices with the key
    key_array_indices: dict[str, list[int]] = {}

    for key, value in key_timings.items():
        # get the start and end timings from our own dictionary
        start_ms, end_ms = value[0], value[1]

        # calculate the number of audio frames in the slice ==> hence we find the frame index
        start_frame_index = int((start_ms * decode_audio_file.sample_rate) / 1000)
        end_frame_index = int((end_ms * decode_audio_file.sample_rate) / 1000)

        # convert the frame index into flat array index
        start_array_index = start_frame_index * decode_audio_file.nchannels
        end_array_index = end_frame_index * decode_audio_file.nchannels

        key_array_indices[key] = [start_array_index, end_array_index]

    # simply return the calculated array index for each key
    return key_array_indices


# generator that hands the device audio, a few frames at a time
def sample_stream(samples, nchannels: int):
    # first yield: wait here until the device asks for its first chunk
    required_frames = yield b""

    # where we are in the samples array
    position = 0

    while position < len(samples):
        # the device asks for frames, but our array holds individual samples
        needed_samples = required_frames * nchannels

        # take the next piece of the sound
        chunk = samples[position : position + needed_samples]
        position += needed_samples

        # give the chunk to the device, then wait for its next request
        required_frames = yield chunk


# function to play a specific part of the audio for a specific key
def play_specific_key_sound(
    key_array_indices: dict[str, list[int]], key: str, decode_audio_file
):
    # create the sliced array for the actual audio
    sliced_samples_array = decode_audio_file.samples[
        key_array_indices[key][0] : key_array_indices[key][1]
    ]

    # # create the generator that yields slices of `click_sound_samples` on demand
    stream = sample_stream(sliced_samples_array, decode_audio_file.nchannels)
    # # prime the generator up to its first `yield` (does not skip audio) before starting playback
    next(stream)

    # configure output to match decoded PCM
    with miniaudio.PlaybackDevice(
        output_format=miniaudio.SampleFormat.FLOAT32,
        nchannels=decode_audio_file.nchannels,
        sample_rate=decode_audio_file.sample_rate,
    ) as device:
        device.start(stream)
        input("Playing... Press <Enter> to stop")
