"""
Makes splits for ssj500k and converts to conll format from conllu.
Attempts to follow the split creation procedure defined here:
https://github.com/TajaKuzman/NER-recognition/blob/master/create_NER_task_files.py
"""
import os
from argparse import ArgumentParser
import random

from conllu import parse_incr




def make_conll():
    parser = ArgumentParser()
    parser.add_argument("inpath")
    parser.add_argument("outdir")
    args = parser.parse_args()

    # Set a random seed for reproducibility
    random_seed = 42
    random.seed(random_seed)

    with open(args.inpath, 'r', encoding='utf8') as f:
        sents = []
        docs = {}
        docids = []
        for token_list in parse_incr(f):
            docid = token_list.metadata.get('newdoc id', None)
            if docid and sents:
                docids.append(docid)
                docs[docid] = sents
                sents = []
            sents.append(token_list)
    # Shuffle the doc_ids randomly
    random.shuffle(docids)

    # Calculate the number of doc_ids for each split
    total_docs = len(docids)
    train_size = int(0.8 * total_docs)
    test_size = int(0.1 * total_docs)

    # Split the shuffled doc_ids into train, test, and dev sets
    train_ids = docids[:train_size]
    test_ids = docids[train_size:train_size + test_size]
    dev_ids = docids[train_size + test_size:]

    splits = {"train": train_ids, "dev": dev_ids, "test": test_ids}
    os.makedirs(args.outdir, exist_ok=True)
    for split in splits:
        with open(os.path.join(args.outdir, f"{split}.txt"), 'w', encoding='utf8') as outfile:
            for docid in splits[split]:
                print("-DOCSTART- O", file=outfile)
                for sent in docs[docid]:
                    for token in sent:
                        token_form = token['form']
                        tag = token['misc']["NER"]
                        if tag == "*":
                            tag = "O"
                        print(f"{token_form} {tag}", file=outfile)
                    print("", file=outfile)


if __name__ == "__main__":
    make_conll()