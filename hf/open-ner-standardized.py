# coding=utf-8
# Copyright 2020 HuggingFace Datasets Authors.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# Lint as: python3
"""OpenNER 1.0: Standardized Open-Access Named Entity Recognition Datasets in 50+ Languages"""
import os

import datasets


logger = datasets.logging.get_logger(__name__)


VERSION = "1.0.0"


_CITATION = """
@misc{palenmichel2024openner10standardizedopenaccess,
      title={OpenNER 1.0: Standardized Open-Access Named Entity Recognition Datasets in 50+ Languages}, 
      author={Chester Palen-Michel and Maxwell Pickering and Maya Kruse and Jonne Sälevä and Constantine Lignos},
      year={2024},
      eprint={2412.09587},
      archivePrefix={arXiv},
      primaryClass={cs.CL},
      url={https://arxiv.org/abs/2412.09587}, 
}
"""

_DESCRIPTION = """
OpenNER is a collection of manually annotated NER datasets in 50+ languages. 
This version of the dataset includes all entity types standardized from each corpus.
For more details see: https://arxiv.org/abs/2412.09587
"""


# TODO: Replace with github path when github is released
_URL = "https://drive.usercontent.google.com/download?id=1uzI4XbIvXnvO7UqVSFbpBwsOBlF4so7H&confirm=xxx"
_TRAINING_FILE = "train.txt"
_DEV_FILE = "dev.txt"
_TEST_FILE = "test.txt"


class OpenNERCoreConfig(datasets.BuilderConfig):
    """BuilderConfig for Masakhaner2"""

    def __init__(self, **kwargs):
        """BuilderConfig for Masakhaner2.
        Args:
          **kwargs: keyword arguments forwarded to super.
        """
        super(OpenNERCoreConfig, self).__init__(**kwargs)


class OpenNERCore(datasets.GeneratorBasedBuilder):
    """OpenNER dataset."""

    BUILDER_CONFIGS = [
        OpenNERCoreConfig(
            name="AnCora_cat",
            version=datasets.Version(VERSION),
            description="OpenNER AnCora Catalan",
        ),
        OpenNERCoreConfig(
            name="AnCora_spa",
            version=datasets.Version(VERSION),
            description="OpenNER AnCora Spanish",
        ),
        OpenNERCoreConfig(
            name="AQMAR_ara",
            version=datasets.Version(VERSION),
            description="OpenNER AQMAR Arabic",
        ),
        OpenNERCoreConfig(
            name="BarNER_bar",
            version=datasets.Version(VERSION),
            description="OpenNER BarNER bar",
        ),
        OpenNERCoreConfig(
            name="CONLL02_nld",
            version=datasets.Version(VERSION),
            description="OpenNER CONLL02 nld",
        ),
        OpenNERCoreConfig(
            name="CONLL02_spa",
            version=datasets.Version(VERSION),
            description="OpenNER CONLL02 spa",
        ),
        OpenNERCoreConfig(
            name="DaNE_dan",
            version=datasets.Version(VERSION),
            description="OpenNER DaNE dan",
        ),
        OpenNERCoreConfig(
            name="EIEC_eus",
            version=datasets.Version(VERSION),
            description="OpenNER EIEC eus",
        ),
        OpenNERCoreConfig(
            name="EverestNER_nep",
            version=datasets.Version(VERSION),
            description="OpenNER EverestNER nep",
        ),
        OpenNERCoreConfig(
            name="GermEval_deu",
            version=datasets.Version(VERSION),
            description="OpenNER GermEval deu",
        ),
        OpenNERCoreConfig(
            name="HiNER_hin",
            version=datasets.Version(VERSION),
            description="OpenNER HiNER hin",
        ),
        OpenNERCoreConfig(
            name="Japanese_GSD_jap",
            version=datasets.Version(VERSION),
            description="OpenNER Japanese_GSD jap",
        ),
        OpenNERCoreConfig(
            name="KIND_ita",
            version=datasets.Version(VERSION),
            description="OpenNER KIND ita",
        ),
        OpenNERCoreConfig(
            name="KazNERD_kaz",
            version=datasets.Version(VERSION),
            description="OpenNER KazNERD kaz",
        ),
        OpenNERCoreConfig(
            name="L3Cube_MahaNER_mar",
            version=datasets.Version(VERSION),
            description="OpenNER L3Cube_MahaNER mar",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_amh",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER amh",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_hau",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER hau",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_ibo",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER ibo",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_kin",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER kin",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_lug",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER lug",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_luo",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER luo",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_pcm",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER pcm",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_swa",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER swa",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_wol",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER wol",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_yor",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER yor",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_bam",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 bam",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_bbj",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 bbj",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_ewe",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 ewe",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_fon",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 fon",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_hau",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 hau",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_ibo",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 ibo",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_kin",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 kin",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_lug",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 lug",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_luo",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 luo",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_mos",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 mos",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_nya",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 nya",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_pcm",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 pcm",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_sna",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 sna",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_swa",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 swa",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_tsn",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 tsn",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_twi",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 twi",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_wol",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 wol",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_xho",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 xho",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_yor",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 yor",
        ),
        OpenNERCoreConfig(
            name="MasakhaNER_2.0_zul",
            version=datasets.Version(VERSION),
            description="OpenNER MasakhaNER_2.0 zul",
        ),
        OpenNERCoreConfig(
            name="NEMO_SPMRL_heb",
            version=datasets.Version(VERSION),
            description="OpenNER NEMO_SPMRL heb",
        ),
        OpenNERCoreConfig(
            name="NEMO_UD_heb",
            version=datasets.Version(VERSION),
            description="OpenNER NEMO_UD heb",
        ),
        OpenNERCoreConfig(
            name="NorNE_nno",
            version=datasets.Version(VERSION),
            description="OpenNER NorNE nno",
        ),
        OpenNERCoreConfig(
            name="NorNE_nob",
            version=datasets.Version(VERSION),
            description="OpenNER NorNE nob",
        ),
        OpenNERCoreConfig(
            name="RONEC_ron",
            version=datasets.Version(VERSION),
            description="OpenNER RONEC ron",
        ),
        OpenNERCoreConfig(
            name="SLI_Galician_Corpora_glg",
            version=datasets.Version(VERSION),
            description="OpenNER SLI_Galician_Corpora glg",
        ),
        OpenNERCoreConfig(
            name="ThaiNNER_tha",
            version=datasets.Version(VERSION),
            description="OpenNER ThaiNNER tha",
        ),
        OpenNERCoreConfig(
            name="TurkuNLP_fin",
            version=datasets.Version(VERSION),
            description="OpenNER TurkuNLP fin",
        ),
        OpenNERCoreConfig(
            name="Tweebank_eng",
            version=datasets.Version(VERSION),
            description="OpenNER Tweebank eng",
        ),
        OpenNERCoreConfig(
            name="UNER_Chinese_GSD_cmn",
            version=datasets.Version(VERSION),
            description="OpenNER UNER_Chinese_GSD cmn",
        ),
        OpenNERCoreConfig(
            name="UNER_Chinese_GSDSIMP_cmn",
            version=datasets.Version(VERSION),
            description="OpenNER UNER_Chinese_GSDSIMP cmn",
        ),
        OpenNERCoreConfig(
            name="UNER_English_EWT_eng",
            version=datasets.Version(VERSION),
            description="OpenNER UNER_English_EWT eng",
        ),
        OpenNERCoreConfig(
            name="UNER_Maghrebi_Arabic_French-Arabizi_arq",
            version=datasets.Version(VERSION),
            description="OpenNER UNER_Maghrebi_Arabic_French-Arabizi arq",
        ),
        OpenNERCoreConfig(
            name="UNER_Portuguese-Bosque_por",
            version=datasets.Version(VERSION),
            description="OpenNER UNER_Portuguese-Bosque por",
        ),
        OpenNERCoreConfig(
            name="UNER_Slovak_SNK_slk",
            version=datasets.Version(VERSION),
            description="OpenNER UNER_Slovak_SNK slk",
        ),
        OpenNERCoreConfig(
            name="UNER_Swedish_Talkbanken_swe",
            version=datasets.Version(VERSION),
            description="OpenNER UNER_Swedish_Talkbanken swe",
        ),
        OpenNERCoreConfig(
            name="WikiGoldSK_slk",
            version=datasets.Version(VERSION),
            description="OpenNER WikiGoldSK slk",
        ),
        OpenNERCoreConfig(
            name="elNER_ell",
            version=datasets.Version(VERSION),
            description="OpenNER elNER ell",
        ),
        OpenNERCoreConfig(
            name="hr500k_hrv",
            version=datasets.Version(VERSION),
            description="OpenNER hr500k hrv",
        ),
        OpenNERCoreConfig(
            name="ssj500k_slv",
            version=datasets.Version(VERSION),
            description="OpenNER ssj500k slv",
        ),
        OpenNERCoreConfig(
            name="WNUT17_eng",
            version=datasets.Version(VERSION),
            description="OpenNER WNUT17 eng",
        ),
        OpenNERCoreConfig(
            name="ArmanPersoNER_fas",
            version=datasets.Version(VERSION),
            description="OpenNER ArmanPersoNER fas",
        ),
    ]

    def _info(self):
        return datasets.DatasetInfo(
            description=_DESCRIPTION,
            features=datasets.Features(
                {
                    "id": datasets.Value("string"),
                    "tokens": datasets.Sequence(datasets.Value("string")),
                    "ner_labels": datasets.Sequence(datasets.Value("string")),
                    "ner_tags": datasets.Sequence(
                        datasets.features.ClassLabel(
                            names=[
                                "O",
                                "B-PER",
                                "I-PER",
                                "B-ORG",
                                "I-ORG",
                                "B-LOC",
                                "I-LOC",
                                "B-ADAGE",
                                "I-ADAGE",
                                "B-ART",
                                "I-ART",
                                "B-ART-DERIV",
                                "I-ART-DERIV",
                                "B-ART-PART",
                                "I-ART-PART",
                                "B-CARDINAL",
                                "I-CARDINAL",
                                "B-CONTACT",
                                "I-CONTACT",
                                "B-DATE",
                                "I-DATE",
                                "B-DATETIME",
                                "I-DATETIME",
                                "B-DERIV",
                                "I-DERIV",
                                "B-DESIGNATION",
                                "I-DESIGNATION",
                                "B-DISEASE",
                                "I-DISEASE",
                                "B-EVENT",
                                "I-EVENT",
                                "B-EVENT-DERIV",
                                "I-EVENT-DERIV",
                                "B-EVENT-PART",
                                "I-EVENT-PART",
                                "B-FACILITY",
                                "I-FACILITY",
                                "B-FESTIVAL",
                                "I-FESTIVAL",
                                "B-GAME",
                                "I-GAME",
                                "B-GPE",
                                "I-GPE",
                                "B-GPE-LOC",
                                "I-GPE-LOC",
                                "B-GPE-ORG",
                                "I-GPE-ORG",
                                "B-LANG",
                                "I-LANG",
                                "B-LANG-DERIV",
                                "I-LANG-DERIV",
                                "B-LANG-PART",
                                "I-LANG-PART",
                                "B-LAW",
                                "I-LAW",
                                "B-LITERATURE",
                                "I-LITERATURE",
                                "B-LOC-DERIV",
                                "I-LOC-DERIV",
                                "B-LOC-PART",
                                "I-LOC-PART",
                                "B-MEASURE",
                                "I-MEASURE",
                                "B-MISC",
                                "I-MISC",
                                "B-MISC-DERIV",
                                "I-MISC-DERIV",
                                "B-MISC-PART",
                                "I-MISC-PART",
                                "B-MONEY",
                                "I-MONEY",
                                "B-MOVEMENT",
                                "I-MOVEMENT",
                                "B-NON_HUMAN",
                                "I-NON_HUMAN",
                                "B-NORP",
                                "I-NORP",
                                "B-NUM",
                                "I-NUM",
                                "B-ORDINAL",
                                "I-ORDINAL",
                                "B-ORG-DERIV",
                                "I-ORG-DERIV",
                                "B-ORG-PART",
                                "I-ORG-PART",
                                "B-PER-DERIV",
                                "I-PER-DERIV",
                                "B-PER-PART",
                                "I-PER-PART",
                                "B-PERCENT",
                                "I-PERCENT",
                                "B-PERCENTAGE",
                                "I-PERCENTAGE",
                                "B-PERIOD",
                                "I-PERIOD",
                                "B-PET_NAME",
                                "I-PET_NAME",
                                "B-PHONE",
                                "I-PHONE",
                                "B-POSITION",
                                "I-POSITION",
                                "B-PRODUCT",
                                "I-PRODUCT",
                                "B-PROJECT",
                                "I-PROJECT",
                                "B-QUANTITY",
                                "I-QUANTITY",
                                "B-RELIGION",
                                "I-RELIGION",
                                "B-RELIGION-DERIV",
                                "I-RELIGION-DERIV",
                                "B-TIME",
                                "I-TIME",
                                "B-TITLE_AFFIX",
                                "I-TITLE_AFFIX",
                                "B-GROUP",
                                "I-GROUP",
                                "B-CORPORATION",
                                "I-CORPORATION",
                                "B-CREATIVE_WORK",
                                "I-CREATIVE_WORK",

                            ]
                        )
                    ),
                }
            ),
            supervised_keys=None,
            homepage="https://arxiv.org/pdf/2412.09587",
            citation=_CITATION,
        )

    def _split_generators(self, dl_manager):
        """Returns SplitGenerators."""
        urls_to_download = {
            "main_dir": f"{_URL}",
        }
        downloaded_files = dl_manager.download_and_extract(urls_to_download)
        open_ner_dir = downloaded_files["main_dir"]
        parts = self.config.name.split("_")
        lang = parts[-1]
        dataset_name = "_".join(parts[:-1])
        config_path = f"{dataset_name}/{lang}"
        dataset_dir = os.path.join(open_ner_dir, "standardized", config_path)
        if os.path.exists(f"{dataset_dir}/{_DEV_FILE}"):
            return [
                datasets.SplitGenerator(
                    name=datasets.Split.TRAIN,
                    gen_kwargs={"filepath": f"{dataset_dir}/{_TRAINING_FILE}"},
                ),
                datasets.SplitGenerator(
                    name=datasets.Split.VALIDATION,
                    gen_kwargs={"filepath": f"{dataset_dir}/{_DEV_FILE}"},
                ),
                datasets.SplitGenerator(
                    name=datasets.Split.TEST,
                    gen_kwargs={"filepath": f"{dataset_dir}/{_TEST_FILE}"},
                ),
            ]
        else:
            return [
                datasets.SplitGenerator(
                    name=datasets.Split.TRAIN,
                    gen_kwargs={"filepath": f"{dataset_dir}/{_TRAINING_FILE}"},
                ),
                datasets.SplitGenerator(
                    name=datasets.Split.TEST,
                    gen_kwargs={"filepath": f"{dataset_dir}/{_TEST_FILE}"},
                ),
            ]

    def _generate_examples(self, filepath):
        logger.info("⏳ Generating examples from = %s", filepath)
        with open(filepath, encoding="utf-8") as f:
            guid = 0
            tokens = []
            ner_tags = []
            for line in f:
                if line == "" or line == "\n":
                    if tokens:
                        yield guid, {
                            "id": str(guid),
                            "tokens": tokens,
                            "ner_labels": ner_tags,
                            "ner_tags": ner_tags,
                        }
                        guid += 1
                        tokens = []
                        ner_tags = []
                else:
                    # Masakhaner tokens are space separated
                    splits = line.split(" ")
                    tokens.append(splits[0])
                    ner_tags.append(splits[1].rstrip())
            # last example
            if tokens:
                yield guid, {
                    "id": str(guid),
                    "tokens": tokens,
                    "ner_labels": ner_tags,
                    "ner_tags": ner_tags,
                }
