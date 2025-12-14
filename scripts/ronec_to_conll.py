import json
from argparse import ArgumentParser


def ronec_to_conll():
    parser = ArgumentParser()
    parser.add_argument("ronec_file")
    parser.add_argument("outpath")
    args = parser.parse_args()

    with open(args.ronec_file, 'r', encoding='utf8') as f:
        data = json.load(f)
    sentences = []
    for sequence in data:
        tags = sequence["ner_tags"]
        tokens = sequence["tokens"]
        assert len(tags) == len(tokens)
        sentences.append(zip(tokens, tags))

    with open(args.outpath, 'w', encoding='utf8') as outfile:
        for sentence in sentences:
            for token, tag in sentence:
                print(f"{token} {tag}", file=outfile)
            print(file=outfile)


if __name__ == "__main__":
    ronec_to_conll()