"""App main."""
import json
import argparse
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
    # language = None
    # json_data = decode(options.mp3_file, options.device, language=language)
    # with open(options.json_file, "wt", encoding="utf8") as out:
    #    out.write(json.dumps(json_data, indent=4, ensure_ascii=False).encode('utf8').decode())
    # return 0


if __name__ == '__main__':  # pragma: no cover
    main(PARSER.parse_args())
