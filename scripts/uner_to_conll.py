from argparse import ArgumentParser


def read_uner(inpath, outpath):

    with open(inpath, 'r', encoding='utf8') as f, open(outpath, 'w', encoding='utf8') as out:
        for line in f:
            if line.startswith("# newdoc"):
                print("-DOCSTART- O", file=out)
            # Skip rest of comments
            elif line.startswith("#"):
                continue
            elif len(line.split('\t')) >= 3:
                tok_id, token, tag = line.split('\t')[:3]
                # This is in UNER. A OTH to O rather than misc is a bit concerning.
                if "OTH" in tag or tag == "B-O":
                    tag = "O"
                print(f'{token} {tag}', file=out)
            else:
                print(file=out)


def run_uner_to_conll():
    parser = ArgumentParser()
    parser.add_argument("inpath")
    parser.add_argument("outpath")
    args = parser.parse_args()

    read_uner(args.inpath, args.outpath)

if __name__ == "__main__":
    run_uner_to_conll()
