from argparse import ArgumentParser


def l3_cube_process():
    parser = ArgumentParser()
    parser.add_argument("input")
    parser.add_argument("output")
    args = parser.parse_args()

    sents = []
    tokens = []
    with open(args.input, 'r', encoding='utf8') as infile:
        prev_sent_id = 1.0
        for i, line in enumerate(infile):
            if i == 0:
                # header
                continue

            fields = line.strip().split()
            assert len(fields) == 3
            word, label, sent_id = tuple(fields)
            sent_id = float(sent_id)


            if prev_sent_id != sent_id:
                sents.append(tokens)
                tokens = []
            if label != "O":
                # Comes as BNEO and BLOC and INEP
                label = f"{label[0]}-{label[1:]}"

            tokens.append((word, label))
            prev_sent_id = sent_id

    with open(args.output, 'w', encoding='utf8') as outfile:
        for sent in sents:
            for token in sent:
                print(f"{token[0]} {token[1]}", file=outfile)
            print("", file=outfile)


if __name__ == "__main__":
    l3_cube_process()