import argparse
import json
import logging
import os
from pathlib import Path

# Do not show progress bars during datasat mapping, casting, upload, etc.
# Set before import `datasets` and `huggingface_hub`
os.environ["HF_DATASETS_DISABLE_PROGRESS_BARS"] = "1"
os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"

# Set available env vars for huggingface_hub http requests
os.environ["HF_HUB_ETAG_TIMEOUT"] = "30"
os.environ["HF_HUB_DOWNLOAD_TIMEOUT"] = "30"


# Set verbosity to WARNING (suppresses INFO messages like "No files have been modified...")

from datasets import ClassLabel, Dataset, DatasetDict, Sequence, get_dataset_config_names
from datasets.info import DatasetCardData
from datasets import utils as datasets_utils
from huggingface_hub import DatasetCard, HfApi, metadata_update
from huggingface_hub import utils as hf_hub_utils
from seqscore import conll

# Set HuggingFace Hub and datasets apis to only log Warnings or higher
# Avoids the noise from their apis so we can use our own logging
datasets_utils.logging.set_verbosity_warning()
hf_hub_utils.logging.set_verbosity_warning()

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# Set `httpx` errors, used internally by `HfApi` to only log errors
# Very noisy, so set to `ERROR` level
logging.getLogger("httpx").setLevel(logging.ERROR)

LICENSE = "cc-by-4.0"
TASK_CATEGORIES = ["token-classification"]
LANGUAGE = [
    "ca",  # Catalan
    "es",  # Spanish
    "ar",  # Arabic
    "de",  # German
    "nl",  # Dutch
    "da",  # Danish
    "eu",  # Basque
    "el",  # Greek
    "ne",  # Nepali
    "hi",  # Hindi
    "hr",  # Croatian
    "ja",  # Japanese
    "kk",  # Kazakh
    "it",  # Italian
    "mr",  # Marathi
    "am",  # Amharic
    "ha",  # Hausa
    "ig",  # Igbo
    "rw",  # Kinyarwanda
    "sw",  # Swahili
    "wo",  # Wolof
    "yo",  # Yoruba
    "bm",  # Bambara
    "ee",  # Ewe
    "ny",  # Chichewa (a/k/a Chewa, Nyanja)
    "sn",  # Shona
    "tn",  # Tswana
    "tw",  # Twi
    "xh",  # Xhosa
    "zu",  # Zulu
    "he",  # Hebrew
    "no",  # Norwegian
    "ro",  # Romanian (also Moldavian, Moldovan at times as 'mo' is deprecated)
    "gl",  # Galician
    "sl",  # Slovenian
    "th",  # Thai
    "fi",  # Finnish
    "en",  # English
    "zh",  # General Chinese (Macrolanguage)
    "pt",  # Portuguese
    "sk",  # Slovak
    "sv",  # Swedish
]

PRETTY_NAME = (
    "OpenNER 1.0: Standardized Open-Access Named Entity Recognition Datasets in 50+ Languages"
)
SIZE_CATEGORIES = "100K<n<1M"


def check_files_exist(args) -> None:
    if not args.standardized_path.is_dir() or not args.core_types_path.is_dir():
        raise FileNotFoundError(
            f"Expected '{args.standardized_path}' and '{args.core_types_path}' directories "
            "to exist. Try running 'prep_data.sh' before running this script."
        )
    if not args.standardized_map_path.is_file():
        raise FileNotFoundError(
            f"Expected '{args.standardized_map_path}' to exist. "
            "Try running 'generate_label_maps.py' before running this script."
        )


def verify_hf(api: HfApi, repo_id: str) -> None:
    if api.repo_exists(repo_id=repo_id, repo_type="dataset"):
        logging.info(f"Repo ID '{repo_id}' exists. Will continue with updating repo...")
    else:
        logging.info(f"Repo ID '{repo_id}' does not exist. Creating repo...")
        api.create_repo(repo_id=repo_id, private=True, repo_type="dataset")

        card = DatasetCard.from_template(DatasetCardData())
        with open(
            f"{normalized[idx].replace('-', '_').upper()}_README.md", "r", encoding="utf-8"
        ) as file:
            readme_content = file.read()

        logging.info("Creating README.md")
        card.content = readme_content
        card.push_to_hub(repo_id=repo_id, repo_type="dataset")


def get_core_tags(path: Path) -> list[str]:
    try:
        with open(path, "r", encoding="utf-8") as file:
            data_dict: dict[str, str] = json.load(file)
            return list(dict(list(data_dict.items())[:7]).keys())

    except Exception as e:
        raise ValueError(f"There was an error loading {path}: {e}")


def get_standardized_tags(path: Path) -> list[str]:
    try:
        with open(path, "r", encoding="utf-8") as file:
            data_dict: dict[str, str] = json.load(file)
            return list(data_dict.keys())

    except Exception as e:
        raise ValueError(f"There was an error loading {path}: {e}")


def read_conll_file(path: Path) -> dict:
    """
    Reads a CoNLL file and converts it to a list of dictionaries.
    Each dictionary has 'id, 'tokens', and 'ner_tags' keys.
    """
    mention_encoding = conll.get_encoding("BIO")
    with open(path, "r", encoding="utf-8") as file:
        ingester = conll.CoNLLIngester(mention_encoding)

        data = {"id": [], "tokens": [], "ner_labels": []}

        docs = ingester.ingest(file, str(path), None)
        for doc in docs:
            for id, seq in enumerate(doc):
                data["id"].append(id)
                data["tokens"].append(list(seq.tokens))
                data["ner_labels"].append(list(seq.labels))

    return data


def upload(
    repo_id: str, version: Path, standardized_map: Path, overwrite: bool
) -> tuple[list[str], list[tuple[str, str]]]:
    upload_errors: list[str] = []
    retries: list[tuple[str, str]] = []

    if version.stem == "standardized":
        labels: list[str] = get_standardized_tags(path=standardized_map)
    elif version.stem == "core_types":
        labels: list[str] = get_core_tags(path=standardized_map)
    else:
        raise ValueError(
            f"Expected version to be one of 'standardized' or 'core_types' but got {version.stem}"
        )

    try:
        configs: list[str] = get_dataset_config_names(path=repo_id)
    except Exception:
        configs = []

    class_feature = ClassLabel(names=labels)

    def map_tag_to_int(examples):
        examples["ner_tags"] = [class_feature.str2int(label) for label in examples["ner_labels"]]
        return examples

    for corpus in version.iterdir():
        if corpus.is_dir():
            for lang in corpus.iterdir():
                if lang.is_dir():
                    config_name = f"{corpus.stem}_{lang.stem}"
                    if config_name in configs and not overwrite:
                        logging.info(
                            f"[{version.stem}] The config '{config_name}' exists on HuggingFace and set to not overwrite. Skipping..."
                        )
                    else:
                        if config_name in configs and overwrite:
                            logging.info(
                                f"[{version.stem}] The config '{config_name}' exists on HuggingFace. Overwriting..."
                            )
                        elif config_name not in configs:
                            logging.info(
                                f"[{version.stem}] The config '{config_name}' does not exist on HuggingFace. Creating..."
                            )
                        dataset_dict = {}
                        for split in lang.iterdir():
                            if split.is_file() and split.stem in ["train", "dev", "test"]:
                                logging.info(
                                    f"[{version.stem}]\tProcessing {config_name} split {split.stem}..."
                                )
                                data = read_conll_file(split)
                                hf_dataset = Dataset.from_dict(data)

                                if not isinstance(hf_dataset, Dataset):
                                    raise TypeError(
                                        f"Expected type 'datasets.Dataset', got {type(hf_dataset)}"
                                    )

                                hf_dataset = hf_dataset.map(
                                    map_tag_to_int,
                                    batched=True,
                                    remove_columns=["ner_labels"],
                                )

                                hf_dataset = hf_dataset.cast_column(
                                    "ner_tags", Sequence(feature=class_feature)
                                )

                                dataset_dict[split.stem] = hf_dataset

                        if dataset_dict:
                            try:
                                # It will recognize if there have been no changes to remote files
                                # if you try to overwrite, and it will skip upload if so
                                # This will be logged
                                DatasetDict(dataset_dict).push_to_hub(
                                    repo_id=repo_id,
                                    config_name=config_name,
                                    data_dir=f"{corpus.stem}/{lang.stem}",
                                    max_shard_size="256mb",
                                )
                            except Exception as e:
                                upload_errors.append(f"{version.stem}] {config_name}")
                                retries.append((repo_id, config_name))
                                logging.error(f"Error uploading {config_name}: {e}")
                                logging.info("Continuing...")
    return upload_errors, retries


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A utility to upload OpenNER to HuggingFace")

    parser.add_argument(
        "user",
        help="The HuggingFace user for the file upload",
        type=str,
    )

    parser.add_argument(
        "--standardized_path",
        help="The path to the generated and validated standardized data directory",
        type=Path,
        default="standardized",
    )

    parser.add_argument(
        "--core_types_path",
        help="The path to the generated and validated core_types data directory",
        type=Path,
        default="core_types",
    )

    parser.add_argument(
        "--standardized_map_path",
        help="The path to the standardized_map for mapping ner_labels to integer tags",
        type=Path,
        default="standardized_map.json",
    )

    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite datasets and splits if they exist on HuggingFace",
    )

    logging.info("")
    logging.info("Uploading files to HuggingFace")

    args = parser.parse_args()
    check_files_exist(args)

    api = HfApi()
    upload_errors: list[str] = []
    upload_retries: list[tuple[str, str]] = []

    normalized = ["standardized", "core-types"]
    for idx, version in enumerate([args.standardized_path, args.core_types_path]):
        logging.info("")
        logging.info(f"\tProcessing '{version}'")
        logging.info("")

        repo_id = f"{args.user}/open-ner-{normalized[idx]}"
        logging.info(f"Generated repo id '{repo_id}'")
        verify_hf(api=api, repo_id=repo_id)

        errors, retries = upload(
            repo_id=repo_id,
            version=version,
            standardized_map=args.standardized_map_path,
            overwrite=args.overwrite,
        )
        upload_errors.extend(errors)

        metadata = {
            "language": LANGUAGE,
            "license": LICENSE,
            "task_categories": TASK_CATEGORIES,
            "multilinguality": "multilingual",
            "pretty_name": PRETTY_NAME,
            "size_categories": SIZE_CATEGORIES,
        }

        metadata_update(repo_id=repo_id, metadata=metadata, repo_type="dataset")

    if upload_errors:
        logging.error(
            "The following dataset configs had an initial upload error and could not be uploaded."
        )
        [logging.error(f"\t{config_name}") for config_name in upload_errors]
        logging.info("Verifying they did not succeed silently on a retry...")
        for repo_id, config in upload_retries:
            configs: list[str] = get_dataset_config_names(path=repo_id)
            if config in configs:
                # Sometimes, the `httpx` internal to the `HfApi` will say it will
                # retry up to 5 times. This is after catching the error on the
                # initial upload attempt, and I do not see a response returned.
                # So this is silent, and this double checks if it did succeed on retry
                # by checking if that config is in the list of configs for a repo.
                logging.info(f"Config {config} for {repo_id} succeeded silently on retry")
            else:
                logging.error(
                    f"Config {config} for{repo_id} did not succeed on retry and is not uploaded to HuggingFace"
                )
                logging.error(f"Check {config} for {repo_id} and try reuploading")
                logging.info("To avoid long reupload times, do not set `--overwrite`")

    logging.info("Completed upload")
