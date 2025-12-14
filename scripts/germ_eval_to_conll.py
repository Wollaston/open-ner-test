"""
Convert GermEval to true CoNLL format
"""
from argparse import ArgumentParser


def convert_germ_eval():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("infile")
    parser.add_argument("outfile")
    args = parser.parse_args()

    with open(args.infile, 'r', encoding='utf8') as infile, open(args.outfile, 'w', encoding='utf8') as outfile:
        for line in infile:
            fields = line.strip().split()
            if not fields:
                print("", file=outfile)
            elif fields[0] == "#":
                continue
            elif fields:
                print(f"{fields[1]} {fields[2]}", file=outfile)



if __name__ == "__main__":
    convert_germ_eval()