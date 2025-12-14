import time

from datasets import load_dataset

CONFIGS = [
    "AnCora_cat",
    "AnCora_spa",
    "AQMAR_ara",
    "BarNER_bar",
    "CONLL02_nld",
    "CONLL02_spa",
    "DaNE_dan",
    "EIEC_eus",
    "EverestNER_nep",
    "GermEval_deu",
    "HiNER_hin",
    "Japanese_GSD_jap",
    "KIND_ita",
    "KazNERD_kaz",
    "L3Cube_MahaNER_mar",
    "MasakhaNER_amh",
    "MasakhaNER_hau",
    "MasakhaNER_ibo",
    "MasakhaNER_kin",
    "MasakhaNER_lug",
    "MasakhaNER_luo",
    "MasakhaNER_pcm",
    "MasakhaNER_swa",
    "MasakhaNER_wol",
    "MasakhaNER_yor",
    "MasakhaNER_2.0_bam",
    "MasakhaNER_2.0_bbj",
    "MasakhaNER_2.0_ewe",
    "MasakhaNER_2.0_fon",
    "MasakhaNER_2.0_hau",
    "MasakhaNER_2.0_ibo",
    "MasakhaNER_2.0_kin",
    "MasakhaNER_2.0_lug",
    "MasakhaNER_2.0_luo",
    "MasakhaNER_2.0_mos",
    "MasakhaNER_2.0_nya",
    "MasakhaNER_2.0_pcm",
    "MasakhaNER_2.0_sna",
    "MasakhaNER_2.0_swa",
    "MasakhaNER_2.0_tsn",
    "MasakhaNER_2.0_twi",
    "MasakhaNER_2.0_wol",
    "MasakhaNER_2.0_xho",
    "MasakhaNER_2.0_yor",
    "MasakhaNER_2.0_zul",
    "NEMO_SPMRL_heb",
    "NEMO_UD_heb",
    "NorNE_nno",
    "NorNE_nob",
    "RONEC_ron",
    "SLI_Galician_Corpora_glg",
    "ThaiNNER_tha",
    "TurkuNLP_fin",
    "Tweebank_eng",
    "UNER_Chinese_GSD_cmn",
    "UNER_Chinese_GSDSIMP_cmn",
    "UNER_English_EWT_eng",
    "UNER_Maghrebi_Arabic_French-Arabizi_arq",
    "UNER_Portuguese-Bosque_por",
    "UNER_Slovak_SNK_slk",
    "UNER_Swedish_Talkbanken_swe",
    "WikiGoldSK_slk",
    "elNER_ell",
    "hr500k_hrv",
    "ssj500k_slv",
    "WNUT17_eng",
    "ArmanPersoNER_fas"
]


def test_load_openner():
    # # Upload standardized datasets
    for config in CONFIGS:
        print(config)
        time.sleep(10)  # Rate limited
        dataset = load_dataset("open-ner-standardized.py", config, trust_remote_code=True)
        dataset.push_to_hub("bltlab/open-ner-standardized", config, private=True)

    # Upload core types only datasets
    # for config in CONFIGS:
    #     time.sleep(10)    # Rate limited
    #     print(config)
    #     dataset = load_dataset("open-ner-core.py", config, trust_remote_code=True)
    #     dataset.push_to_hub("bltlab/open-ner-core", config, private=True)


if __name__ == "__main__":
    test_load_openner()
