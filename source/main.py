"""App main."""
import os
import subprocess
import json
import shutil
import argparse
from datetime import datetime, timedelta
import toml
from whisper import Device, decode, get_model

PARSER = argparse.ArgumentParser(description='Voice to json text with Whisper.')
PARSER.add_argument(
  "task_toml",
  help="Task file for processing."
)
PARSER.add_argument(
  "--device",
  default=Device.Cpu,
  choices=[Device.Cpu, Device.Gpu],
  help="Used device. Default: {}".format(Device.Cpu)
)


def is_mp3(name):
    """Return True for mp3."""
    return os.path.splitext(name)[1].lower() == ".mp3"


def as_mp3(media_file, mp3_file):
    """Create mp3 from given media.

    ffmpeg -i media_file -vn media.mp3
    """
    if is_mp3(media_file):
        shutil.copyfile(media_file, mp3_file)
        return 0

    subprocess.run([
      "ffmpeg",
      "-y",
      "-i",
      media_file,
      "-vn",
      mp3_file,
    ], check=True, capture_output=True)

    return 1


def main(options):
    """Entry point."""
    utc_time_start = datetime.utcnow()
    print("Read task file: {}...".format(options.task_toml))
    with open(options.task_toml, "r", encoding='utf-8') as inp:
        task = toml.load(inp)

    print("Loading Whisper model...")
    whisper_model = get_model(options.device)

    for name, lang, _, _ in task["files"]:
        json_file = os.path.join(task["json"], os.path.splitext(name)[0] + '.json')
        inp_file = os.path.join(task["inbound"], name)
        mp3_file = os.path.join(task["json"], os.path.splitext(name)[0] + '.mp3')
        print("{}: {} -> {}...".format(lang, inp_file, json_file))
        as_mp3(inp_file, mp3_file)
        json_data = decode(whisper_model, mp3_file, lang)

        try:
            os.remove(mp3_file)
        except FileNotFoundError:
            pass

        with open(json_file, "wt", encoding="utf8") as out:
            out.write(json.dumps(json_data, indent=4, ensure_ascii=False).encode('utf8').decode())

    sec_done = int(round((datetime.utcnow() - utc_time_start).total_seconds()))
    print("\nDone", timedelta(seconds=sec_done))

    return 0


if __name__ == '__main__':  # pragma: no cover
    main(PARSER.parse_args())
