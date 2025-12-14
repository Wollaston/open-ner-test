import os
from argparse import ArgumentParser

from conllu import parse_incr


def make_conll():
    parser = ArgumentParser()
    parser.add_argument("inpath")
    parser.add_argument("outpath")
    parser.add_argument("--ner-key", default="name")
    args = parser.parse_args()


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

    with open(os.path.join(args.outpath), 'w', encoding='utf8') as outfile:
        if docids:
            for docid in docids:
                print("-DOCSTART- O", file=outfile)
                for sent in docs[docid]:
                    for token in sent:
                        token_form = token['form']
                        tag = token['misc'][args.ner_key]
                        if tag == "*":
                            tag = "O"
                        print(f"{token_form} {tag}", file=outfile)
                    print("", file=outfile)
        else:
            for sent in sents:
                for token in sent:
                    token_form = token['form']
                    tag = token['misc'][args.ner_key]
                    if tag == "*":
                        tag = "O"
                    print(f"{token_form} {tag}", file=outfile)
                print("", file=outfile)


if __name__ == "__main__":
    make_conll()