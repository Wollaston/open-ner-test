"""
Downloads DaNE dataset and writes out in CoNLL format.
For dataset info see
https://danlp-alexandra.readthedocs.io/en/latest/docs/datasets.html#dane
"""

import os
from argparse import ArgumentParser

from danlp.datasets import DDT
from regex import regex
from tqdm import tqdm

NER_PATTERN = regex.compile(r"name=(.*)")

def download_dane():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("outdir")
    args = parser.parse_args()

    os.makedirs(args.outdir, exist_ok=True)

    ddt = DDT()
    conllu_format = ddt.load_as_conllu(predefined_splits=True)
    # (train, dev, test)
    for conll_split, split in tqdm(zip(conllu_format, ("train", "dev", "test"))):
        with open(os.path.join(args.outdir, f"{split}.txt"), 'w', encoding='utf8') as outfile:
            for i, sentence in enumerate(conll_split):
                for token in sentence:
                    fields = token.conll().split()
                    if fields[0] == '1':
                        if i != 0:
                            print("", file=outfile)
                    token = fields[1]
                    tag_expression = fields[-1]
                    pattern_result = NER_PATTERN.search(tag_expression)
                    tag = pattern_result.group(1)
                    tag = regex.sub(r"\|SpaceAfter=.*", "", tag)

                    print(f"{token} {tag}", file=outfile)




if __name__ == "__main__":
    download_dane()
