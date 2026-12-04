"""App main."""
import os
import json
import argparse
import toml
from whisper import decode, Device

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


def main(options):
    """Entry point."""
    print("Read task file: {}...".format(options.task_toml))
    with open(options.task_toml, "r", encoding='utf-8') as inp:
        task = toml.load(inp)

    for name, lang in task["files"]:
        json_file = os.path.join(task["json"], os.path.splitext(name)[0] + '.json')
        mp3_file = os.path.join(task["mp3"], name)
        print("{}: {} -> {}...".format(lang, mp3_file, json_file))
        json_data = decode(mp3_file, options.device, language=lang)
        with open(json_file, "wt", encoding="utf8") as out:
            out.write(json.dumps(json_data, indent=4, ensure_ascii=False).encode('utf8').decode())

        return 0


if __name__ == '__main__':  # pragma: no cover
    main(PARSER.parse_args())
