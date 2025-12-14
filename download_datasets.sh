set -euo pipefail

DOWNLOAD_SCRIPTS_DIR="scripts"

# AQMAR --------------------------------------------------------------------------------------------
echo "Downloading AQMAR"
AQMAR_RAW="orig/AQMAR/ara/"
mkdir -p $AQMAR_RAW

wget -nc https://raw.githubusercontent.com/LiyuanLucasLiu/ArabicNER/master/data/dev.txt -P $AQMAR_RAW/
wget -nc https://raw.githubusercontent.com/LiyuanLucasLiu/ArabicNER/master/data/test.txt -P $AQMAR_RAW/
wget -nc https://raw.githubusercontent.com/LiyuanLucasLiu/ArabicNER/master/data/train.txt -P $AQMAR_RAW/

# CONLL-02 -----------------------------------------------------------------------------------------
echo "Downloading CONLL-02"
CONLL02_NLD="orig/CONLL02/nld/"
CONLL02_SPA="orig/CONLL02/spa/"

mkdir -p $CONLL02_NLD
mkdir -p $CONLL02_SPA

wget -nc https://www.clips.uantwerpen.be/conll2002/ner/data/ned.train -P $CONLL02_NLD
wget -nc https://www.clips.uantwerpen.be/conll2002/ner/data/ned.testa -P $CONLL02_NLD
wget -nc https://www.clips.uantwerpen.be/conll2002/ner/data/ned.testb -P $CONLL02_NLD

wget -nc https://www.clips.uantwerpen.be/conll2002/ner/data/esp.train -P $CONLL02_SPA
wget -nc https://www.clips.uantwerpen.be/conll2002/ner/data/esp.testa -P $CONLL02_SPA
wget -nc https://www.clips.uantwerpen.be/conll2002/ner/data/esp.testb -P $CONLL02_SPA

# DaNE ---------------------------------------------------------------------------------------------
echo "Downloading DaNE"
DaNE_DIR="orig/DaNE/dan/"
python "$DOWNLOAD_SCRIPTS_DIR/download_dane.py" $DaNE_DIR

# EIEC  --------------------------------------------------------------------------------------------
echo "Downloading EIEC"
EIEC_DIR="orig/EIEC/eus/"
wget -nc http://ixa2.si.ehu.eus/eiec/eiec_v1.0.tgz -P $EIEC_DIR
(cd $EIEC_DIR && tar -xvf  eiec_v1.0.tgz && rm eiec_v1.0.tgz)

# EverestNER ---------------------------------------------------------------------------------------
EVEREST_DIR="orig/EverestNER/nep/"
wget -nc https://raw.githubusercontent.com/nowalab/everest-ner/main/EverestNER-train-bio.txt -P $EVEREST_DIR
wget -nc https://raw.githubusercontent.com/nowalab/everest-ner/main/EverestNER-test-bio.txt -P $EVEREST_DIR

# HiNER --------------------------------------------------------------------------------------------
HINER_DIR="orig/HiNER/hin/"
wget -nc https://raw.githubusercontent.com/cfiltnlp/HiNER/main/data/original/train.conll -P $HINER_DIR
wget -nc https://raw.githubusercontent.com/cfiltnlp/HiNER/main/data/original/validation.conll -P $HINER_DIR
wget -nc https://raw.githubusercontent.com/cfiltnlp/HiNER/main/data/original/test.conll -P $HINER_DIR

# hr500k -------------------------------------------------------------------------------------------
HR500K_DIR="orig/hr500k/hrv/"
wget -nc https://www.clarin.si/repository/xmlui/bitstream/handle/11356/1792/hr500k.conllup -P $HR500K_DIR

# ssj500k ------------------------------------------------------------------------------------------
SSJ500KDIR="orig/ssj500k/"
wget -nc https://www.clarin.si/repository/xmlui/bitstream/handle/11356/1747/SUK.CoNLL-U.zip -P $SSJ500KDIR
# ssj500k-syn.ud.conllu has the necessary NER info
(cd $SSJ500KDIR && unzip -o  SUK.CoNLL-U.zip && rm SUK.CoNLL-U.zip)

# Try to follow this repo for making splits: https://github.com/TajaKuzman/NER-recognition/tree/master

# UD_Japanese-GSD ----------------------------------------------------------------------------------
JAPANESE_GSD="orig/Japanese_GSD/jap/"
wget -nc https://raw.githubusercontent.com/megagonlabs/UD_Japanese-GSD/master/stanza/train.bio -P $JAPANESE_GSD
wget -nc https://raw.githubusercontent.com/megagonlabs/UD_Japanese-GSD/master/stanza/dev.bio -P $JAPANESE_GSD
wget -nc https://raw.githubusercontent.com/megagonlabs/UD_Japanese-GSD/master/stanza/test.bio -P $JAPANESE_GSD

# KazNERD ------------------------------------------------------------------------------------------
KazNERD_DIR="orig/KazNERD/kaz/"
wget -nc https://raw.githubusercontent.com/IS2AI/KazNERD/main/KazNERD/IOB2_train.txt -P $KazNERD_DIR
wget -nc https://raw.githubusercontent.com/IS2AI/KazNERD/main/KazNERD/IOB2_valid.txt -P $KazNERD_DIR
wget -nc https://raw.githubusercontent.com/IS2AI/KazNERD/main/KazNERD/IOB2_test.txt -P $KazNERD_DIR

# KIND (Italian) -----------------------------------------------------------------------------------
KIND_DIR="orig/KIND/ita/"
wget -nc https://raw.githubusercontent.com/dhfbk/KIND/main/dataset/degasperi_test.tsv -P $KIND_DIR
wget -nc https://raw.githubusercontent.com/dhfbk/KIND/main/dataset/degasperi_train.tsv -P $KIND_DIR
wget -nc https://raw.githubusercontent.com/dhfbk/KIND/main/dataset/fiction_test.tsv -P $KIND_DIR
wget -nc https://raw.githubusercontent.com/dhfbk/KIND/main/dataset/fiction_train.tsv -P $KIND_DIR
wget -nc https://raw.githubusercontent.com/dhfbk/KIND/main/dataset/moro_test.tsv -P $KIND_DIR
wget -nc https://raw.githubusercontent.com/dhfbk/KIND/main/dataset/moro_train.tsv -P $KIND_DIR
wget -nc https://raw.githubusercontent.com/dhfbk/KIND/main/dataset/wikinews_test.tsv -P $KIND_DIR
wget -nc https://raw.githubusercontent.com/dhfbk/KIND/main/dataset/wikinews_train.tsv -P $KIND_DIR

./scripts/concatenate.sh $KIND_DIR "$KIND_DIR/concat"

# L3Cube MahaNER -----------------------------------------------------------------------------------
L3CUBE_DIR="orig/L3Cube_MahaNER/mar/"
wget -nc https://raw.githubusercontent.com/l3cube-pune/MarathiNLP/main/L3Cube-MahaNER/IOB/test_iob.txt -P $L3CUBE_DIR
wget -nc https://raw.githubusercontent.com/l3cube-pune/MarathiNLP/main/L3Cube-MahaNER/IOB/valid_iob.txt -P $L3CUBE_DIR
wget -nc https://raw.githubusercontent.com/l3cube-pune/MarathiNLP/main/L3Cube-MahaNER/IOB/train_iob.txt -P $L3CUBE_DIR

# MasakhaNER 1.0 -----------------------------------------------------------------------------------
MASAKHANER_DIR="orig/MasakhaNER/"
wget -nc https://github.com/masakhane-io/masakhane-ner/raw/9745180390b3507858ea57f7b1e4f8a944d280fc/data/amh.zip -P $MASAKHANER_DIR
wget -nc https://github.com/masakhane-io/masakhane-ner/raw/9745180390b3507858ea57f7b1e4f8a944d280fc/data/hau.zip -P $MASAKHANER_DIR
wget -nc https://github.com/masakhane-io/masakhane-ner/raw/9745180390b3507858ea57f7b1e4f8a944d280fc/data/ibo.zip -P $MASAKHANER_DIR
wget -nc https://github.com/masakhane-io/masakhane-ner/raw/9745180390b3507858ea57f7b1e4f8a944d280fc/data/kin.zip -P $MASAKHANER_DIR
wget -nc https://github.com/masakhane-io/masakhane-ner/raw/9745180390b3507858ea57f7b1e4f8a944d280fc/data/lug.zip -P $MASAKHANER_DIR
wget -nc https://github.com/masakhane-io/masakhane-ner/raw/9745180390b3507858ea57f7b1e4f8a944d280fc/data/luo.zip -P $MASAKHANER_DIR
wget -nc https://github.com/masakhane-io/masakhane-ner/raw/9745180390b3507858ea57f7b1e4f8a944d280fc/data/pcm.zip -P $MASAKHANER_DIR
wget -nc https://github.com/masakhane-io/masakhane-ner/raw/9745180390b3507858ea57f7b1e4f8a944d280fc/data/swa.zip -P $MASAKHANER_DIR
wget -nc https://github.com/masakhane-io/masakhane-ner/raw/9745180390b3507858ea57f7b1e4f8a944d280fc/data/wol.zip -P $MASAKHANER_DIR
wget -nc https://github.com/masakhane-io/masakhane-ner/raw/9745180390b3507858ea57f7b1e4f8a944d280fc/data/yor.zip -P $MASAKHANER_DIR

(cd $MASAKHANER_DIR && for file in ./*; do unzip -o  $file; done && rm *.zip)

# MasakhaNER 2.0 -----------------------------------------------------------------------------------
MASAKHANER_2_DIR="orig/MasakhaNER_2.0/"
for MASA_LANG in bam bbj ewe fon hau ibo kin lug luo mos nya pcm sna swa tsn twi wol xho yor zul;
do
  mkdir -p "$MASAKHANER_2_DIR/$MASA_LANG"
wget  "https://raw.githubusercontent.com/masakhane-io/masakhane-ner/refs/heads/main/MasakhaNER2.0/data/$MASA_LANG/dev.txt" -O "$MASAKHANER_2_DIR/$MASA_LANG/dev.txt"
wget  "https://raw.githubusercontent.com/masakhane-io/masakhane-ner/refs/heads/main/MasakhaNER2.0/data/$MASA_LANG/test.txt" -O "$MASAKHANER_2_DIR/$MASA_LANG/test.txt"
wget  "https://raw.githubusercontent.com/masakhane-io/masakhane-ner/refs/heads/main/MasakhaNER2.0/data/$MASA_LANG/train.txt" -O "$MASAKHANER_2_DIR/$MASA_LANG/train.txt"
done


# NorNE --------------------------------------------------------------------------------------------
NORNE_NNO_DIR="orig/NorNE/nno/"
NORNE_NOB_DIR="orig/NorNE/nob/"
wget -nc https://raw.githubusercontent.com/ltgoslo/norne/master/ud/nno/no_nynorsk-ud-dev.conllu -P $NORNE_NNO_DIR
wget -nc https://raw.githubusercontent.com/ltgoslo/norne/master/ud/nno/no_nynorsk-ud-train.conllu -P $NORNE_NNO_DIR
wget -nc https://raw.githubusercontent.com/ltgoslo/norne/master/ud/nno/no_nynorsk-ud-test.conllu -P $NORNE_NNO_DIR

wget -nc https://raw.githubusercontent.com/ltgoslo/norne/master/ud/nob/no_bokmaal-ud-dev.conllu -P $NORNE_NOB_DIR
wget -nc https://raw.githubusercontent.com/ltgoslo/norne/master/ud/nob/no_bokmaal-ud-train.conllu -P $NORNE_NOB_DIR
wget -nc https://raw.githubusercontent.com/ltgoslo/norne/master/ud/nob/no_bokmaal-ud-test.conllu -P $NORNE_NOB_DIR

# RONEC -------------------------------------------------------------------------------------------
RONEC_DIR="orig/RONEC/ron/"
wget -nc https://raw.githubusercontent.com/dumitrescustefan/ronec/master/data/valid.json -P $RONEC_DIR
wget -nc https://raw.githubusercontent.com/dumitrescustefan/ronec/master/data/train.json -P $RONEC_DIR
wget -nc https://raw.githubusercontent.com/dumitrescustefan/ronec/master/data/test.json -P $RONEC_DIR


# TurkuNLP -----------------------------------------------------------------------------------------
TURKUNLP_DIR="orig/TurkuNLP/fin/"
wget -nc https://raw.githubusercontent.com/TurkuNLP/turku-ner-corpus/master/data/conll/dev.tsv -P $TURKUNLP_DIR
wget -nc https://raw.githubusercontent.com/TurkuNLP/turku-ner-corpus/master/data/conll/train.tsv -P $TURKUNLP_DIR
wget -nc https://raw.githubusercontent.com/TurkuNLP/turku-ner-corpus/master/data/conll/test.tsv -P $TURKUNLP_DIR

# Tweebank -----------------------------------------------------------------------------------------
Tweebank_DIR="orig/Tweebank/eng/"
wget -nc https://raw.githubusercontent.com/mit-ccc/TweebankNLP/main/Tweebank-NER-v1.0/dev.bio -P $Tweebank_DIR
wget -nc https://raw.githubusercontent.com/mit-ccc/TweebankNLP/main/Tweebank-NER-v1.0/train.bio -P $Tweebank_DIR
wget -nc https://raw.githubusercontent.com/mit-ccc/TweebankNLP/main/Tweebank-NER-v1.0/test.bio -P $Tweebank_DIR

# WikiGoldSK ---------------------------------------------------------------------------------------
WIKIGOLDSK_DIR="orig/WikiGoldSK/slk/"
wget -nc https://raw.githubusercontent.com/NaiveNeuron/WikiGoldSK/master/data/dev.txt -P $WIKIGOLDSK_DIR
wget -nc https://raw.githubusercontent.com/NaiveNeuron/WikiGoldSK/master/data/train.txt -P $WIKIGOLDSK_DIR
wget -nc https://raw.githubusercontent.com/NaiveNeuron/WikiGoldSK/master/data/test.txt -P $WIKIGOLDSK_DIR

# Make directories for manual downloaded datasets------
mkdir -p "orig/ThaiNNER/tha/"
mkdir -p "orig/GermEval/deu/"

# elNER --------------------------------------------------------------------------------------------
elNER_DIR="orig/elNER/ell"
mkdir -p $elNER_DIR

wget -nc  https://github.com/nmpartzio/elNER/raw/master/dataset/elNER18/IOB2.tar.gz -P $elNER_DIR

(cd $elNER_DIR && tar -xvf IOB2.tar.gz && rm IOB2.tar.gz)


# NEMO UD Hebrew -----------------------------------------------------------------------------------
NEMO_UD="orig/NEMO_UD/heb"
mkdir -p $NEMO_UD

wget  https://raw.githubusercontent.com/OnlpLab/NEMO-Corpus/main/data/ud/gold/token-single_gold_dev.bmes -O "$NEMO_UD/dev.txt"
wget  https://raw.githubusercontent.com/OnlpLab/NEMO-Corpus/main/data/ud/gold/token-single_gold_test.bmes -O "$NEMO_UD/test.txt"
wget  https://raw.githubusercontent.com/OnlpLab/NEMO-Corpus/main/data/ud/gold/token-single_gold_train.bmes -O "$NEMO_UD/train.txt"

# NEMO SPMRL Hebrew -----------------------------------------------------------------------------------
NEMO_SPMRL="orig/NEMO_SPMRL/heb"
mkdir -p $NEMO_SPMRL

wget  https://raw.githubusercontent.com/OnlpLab/NEMO-Corpus/main/data/spmrl/gold/token-single_gold_dev.bmes -O "$NEMO_SPMRL/dev.txt"
wget  https://raw.githubusercontent.com/OnlpLab/NEMO-Corpus/main/data/spmrl/gold/token-single_gold_test.bmes -O "$NEMO_SPMRL/test.txt"
wget  https://raw.githubusercontent.com/OnlpLab/NEMO-Corpus/main/data/spmrl/gold/token-single_gold_train.bmes -O "$NEMO_SPMRL/train.txt"

# Ancora Spanish / Catalan -----------------------------------------------------------------------------------
ANCORA_DIR="orig/AnCora/"
ANCORA_SPA="$ANCORA_DIR/spa"
ANCORA_CAT="$ANCORA_DIR/cat"

mkdir -p $ANCORA_CAT
mkdir -p $ANCORA_SPA

wget  https://raw.githubusercontent.com/ragerri/evaluation-spanish-language-models/main/ancora_ner/dev.tsv -O "$ANCORA_SPA/dev.txt"
wget  https://raw.githubusercontent.com/ragerri/evaluation-spanish-language-models/main/ancora_ner/train.tsv -O "$ANCORA_SPA/train.txt"
wget  https://raw.githubusercontent.com/ragerri/evaluation-spanish-language-models/main/ancora_ner/test.tsv -O "$ANCORA_SPA/test.txt"

wget  https://huggingface.co/datasets/projecte-aina/ancora-ca-ner/resolve/main/OLD/dev.conll -O "$ANCORA_CAT/dev.txt"
wget  https://huggingface.co/datasets/projecte-aina/ancora-ca-ner/resolve/main/OLD/train.conll -O "$ANCORA_CAT/train.txt"
wget  https://huggingface.co/datasets/projecte-aina/ancora-ca-ner/resolve/main/OLD/test.conll -O "$ANCORA_CAT/test.txt"

# Galician --------------------------------------
SLI_GALICIAN="orig/SLI_Galician_Corpora/glg"
mkdir -p $SLI_GALICIAN
wget  https://raw.githubusercontent.com/cpalenmichel/SLI_NERC_Galician_Gold_CoNLL.1.0-repaired-label-transitions/main/test.txt -O "$SLI_GALICIAN/test.txt"
wget  https://raw.githubusercontent.com/cpalenmichel/SLI_NERC_Galician_Gold_CoNLL.1.0-repaired-label-transitions/main/train.txt -O "$SLI_GALICIAN/train.txt"


# UNER datasets ---------------------------------------------------------------

CHINESE_GSD="orig/UNER_Chinese_GSD/cmn"
CHINESE_GSDSIMP="orig/UNER_Chinese_GSDSIMP/cmn"
ENG_EWT="orig/UNER_English_EWT/eng"
PORT_BOSQUE="orig/UNER_Portuguese-Bosque/por"
SLOVAK_SNK="orig/UNER_Slovak_SNK/slk"
SWEDISH_TALKBANKEN="orig/UNER_Swedish_Talkbanken/swe"
NARABIZI="orig/UNER_Maghrebi_Arabic_French-Arabizi/arq"

for DIR in "$CHINESE_GSD" "$CHINESE_GSDSIMP" "$ENG_EWT" "$PORT_BOSQUE" "$SLOVAK_SNK" "$SWEDISH_TALKBANKEN" "$NARABIZI";
  do mkdir -p $DIR;
done

wget  https://raw.githubusercontent.com/UniversalNER/UNER_Chinese-GSD/master/zh_gsd-ud-dev.iob2 -O "$CHINESE_GSD/dev.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_Chinese-GSD/master/zh_gsd-ud-test.iob2 -O "$CHINESE_GSD/test.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_Chinese-GSD/master/zh_gsd-ud-train.iob2 -O "$CHINESE_GSD/train.iob2"

wget  https://raw.githubusercontent.com/UniversalNER/UNER_Chinese-GSDSIMP/master/zh_gsdsimp-ud-dev.iob2 -O "$CHINESE_GSDSIMP/dev.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_Chinese-GSDSIMP/master/zh_gsdsimp-ud-test.iob2 -O "$CHINESE_GSDSIMP/test.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_Chinese-GSDSIMP/master/zh_gsdsimp-ud-train.iob2 -O "$CHINESE_GSDSIMP/train.iob2"

wget  https://raw.githubusercontent.com/UniversalNER/UNER_English-EWT/master/en_ewt-ud-dev.iob2 -O "$ENG_EWT/dev.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_English-EWT/master/en_ewt-ud-test.iob2 -O "$ENG_EWT/test.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_English-EWT/master/en_ewt-ud-train.iob2 -O "$ENG_EWT/train.iob2"

wget  https://raw.githubusercontent.com/UniversalNER/UNER_Portuguese-Bosque/master/pt_bosque-ud-dev.iob2 -O "$PORT_BOSQUE/dev.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_Portuguese-Bosque/master/pt_bosque-ud-test.iob2 -O "$PORT_BOSQUE/test.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_Portuguese-Bosque/master/pt_bosque-ud-train.iob2 -O "$PORT_BOSQUE/train.iob2"

wget  https://raw.githubusercontent.com/UniversalNER/UNER_Slovak-SNK/master/sk_snk-ud-dev.iob2 -O "$SLOVAK_SNK/dev.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_Slovak-SNK/master/sk_snk-ud-test.iob2 -O "$SLOVAK_SNK/test.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_Slovak-SNK/master/sk_snk-ud-train.iob2 -O "$SLOVAK_SNK/train.iob2"

wget  https://raw.githubusercontent.com/UniversalNER/UNER_Swedish-Talbanken/master/sv_talbanken-ud-dev.iob2 -O "$SWEDISH_TALKBANKEN/dev.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_Swedish-Talbanken/master/sv_talbanken-ud-test.iob2 -O "$SWEDISH_TALKBANKEN/test.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_Swedish-Talbanken/master/sv_talbanken-ud-train.iob2 -O "$SWEDISH_TALKBANKEN/train.iob2"

wget  https://raw.githubusercontent.com/UniversalNER/UNER_Maghrebi_Arabic_French-Arabizi/refs/heads/master/qaf_arabizi-ud-dev.iob2 -O "$NARABIZI/dev.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_Maghrebi_Arabic_French-Arabizi/refs/heads/master/qaf_arabizi-ud-test.iob2 -O "$NARABIZI/test.iob2"
wget  https://raw.githubusercontent.com/UniversalNER/UNER_Maghrebi_Arabic_French-Arabizi/refs/heads/master/qaf_arabizi-ud-train.iob2 -O "$NARABIZI/train.iob2"

#BarNER --------------------------------------------------------------------------------------------
BARNER="orig/BarNER/bar"
mkdir -p $BARNER
wget https://raw.githubusercontent.com/mainlp/BarNER/refs/heads/main/data/BarNER-final/bar-wiki-dev.tsv -O "$BARNER/dev.txt"
wget https://raw.githubusercontent.com/mainlp/BarNER/refs/heads/main/data/BarNER-final/bar-wiki-train.tsv -O "$BARNER/train.txt"
wget https://raw.githubusercontent.com/mainlp/BarNER/refs/heads/main/data/BarNER-final/bar-wiki-test.tsv -O "$BARNER/test.txt"

# WNUT17 -------------------------------------------------------------------------------------------
WNUT17="orig/WNUT17/eng"
mkdir -p $WNUT17
wget https://raw.githubusercontent.com/leondz/emerging_entities_17/refs/heads/master/wnut17train.conll -O "$WNUT17/train.txt"
wget https://raw.githubusercontent.com/leondz/emerging_entities_17/refs/heads/master/emerging.dev.conll -O "$WNUT17/dev.txt"
wget https://raw.githubusercontent.com/leondz/emerging_entities_17/refs/heads/master/emerging.test.annotated -O "$WNUT17/test.txt"

# ArmanPersoNER Persian ----------------------------------------------------------------------------
ARMANPERSONER="orig/ArmanPersoNER/fas"
mkdir -p $ARMANPERSONER

wget https://github.com/HaniehP/PersianNER/raw/refs/heads/master/ArmanPersoNERCorpus.zip -O "$ARMANPERSONER/ArmanPersoNERCorpus.zip"
(cd $ARMANPERSONER &&  unzip -o ArmanPersoNERCorpus.zip && rm ArmanPersoNERCorpus.zip)
