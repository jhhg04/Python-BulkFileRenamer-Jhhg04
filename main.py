import os
import json
import logging
from pathlib import Path


def setup_logging():
    Path("logs").mkdir(exist_ok=True)

    logging.basicConfig(
        filename="logs/app.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )


def load_config():
    with open("config.json", "r") as file:
        return json.load(file)


def rename_files(config):
    target_dir = Path(config["target_directory"])
    extension = config["file_extension"]
    prefix = config["prefix"]
    suffix = config["suffix"]
    replace_text = config["replace_text"]
    replace_with = config["replace_with"]
    add_numbering = config["add_numbering"]
    number_padding = config["number_padding"]
    dry_run = config["dry_run"]

    if not target_dir.exists():
        logging.error(f"Target directory does not exist: {target_dir}")
        print("Target directory not found.")
        return

    files = sorted(target_dir.glob(f"*{extension}"))

    for index, file_path in enumerate(files, start=1):
        original_name = file_path.stem
        new_name = original_name

        if replace_text:
            new_name = new_name.replace(replace_text, replace_with)

        if add_numbering:
            number = str(index).zfill(number_padding)
            new_name = f"{new_name}_{number}"

        new_name = f"{prefix}{new_name}{suffix}{extension}"
        new_path = file_path.with_name(new_name)

        logging.info(f"Renaming: {file_path.name} -> {new_name}")

        if not dry_run:
            file_path.rename(new_path)

        print(f"{file_path.name} -> {new_name}")

    if dry_run:
        print("\nDry run enabled. No files were renamed.")


def main():
    setup_logging()
    config = load_config()
    rename_files(config)


if __name__ == "__main__":
    main()
