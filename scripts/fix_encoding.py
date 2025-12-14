from argparse import ArgumentParser


def fix_encoding():
    parser = ArgumentParser()
    parser.add_argument("inpath")
    parser.add_argument("outpath")
    args = parser.parse_args()

    with open(args.inpath, 'r', encoding="iso-8859-1") as infile, open(
        args.outpath, 'w', encoding='utf8') as outfile:
        for line in infile:
            print(line.strip(), file=outfile)


if __name__ == "__main__":
    fix_encoding()