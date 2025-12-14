# Run these tests after constructing the datasets
# The dirs `standardized` and `core_types` should exist before running these tests
import os
from csv import DictReader

import pytest
from seqscore.conll import ingest_conll_file

CORPUS_NAMES = [
    "AQMAR/ara",
    "AnCora/cat",
    "AnCora/spa",
    "ArmanPersoNER/fas",
    "BarNER/bar",
    "CONLL02/nld",
    "CONLL02/spa",
    "DaNE/dan",
    "EIEC/eus",
    "EverestNER/nep",
    "GermEval/deu",
    "HiNER/hin",
    "Japanese_GSD/jap",
    "KIND/ita",
    "KazNERD/kaz",
    "L3Cube_MahaNER/mar",
    "MasakhaNER/amh",
    "MasakhaNER/hau",
    "MasakhaNER/ibo",
    "MasakhaNER/kin",
    "MasakhaNER/lug",
    "MasakhaNER/luo",
    "MasakhaNER/pcm",
    "MasakhaNER/swa",
    "MasakhaNER/wol",
    "MasakhaNER/yor",
    "MasakhaNER_2.0/bam",
    "MasakhaNER_2.0/bbj",
    "MasakhaNER_2.0/ewe",
    "MasakhaNER_2.0/fon",
    "MasakhaNER_2.0/hau",
    "MasakhaNER_2.0/ibo",
    "MasakhaNER_2.0/kin",
    "MasakhaNER_2.0/lug",
    "MasakhaNER_2.0/luo",
    "MasakhaNER_2.0/mos",
    "MasakhaNER_2.0/nya",
    "MasakhaNER_2.0/pcm",
    "MasakhaNER_2.0/sna",
    "MasakhaNER_2.0/swa",
    "MasakhaNER_2.0/tsn",
    "MasakhaNER_2.0/twi",
    "MasakhaNER_2.0/wol",
    "MasakhaNER_2.0/xho",
    "MasakhaNER_2.0/yor",
    "MasakhaNER_2.0/zul",
    "NEMO_SPMRL/heb",
    "NEMO_UD/heb",
    "NorNE/nno",
    "NorNE/nob",
    "RONEC/ron",
    "SLI_Galician_Corpora/glg",
    "ThaiNNER/tha",
    "TurkuNLP/fin",
    "Tweebank/eng",
    "UNER_Chinese_GSD/cmn",
    "UNER_Chinese_GSDSIMP/cmn",
    "UNER_English_EWT/eng",
    "UNER_Maghrebi_Arabic_French-Arabizi/arq",
    "UNER_Portuguese-Bosque/por",
    "UNER_Slovak_SNK/slk",
    "UNER_Swedish_Talkbanken/swe",
    "WNUT17/eng",
    "WikiGoldSK/slk",
    "elNER/ell",
    "hr500k/hrv",
    "ssj500k/slv",
]

@pytest.fixture
def sentence_counts():
    corpus_names_to_sentences = {}
    with open("tests/dataset_stats.tsv", 'r', encoding='utf8') as f:
        reader = DictReader(f, dialect='excel-tab')
        print(reader.fieldnames)
        for row in reader:
            corpus_names_to_sentences[f"{row['Corpus']}/{row['639-3 Code']}"] = int(row["Sentences"].replace(",", ""))
    return corpus_names_to_sentences


def check_path(path):
    assert os.path.exists(path)

def test_datasets_exist():
    for corpus_name in CORPUS_NAMES:
        check_path(os.path.join("standardized", corpus_name))
        check_path(os.path.join("core_types", corpus_name))

def test_check_counts_standardized(sentence_counts):
    check_sentence_counts(sentence_counts, "standardized")

def test_check_counts_core_types(sentence_counts):
    check_sentence_counts(sentence_counts, "core_types")

def check_sentence_counts(sentence_counts, dataset_variant):
    for corpus_name in CORPUS_NAMES:

        lang_dir = os.path.join(dataset_variant, corpus_name)
        total_sentences = 0
        for split in os.listdir(lang_dir):
            filepath = os.path.join(lang_dir, split)
            docs = ingest_conll_file(
                filepath,
                'BIO',
                'utf8',
                ignore_document_boundaries=False,
                parse_comment_lines=False
            )
            total_sentences += sum([len(doc) for doc in docs])
        assert total_sentences == sentence_counts[corpus_name], corpus_name


def test_check_entity_types():
    for corpus_name in CORPUS_NAMES:

        lang_dir = os.path.join("core_types", corpus_name)
        total_entity_type_set = set()
        for split in os.listdir(lang_dir):
            filepath = os.path.join(lang_dir, split)
            docs = ingest_conll_file(
                filepath,
                'BIO',
                'utf8',
                ignore_document_boundaries=False,
                parse_comment_lines=False
            )
            for doc in docs:
                for label_seq in doc:
                    type_set = set([m.type for m in label_seq.mentions])
                    total_entity_type_set.update(type_set)
        assert len(total_entity_type_set) == 3, f"{corpus_name} has {len(total_entity_type_set)} entity types in core types only"
