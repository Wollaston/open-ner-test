import json
from argparse import ArgumentParser


def typemap_to_table():
    parser = ArgumentParser()
    parser.add_argument("typemap")
    parser.add_argument("outpath")
    args = parser.parse_args()

    with open(args.typemap, 'r', encoding='utf8') as f:
        type_map = json.load(f)

    with open(args.outpath, 'w', encoding='utf8') as out:
        for ent_type in type_map:
            types_to_map = ", ".join(type_map[ent_type])
            print(f"{types_to_map}\t{ent_type}", file=out)


if __name__ == "__main__":
    typemap_to_table()