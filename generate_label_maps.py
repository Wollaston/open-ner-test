import argparse
import json
import logging
from pathlib import Path

from seqscore import conll

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def conll_file_tags(path: Path) -> set[str]:
    """
    Reads a CoNLL file and converts it to a list of dictionaries.
    Each dictionary has 'id, 'tokens', and 'ner_tags' keys.
    """
    tags: set[str] = set()

    mention_encoding = conll.get_encoding("BIO")
    with open(path, "r", encoding="utf-8") as file:
        ingester = conll.CoNLLIngester(mention_encoding)

        docs = ingester.ingest(file, str(path), None)
        for doc in docs:
            for seq in doc:
                tags = tags | set(seq.labels)

    return tags


def generate(version: Path) -> set[str]:
    tags: set[str] = set()

    for corpus in version.iterdir():
        if corpus.is_dir():
            for lang in corpus.iterdir():
                if lang.is_dir():
                    logging.info(f"Processing {corpus.stem}_{lang.stem}")
                    for split in lang.iterdir():
                        if split.is_file() and split.stem in ["train", "dev", "test"]:
                            tags = tags | conll_file_tags(split)

    return tags


def sort_tags(tags: set[str]) -> list[str]:
    tag_tuples: list[tuple[str, str]] = []
    for tag in tags:
        enc, tok = tag.split("-", 1)
        tag_tuples.append((enc, tok))

    sorted_tags = sorted(tag_tuples, key=lambda x: (x[1], x[0]))
    return [f"{tag[0]}-{tag[1]}" for tag in sorted_tags]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="A utility to generate label maps from generated OpenNER data directories"
    )

    parser.add_argument(
        "--standardized_path",
        help="The path to the generated and validated standardized data directory",
        type=Path,
        default="standardized",
    )

    parser.add_argument(
        "--standardized_map_path",
        help="The path to save generated standardized at",
        type=Path,
        default="standardized_map.json",
    )

    parser.add_argument(
        "--core_types_path",
        help="The path to the generated and validated core_types data directory",
        type=Path,
        default="core_types",
    )

    parser.add_argument(
        "--core_types_map_path",
        help="The path to save generated core_types at",
        type=Path,
        default="core_types_map.json",
    )

    args = parser.parse_args()

    logging.info("")
    logging.info("Generating core_types tags")
    logging.info("")
    core_tags = generate(version=args.core_types_path) ^ set("O")

    logging.info("")
    logging.info("Generating standardized tags")
    logging.info("")
    all_standardized = generate(version=args.standardized_path) ^ set("O")

    standardized_tags = all_standardized - core_tags

    logging.info("")
    logging.info("Generating core_types map")

    core_map: dict[str, int] = {}
    core_map["O"] = 0
    idx = 1
    for tag in sort_tags(core_tags):
        core_map[tag] = idx
        idx += 1

    logging.info("Generating standardized map")

    standardized_map: dict[str, int] = core_map.copy()
    for tag in sort_tags(standardized_tags):
        standardized_map[tag] = idx
        idx += 1

    logging.info("Saving core_types map")
    with open(args.core_types_map_path, "w", encoding="utf-8") as file:
        file.write(json.dumps(core_map, indent=4))

    logging.info("Saving standardized map")
    with open(args.standardized_map_path, "w", encoding="utf-8") as file:
        file.write(json.dumps(standardized_map, indent=4))
