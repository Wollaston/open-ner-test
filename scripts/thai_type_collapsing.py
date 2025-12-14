"""
Converts labels from 103 types to 10.
"""
from argparse import ArgumentParser

OUTLABELS = {"O", "OUT", "0"}

PER = "PER"
ORG = "ORG"
LOC = "LOC"
MISC = "MISC"

NORP = "NORP"
WOA = "WOA"
EVENT = "EVENT"
FAC = "FAC"

DATE = "DATE"
NUM = "NUM"


TYPE_MAP = {
    'title': PER,
    'role': PER,
    'pseudoname': PER,
    "psudoname": PER,
    'person': PER,
    'nicknametitle': PER,
    "nickname": PER,
    'namemod': PER,
    'middlename': PER,
    'last': PER,
    'firstname': PER,

    "stock_exchange": ORG,
    "sports_team": ORG,
    "orgcorp": ORG,
    "org:religious": ORG,
    "org:edu": ORG,
    "org:other": ORG,
    "org:political": ORG,
    "museum": ORG,
    "media": ORG,
    "jargon": ORG,
    "index": ORG,
    "hotel": ORG,
    "hospital": ORG,
    "government": ORG,
    "goverment": ORG,
    "fund": ORG,
    "band": ORG,
    "army": ORG,

    "address": LOC,
    "city": LOC,
    "continent": LOC,
    "country": LOC,
    "district": LOC,
    "island": LOC,
    "latitude": LOC,
    "loc:others": LOC,
    "longitude": LOC,
    "longtitude": LOC,
    "mountain": LOC,
    "mountian": LOC,
    "ocean": LOC,
    "postcode": LOC,
    "province": LOC,
    "restaurant": LOC,
    "river": LOC,
    "roadname": LOC,
    "soi": LOC,
    "space": LOC,
    "state": LOC,
    "subdistrict": LOC,
    "sub_district": LOC,

    "animal_species": MISC,
    "animate": MISC,
    "award": MISC,
    "disease": MISC,
    "electronic": MISC,
    "electronics": MISC,
    "food:ingredient": MISC,
    "game": MISC,
    "god": MISC,
    "language": MISC,
    "law": MISC,
    "product:drug": MISC,
    "product:food": MISC,
    "sciname": MISC,
    "vehicle": MISC,
    "weapon": MISC,

    "nationality": NORP,
    "norp:others": NORP,
    "norp:political": NORP,
    "religion": NORP,

    "woa": WOA,
    "tv-show": WOA,
    "tv_show": WOA,
    "song": WOA,
    "film": WOA,
    "book": WOA,

    "concert": EVENT,
    "event:others": EVENT,
    "natural-disaster": EVENT,
    "natural_disaster": EVENT,
    "sport-event": EVENT,
    "sports_event": EVENT,
    "war": EVENT,

    "airport": FAC,
    "bridge": FAC,
    "building": FAC,
    "facility:other": FAC,
    "port": FAC,
    "stadium": FAC,
    "station": FAC,

    "year": DATE,
    "time": DATE,
    "season": DATE,
    "rel": DATE,
    "periodic": DATE,
    "month": DATE,
    "duration": DATE,
    "day": DATE,
    "date": DATE,

    "weight": NUM,
    "unit": NUM,
    "quantity": NUM,
    "cardinal": NUM,
    "temperature": NUM,
    "speed": NUM,
    "percent": NUM,
    "mult": NUM,
    "money": NUM,
    "fold": NUM,
    "energy": NUM,
    "distance": NUM,

}


def convert_outs():
    parser = ArgumentParser()
    parser.add_argument("infile")
    parser.add_argument("outfile")
    parser.add_argument("--delim", default=' ', help='Delimeter to use in conll file')
    args = parser.parse_args()


    with open(args.infile, 'r', encoding='utf8') as infile, open(args.outfile, 'w', encoding='utf8') as outfile:
        for line in infile:
            line = line.strip()
            fields = line.split(' ')
            if not fields or not line:
                print(line, file=outfile)
            else:
                assert len(fields) == 2, fields
                label = fields[1].strip()
                parts = label.split('-')
                prefix = parts[0] if parts[0] not in OUTLABELS else None
                label_no_prefix = "-".join(parts[1:])
                if not prefix:
                    print(f"{fields[0]} O", file=outfile)
                elif label_no_prefix in TYPE_MAP:
                    print(f"{fields[0]} {prefix}-{TYPE_MAP[label_no_prefix]}", file=outfile)
                else:
                    print(f"Warning: type {label_no_prefix} not in type map.")
                    print(f"{fields[0]} {fields[1]}", file=outfile)


if __name__ == "__main__":
    convert_outs()