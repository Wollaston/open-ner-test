import os
from argparse import ArgumentParser
from csv import DictWriter
from os.path import basename

from seqscore.conll import ingest_conll_file


def dump_counts():
    parser = ArgumentParser()
    parser.add_argument("indir", help="Dir of datasets")
    parser.add_argument("outpath")
    args = parser.parse_args()
    rows = []
    for corpus_dir in os.listdir(args.indir):

        corpus_path = os.path.join(args.indir, corpus_dir)
        for lang_dir in os.listdir(corpus_path):
            lang_path = os.path.join(corpus_path, lang_dir)
            print(lang_path)
            total_sentences = 0
            total_tokens = 0
            total_entities = 0
            entity_type_set = set()
            for filename in os.listdir(lang_path):
                filepath = os.path.join(lang_path, filename)
                docs = ingest_conll_file(
                    filepath,
                    'BIO',
                    'utf8',
                    ignore_document_boundaries=False,
                    parse_comment_lines=False
                )
                total_sentences += sum([len(doc) for doc in docs])
                for doc in docs:
                    for sequence in doc:
                        for mention in sequence.mentions:
                            entity_type_set.add(mention.type)
                            total_entities += 1
                        total_tokens += len(sequence.tokens)
            rows.append(
                {
                    "Corpus": basename(corpus_dir),
                    "639-3": basename(lang_dir),
                    "Entity Types": len(entity_type_set),
                    "Tokens": total_tokens,
                    "Mentions": total_entities,
                    "Sentences": total_sentences,
                }
            )
    rows = sorted(rows, key=lambda x: x["Corpus"])
    with open(args.outpath, 'w', encoding='utf8') as f:
        writer = DictWriter(f, fieldnames=["Corpus", "639-3", "Entity Types", "Tokens", "Mentions", "Sentences"],
                            dialect="excel-tab")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    dump_counts()