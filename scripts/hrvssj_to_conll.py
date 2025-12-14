import os
from argparse import ArgumentParser

from conllu import parse_incr

TRAIN = "hr500k-train"
DEV = "hr500k-dev"
TEST = "hr500k-test"


def make_conll():
    parser = ArgumentParser()
    parser.add_argument("inpath")
    parser.add_argument("outdir")
    args = parser.parse_args()

    splits = {
        TRAIN: [],
        DEV: [],
        TEST: [],
    }

    with open(args.inpath, 'r', encoding='utf8') as f:
        sents = []
        docs = {}
        for token_list in parse_incr(f):
            docid = token_list.metadata.get('newdoc id', None)
            split_str = token_list.metadata.get('contained_in_datasets', None)

            if docid and sents:
                docs[docid] = sents
                sents = []
                if not split_str:
                    raise ValueError(f"Doc without a split: {docid}")
                split_set = set(split_str.split(";"))
                if TRAIN in split_set:
                    split = TRAIN
                elif DEV in split_set:
                    split = DEV
                elif TEST in split_set:
                    split = TEST
                else:
                    raise ValueError("Split we are interested in not found")
                splits[split].append(docid)
            sents.append(token_list)
    os.makedirs(args.outdir, exist_ok=True)
    for split in splits:
        with open(os.path.join(args.outdir, f"{split}.txt"), 'w', encoding='utf8') as outfile:
            for docid in splits[split]:
                print("-DOCSTART- O", file=outfile)
                for sent in docs[docid]:
                    for token in sent:
                        token_form = token['form']
                        tag = token['reldi:ne']
                        if tag == "*":
                            tag = "O"
                        print(f"{token_form} {tag}", file=outfile)
                    print("", file=outfile)


if __name__ == "__main__":
    make_conll()