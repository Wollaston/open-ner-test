import json
import os
from argparse import ArgumentParser


def reformat_bangla_splits():
    parser = ArgumentParser()
    parser.add_argument("json_path")
    parser.add_argument("outdir")
    args = parser.parse_args()

    with open(args.json_path, 'r', encoding='utf8') as f:
        data = json.load(f)
    for split in data:
        outpath = os.path.join(args.outdir, f"{split}.txt")
        with open(outpath, 'w', encoding='utf8') as outfile:
            sentences = data[split]
            for sentence in sentences:
                tokens = sentence["sentence"]
                # It actually is iob2 or BIO tagging not iob
                # Each entity starts with B
                bio_tags = sentence['iob_tags']
                assert len(tokens) == len(bio_tags)
                for token, tag in zip(tokens, bio_tags):
                    print(f"{token}\t{tag}", file=outfile)
                print("", file=outfile)

if __name__ == "__main__":
    reformat_bangla_splits()