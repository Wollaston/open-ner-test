"""
Script to convert from plain tags (PER, ORG, etc) to IO (I-PER, I-ORG, etc).
This allows easy conversion from IO to BIO with seqscore.
"""
from argparse import ArgumentParser


def no_bio_to_io():
    parser = ArgumentParser()
    parser.add_argument("inpath")
    parser.add_argument("outpath")
    args = parser.parse_args()
    with open(args.inpath, 'r', encoding='utf8') as infile, open(args.outpath, 'w', encoding='utf8') as outfile:
        for line in infile:
            if not line.strip():
                print("", file=outfile)
            else:
                fields = line.strip().split()
                token = fields[0]
                tag = fields[-1]
                if tag != "O":
                    tag = f"I-{tag}"
                print(f"{token} {tag}", file=outfile)



if __name__ == "__main__":
    no_bio_to_io()