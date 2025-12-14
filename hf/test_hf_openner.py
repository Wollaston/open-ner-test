from datasets import load_dataset


def test_load_openner():
    dataset = load_dataset(
        "open-ner-standardized.py", "CONLL02_spa", trust_remote_code=True
    )
    print(dataset)
    print(dataset["train"][0])


if __name__ == "__main__":
    test_load_openner()
