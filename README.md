<img src="openNER_banner.png"></img>

# OpenNER 1.0: Standardized Open-Access Named Entity Recognition Datasets in 50+ Languages

OpenNER 1.0 is a standardized collection of openly-available named entity recognition (NER) datasets. OpenNER contains 34 NER corpora that span 51 languages, human-annotated in varying named entity ontologies.

OpenNER was originally presented in [OpenNER 1.0: Standardized Open-Access Named Entity Recognition Datasets in 50+ Languages
](https://aclanthology.org/2025.emnlp-main.1708/).
If you use OpenNER in your work please cite our paper.
```
@inproceedings{palen-michel-etal-2025-openner,
    title = "{O}pen{NER} 1.0: Standardized Open-Access Named Entity Recognition Datasets in 50+ Languages",
    author = {Palen-Michel, Chester  and
      Pickering, Maxwell  and
      Kruse, Maya  and
      S{\"a}lev{\"a}, Jonne  and
      Lignos, Constantine},
    editor = "Christodoulopoulos, Christos  and
      Chakraborty, Tanmoy  and
      Rose, Carolyn  and
      Peng, Violet",
    booktitle = "Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing",
    month = nov,
    year = "2025",
    address = "Suzhou, China",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2025.emnlp-main.1708/",
    doi = "10.18653/v1/2025.emnlp-main.1708",
    pages = "33637--33662",
    ISBN = "979-8-89176-332-6",
    abstract = "We present OpenNER 1.0, a standardized collection of openly-available named entity recognition (NER) datasets.OpenNER contains 36 NER corpora that span 52 languages, human-annotated in varying named entity ontologies.We correct annotation format issues, standardize the original datasets into a uniform representation with consistent entity type names across corpora, and provide the collection in a structure that enables research in multilingual and multi-ontology NER.We provide baseline results using three pretrained multilingual language models and two large language models to compare the performance of recent models and facilitate future research in NER.We find that no single model is best in all languages and that significant work remains to obtain high performance from LLMs on the NER task.OpenNER is released at https://github.com/bltlab/open-ner."
}```

# Creation Process of Open NER

## Instructions to Reproduce Open NER Dataset

Step by step instructions on how Open NER is created, standardized, etc.
Includes provenance of each dataset. 

First create a python environment and `pip install -r requirements.txt`.
You also need to use GNU Sed. 
The scripts will not run with Mac's default `sed`. If you run into the below or a similar issue:
```shell
sed: 1: "conll-formatted/Masakha ...": command c expects \ followed by text
```
Install `sed` from Homebrew and follow the instructions to use it as `sed` instead of `gsed`.

The easiest way to build the dataset is:
1) Run `./prep_data.sh`. This will run all the other scripts described below that convert to CoNLL format, repair invalid label transitions, and and unify the entity labels.

### Obtaining Raw Original Datasets
If you need to re-download the original datasets:
Run `./download_datasets.sh` then download GermEval and ThaiNNER manually.

`./download_datasets.sh` will download most of the datasets.

You'll need to download the following manually:

### GermEval:
Project info: https://sites.google.com/site/germeval2014ner/data
Google Drive: https://drive.google.com/drive/folders/1kC0I2UGl2ltrluI9NqDjaQJGw5iliw_J

Download GermEval and save the tsv files to `orig/GermEval/deu`.
The directory structure should be `orig/GermEval/deu/Data and Task Setup`

### ThaiNNER:
Download the data from here: 
https://drive.google.com/drive/folders/1Dy-360iZ9hIA-xA0yizSwmpM8sx6rrjJ
`scb-nner-th-2022` folder
Will make use of `postproc_conll`.
Place it in  `orig/ThaiNNER/tha/` so the structure is `orig/ThaiNNER/tha/postproc_conll`

## Processing the original datasets to a CoNLL format

### Ensure data is in CoNLL-style format
One token per line sentences separated by line breaks.
`./conll_format.sh` to run this step.
Most datasets are already formatted this way and copied over. 
Some datasets are converted from BIOES to BIO

## Repair Invalid Label Transitions
`./run_repairs.sh` uses seqscore to repair datasets with invalid transitions. 
Datasets without invalid transitions are copied over.

### Invalid Label Sequences

CONLL-02 Spanish dev test train 
- one in each file, mostly I- at beginning of sentence
- possible sentence break issues
- repaired with conlleval strategy

Everest train
- धादिङ B-Location समाज I-Organization
- "Dhading Society", probably should all be ORG or two entities: LOC ORG
- Since in train, for ease of automating, seqscore repair conlleval

KazNERD train
- many invalid transitions
- used repair conlleval

L3Cube MahaNER train dev test
- repaired with seqscore conlleval strategy

WikiGoldSK test train
- repaired with seqscore conlleval strategy
- 'I-LOC' for token 'Európy' in test
- 5 invalid transitions in train


## Type Unification

ThaiNNER is first collapsed to its ten parent types.
`./run_type_unification.sh`
We convert and map all entity type names to a standard. 
"ORG": ["ORG", "Organization", "ORGANIZATION", "ORGANISATION", "org", "NEO"]

At this stage we only standardize names of entity types.
There may be some difference in annotation guidelines for these types,
but in general, they must be as close as possible to the same intended type.
For example, we do not collapse DATETIME with DATE and TIME at this point.

## Adding a Dataset to OpenNER

First, be sure the dataset you wish to add is

1. Has a license allowing it to be redistributed openly. 
2. Is manually annotated by humans.
3. Has train / test splits. 
4. Is tokenized and in a conll-like format or can be easily converted. 

If you would like to add a dataset to OpenNER, create a fork of this repo and add your dataset to 
the relevant scripts, then make a pull request. 
You'll need to add the dataset to `download_datasets.sh` script, and then add steps to 
format and standardize by adding your dataset to each of the intermediate scripts 
called by `prep_data.sh`.
