# Script standardizes file names and converts all original datasets to CoNLL format
# Also creates splits for datasets lacking canonical splits (ssj500k)
set -euo pipefail

DOWNLOAD_SCRIPTS_DIR="scripts"

CONLL_FORMATTED_DIR="conll-formatted"
mkdir -p $CONLL_FORMATTED_DIR

# AQMAR --------------------------------------------------------------------------------------------
echo "Copying AQMAR"
AQMAR_PATH="AQMAR/ara/"
AQMAR_RAW="orig/AQMAR/ara/"
AQMAR_CONLL="$CONLL_FORMATTED_DIR/$AQMAR_PATH"
mkdir -p $AQMAR_CONLL

cp $AQMAR_RAW/* $AQMAR_CONLL/


# CONLL-02 -----------------------------------------------------------------------------------------
echo "Copying CONLL-02"
CONLL02_NLD="orig/CONLL02/nld/"
CONLL02_SPA="orig/CONLL02/spa/"

CONLL_NLD="CONLL02/nld/"
CONLL_SPA="CONLL02/spa/"

CONLL_CONLL_NLD="$CONLL_FORMATTED_DIR/$CONLL_NLD"
CONLL_CONLL_SPA="$CONLL_FORMATTED_DIR/$CONLL_SPA"

mkdir -p $CONLL_CONLL_NLD
mkdir -p $CONLL_CONLL_SPA

# CONLL02 downloads as iso-8859-1, script converts to UTF8
python $DOWNLOAD_SCRIPTS_DIR/fix_encoding.py $CONLL02_NLD/*.train $CONLL_CONLL_NLD/train.txt
python $DOWNLOAD_SCRIPTS_DIR/fix_encoding.py $CONLL02_NLD/*.testa $CONLL_CONLL_NLD/dev.txt
python $DOWNLOAD_SCRIPTS_DIR/fix_encoding.py $CONLL02_NLD/*.testb $CONLL_CONLL_NLD/test.txt

python $DOWNLOAD_SCRIPTS_DIR/fix_encoding.py $CONLL02_SPA/*.train $CONLL_CONLL_SPA/train.txt
python $DOWNLOAD_SCRIPTS_DIR/fix_encoding.py $CONLL02_SPA/*.testa $CONLL_CONLL_SPA/dev.txt
python $DOWNLOAD_SCRIPTS_DIR/fix_encoding.py $CONLL02_SPA/*.testb $CONLL_CONLL_SPA/test.txt


# DaNE ---------------------------------------------------------------------------------------------
echo "Copying DaNE"
DaNE_ORIG_DIR="orig/DaNE/dan/"
DANE_CONLL_DIR="$CONLL_FORMATTED_DIR/DaNE/dan/"
mkdir -p $DANE_CONLL_DIR

cp $DaNE_ORIG_DIR/* $DANE_CONLL_DIR

# EIEC  --------------------------------------------------------------------------------------------
echo "Copying EIEC"
EIEC_ORIG_DIR="orig/EIEC/eus/eiec_v1.0/"
EIEC_CONLL_DIR="$CONLL_FORMATTED_DIR/EIEC/eus/"
mkdir -p $EIEC_CONLL_DIR
cp "$EIEC_ORIG_DIR/named_ent_eu.train" "$EIEC_CONLL_DIR/train.txt"
cp "$EIEC_ORIG_DIR/named_ent_eu.test" "$EIEC_CONLL_DIR/test.txt"

# EverestNER ---------------------------------------------------------------------------------------
echo "Copying EverestNER"
EVEREST_DIR="orig/EverestNER/nep/"
EVEREST_CONLL_DIR="$CONLL_FORMATTED_DIR/EverestNER/nep/"
mkdir -p $EVEREST_CONLL_DIR
cp $EVEREST_DIR/*train* $EVEREST_CONLL_DIR/train.txt
cp $EVEREST_DIR/*test* $EVEREST_CONLL_DIR/test.txt


# GermEval -----------------------------------------------------------------------------------------
echo "Copying GermEval"
GERMEVAL_DIR=$(echo "orig/GermEval/deu/Data and Task Setup/")

GERMEVAL_CONLL_DIR=$CONLL_FORMATTED_DIR/"GermEval/deu/"
mkdir -p $GERMEVAL_CONLL_DIR
python scripts/germ_eval_to_conll.py "$GERMEVAL_DIR"/*train* $GERMEVAL_CONLL_DIR/train.txt
python scripts/germ_eval_to_conll.py "$GERMEVAL_DIR"/*dev* $GERMEVAL_CONLL_DIR/dev.txt
python scripts/germ_eval_to_conll.py "$GERMEVAL_DIR"/*test.tsv $GERMEVAL_CONLL_DIR/test.txt

# HiNER --------------------------------------------------------------------------------------------
echo "Copying HiNER"
HINER_DIR="orig/HiNER/hin/"
HINER_CONLL_DIR="$CONLL_FORMATTED_DIR/HiNER/hin/"
mkdir -p $HINER_CONLL_DIR
cp $HINER_DIR/train.* $HINER_CONLL_DIR/train.txt
cp $HINER_DIR/validation.* $HINER_CONLL_DIR/dev.txt
cp $HINER_DIR/test.* $HINER_CONLL_DIR/test.txt

# hr500k -------------------------------------------------------------------------------------------
echo "Converting hr500k to basic conll format"
HR500K_DIR="orig/hr500k/hrv/"
python $DOWNLOAD_SCRIPTS_DIR/hrvssj_to_conll.py $HR500K_DIR/hr500k.conllup  "$CONLL_FORMATTED_DIR/hr500k/hrv"

# ssj500k ------------------------------------------------------------------------------------------
echo "Converting ssj500k to basic conll format"
SSJ500KDIR="orig/ssj500k/SUK.CoNLL-U/"

python $DOWNLOAD_SCRIPTS_DIR/ssj_to_conll.py $SSJ500KDIR/ssj500k-syn.ud.conllu  "$CONLL_FORMATTED_DIR/ssj500k/slv"

# UD_Japanese-GSD ----------------------------------------------------------------------------------
echo "Copying Japanese_GSD"
JAPANESE_GSD="orig/Japanese_GSD/jap/"
JAPANESE_CONLL_DIR="$CONLL_FORMATTED_DIR/Japanese_GSD/jap/"
mkdir -p $JAPANESE_CONLL_DIR
cp $JAPANESE_GSD/train.* $JAPANESE_CONLL_DIR/train.txt
cp $JAPANESE_GSD/dev.* $JAPANESE_CONLL_DIR/dev.txt
cp $JAPANESE_GSD/test.* $JAPANESE_CONLL_DIR/test.txt

# KazNERD ------------------------------------------------------------------------------------------
echo "Copying KazNERD"
KazNERD_DIR="orig/KazNERD/kaz/"
KazNERD_CONLL_DIR="$CONLL_FORMATTED_DIR/KazNERD/kaz/"
mkdir -p $KazNERD_CONLL_DIR
cp $KazNERD_DIR/*train.* $KazNERD_CONLL_DIR/train.txt
cp $KazNERD_DIR/*valid.* $KazNERD_CONLL_DIR/dev.txt
cp $KazNERD_DIR/*test.* $KazNERD_CONLL_DIR/test.txt

# KIND (Italian) -----------------------------------------------------------------------------------
KIND_DIR="orig/KIND/ita/concat"
KIND_CONLL_DIR="$CONLL_FORMATTED_DIR/KIND/ita/"
mkdir -p $KIND_CONLL_DIR

python scripts/no_BIO_to_IO.py $KIND_DIR/output_train.txt $KIND_CONLL_DIR/train.io.txt
python scripts/no_BIO_to_IO.py $KIND_DIR/output_test.txt $KIND_CONLL_DIR/test.io.txt

for file in $KIND_CONLL_DIR/*.io.txt;
  do seqscore convert $file "${file/io./}"     --input-labels IO --output-labels BIO;
done

# L3Cube MahaNER -----------------------------------------------------------------------------------
echo "Converting L3Cube_MahaNER and getting sentence splits"
L3CUBE_DIR="orig/L3Cube_MahaNER/mar/"
L3CUBE_CONLL_DIR=$CONLL_FORMATTED_DIR/L3Cube_MahaNER/mar/
mkdir -p $L3CUBE_CONLL_DIR
# Script handles sentence splits from column with sentence id and removes header
python $DOWNLOAD_SCRIPTS_DIR/l3_cube_processing.py $L3CUBE_DIR/train* $L3CUBE_CONLL_DIR/train.txt
python $DOWNLOAD_SCRIPTS_DIR/l3_cube_processing.py $L3CUBE_DIR/valid* $L3CUBE_CONLL_DIR/dev.txt
python $DOWNLOAD_SCRIPTS_DIR/l3_cube_processing.py $L3CUBE_DIR/test* $L3CUBE_CONLL_DIR/test.txt

# MasakhaNER ---------------------------------------------------------------------------------------
echo "Copying MasakhaNER"
MASAKHANER_DIR="orig/MasakhaNER/"

MASAKHANER_CONLL_DIR="$CONLL_FORMATTED_DIR/MasakhaNER/"
for LANG_DIR in $MASAKHANER_DIR/*;
  do
  MASAKHANER_CONLL_LANG_DIR=$MASAKHANER_CONLL_DIR/$(basename $LANG_DIR)
  mkdir -p $MASAKHANER_CONLL_LANG_DIR
  cp $LANG_DIR/* $MASAKHANER_CONLL_LANG_DIR
done

# MasakhaNER 2.0 ---------------------------------------------------------------------------------------
echo "Copying MasakhaNER 2.0"
MASAKHANER2_DIR="orig/MasakhaNER_2.0/"

MASAKHANER2_CONLL_DIR="$CONLL_FORMATTED_DIR/MasakhaNER_2.0/"
for LANG_DIR in $MASAKHANER2_DIR/*;
  do
  MASAKHANER2_CONLL_LANG_DIR=$MASAKHANER2_CONLL_DIR/$(basename $LANG_DIR)
  mkdir -p $MASAKHANER2_CONLL_LANG_DIR
  cp $LANG_DIR/* $MASAKHANER2_CONLL_LANG_DIR
done

echo "Removing lines with missing tokens in conll-formatted/MasakhaNER_2.0/xho/train.txt"
sed -i '44520d;74513d' conll-formatted/MasakhaNER_2.0/xho/train.txt

# NorNE -------------------------------------------------------------------------------------------
echo "Converting NorNE from conllu to conll"
NORNE_NNO_DIR="orig/NorNE/nno/"
NORNE_NOB_DIR="orig/NorNE/nob/"

NORNE_CONLL_DIR_NNO=$CONLL_FORMATTED_DIR/"NorNE/nno"
NORNE_CONLL_DIR_NOB=$CONLL_FORMATTED_DIR/"NorNE/nob"

mkdir -p $NORNE_CONLL_DIR_NNO
mkdir -p $NORNE_CONLL_DIR_NOB
python $DOWNLOAD_SCRIPTS_DIR/conllu_to_conll.py $NORNE_NNO_DIR/*train* $NORNE_CONLL_DIR_NNO/train.txt
python $DOWNLOAD_SCRIPTS_DIR/conllu_to_conll.py $NORNE_NNO_DIR/*dev* $NORNE_CONLL_DIR_NNO/dev.txt
python $DOWNLOAD_SCRIPTS_DIR/conllu_to_conll.py $NORNE_NNO_DIR/*test* $NORNE_CONLL_DIR_NNO/test.txt

python $DOWNLOAD_SCRIPTS_DIR/conllu_to_conll.py $NORNE_NOB_DIR/*train* $NORNE_CONLL_DIR_NOB/train.txt
python $DOWNLOAD_SCRIPTS_DIR/conllu_to_conll.py $NORNE_NOB_DIR/*dev* $NORNE_CONLL_DIR_NOB/dev.txt
python $DOWNLOAD_SCRIPTS_DIR/conllu_to_conll.py $NORNE_NOB_DIR/*test* $NORNE_CONLL_DIR_NOB/test.txt


# RONEC -------------------------------------------------------------------------------------------
RONEC_DIR="orig/RONEC/ron/"
RONEC_CONLL_DIR="$CONLL_FORMATTED_DIR/RONEC/ron/"

mkdir -p $RONEC_CONLL_DIR

# Convert json to conll format
python scripts/ronec_to_conll.py $RONEC_DIR/train.json $RONEC_CONLL_DIR/train.txt
python scripts/ronec_to_conll.py $RONEC_DIR/valid.json $RONEC_CONLL_DIR/valid.txt
python scripts/ronec_to_conll.py $RONEC_DIR/test.json $RONEC_CONLL_DIR/test.txt

# ThaiNNER -----------------------------------------------------------------------------------------
echo "Converting ThaiNNER by taking top layer of nested NER and converting BIOES to BIO"
THAINNER_DIR="orig/ThaiNNER/tha/postproc_conll/"
THAINNER_CONLL_DIR=$CONLL_FORMATTED_DIR/"ThaiNNER/tha/"
mkdir -p $THAINNER_CONLL_DIR

# Using only top entity from nested entities
cut -f 1,2 -d " " $THAINNER_DIR/org_test.conll > $THAINNER_CONLL_DIR/"test.bioes.txt"
cut -f 1,2 -d " " $THAINNER_DIR/org_train.conll > $THAINNER_CONLL_DIR/"train.bioes.txt"


seqscore convert --input-labels BIOES --output-labels BIO $THAINNER_CONLL_DIR/"test.bioes.txt" $THAINNER_CONLL_DIR/"test.txt"
seqscore convert --input-labels BIOES --output-labels BIO $THAINNER_CONLL_DIR/"train.bioes.txt" $THAINNER_CONLL_DIR/"train.txt"

# TurkuNLP -----------------------------------------------------------------------------------------
echo "Copying TurkuNLP"
TURKUNLP_DIR="orig/TurkuNLP/fin/"
TURKUNLP_CONLL_DIR=$CONLL_FORMATTED_DIR/"TurkuNLP/fin/"
mkdir -p $TURKUNLP_CONLL_DIR
cp $TURKUNLP_DIR/*train* $TURKUNLP_CONLL_DIR/train.txt
cp $TURKUNLP_DIR/*dev* $TURKUNLP_CONLL_DIR/dev.txt
cp $TURKUNLP_DIR/*test* $TURKUNLP_CONLL_DIR/test.txt

# Tweebank -----------------------------------------------------------------------------------------
echo "Copying Tweebank"
Tweebank_DIR="orig/Tweebank/eng/"
Tweebank_CONLL_DIR=$CONLL_FORMATTED_DIR/"Tweebank/eng/"
mkdir -p $Tweebank_CONLL_DIR
cp $Tweebank_DIR/*train* $Tweebank_CONLL_DIR/train.txt
cp $Tweebank_DIR/*dev* $Tweebank_CONLL_DIR/dev.txt
cp $Tweebank_DIR/*test* $Tweebank_CONLL_DIR/test.txt

# WikiGoldSK ---------------------------------------------------------------------------------------
echo "Copying WikiGOLDSK"
WIKIGOLDSK_DIR="orig/WikiGoldSK/slk/"
WIKIGOLDSK_CONLL_DIR=$CONLL_FORMATTED_DIR/"WikiGoldSK/slk/"
mkdir -p $WIKIGOLDSK_CONLL_DIR
cp $WIKIGOLDSK_DIR/*train* $WIKIGOLDSK_CONLL_DIR/train.txt
cp $WIKIGOLDSK_DIR/*dev* $WIKIGOLDSK_CONLL_DIR/dev.txt
cp $WIKIGOLDSK_DIR/*test* $WIKIGOLDSK_CONLL_DIR/test.txt

# elNER ---------------------------------------------------------------------------------------
echo "Copying elNER"
elNER_DIR="orig/elNER/ell/"
elNER_CONLL_DIR="$CONLL_FORMATTED_DIR/elNER/ell"
mkdir -p $elNER_CONLL_DIR
cp $elNER_DIR/IOB2/*train* $elNER_CONLL_DIR/train.txt
cp $elNER_DIR/IOB2/*dev* $elNER_CONLL_DIR/dev.txt
cp $elNER_DIR/IOB2/*test* $elNER_CONLL_DIR/test.txt

# NEMO Hebrew ---------------------------------------------------------------------------------------
echo "Converting NEMO UD to BIO"
NEMO_UD_DIR="orig/NEMO_UD/heb/"
NEMO_UD_DIR_CONLL="$CONLL_FORMATTED_DIR/NEMO_UD/heb"
mkdir -p $NEMO_UD_DIR_CONLL
seqscore convert --input-labels BIOES --output-labels BIO $NEMO_UD_DIR/"test.txt" $NEMO_UD_DIR_CONLL/"test.txt"
seqscore convert --input-labels BIOES --output-labels BIO $NEMO_UD_DIR/"dev.txt" $NEMO_UD_DIR_CONLL/"dev.txt"
seqscore convert --input-labels BIOES --output-labels BIO $NEMO_UD_DIR/"train.txt" $NEMO_UD_DIR_CONLL/"train.txt"

echo "Converting NEMO SPMRL to BIO"
NEMO_SPMRL_DIR="orig/NEMO_SPMRL/heb/"
NEMO_SPMRL_CONLL="$CONLL_FORMATTED_DIR/NEMO_SPMRL/heb"
mkdir -p $NEMO_SPMRL_CONLL
seqscore convert --input-labels BIOES --output-labels BIO $NEMO_SPMRL_DIR/"test.txt" $NEMO_SPMRL_CONLL/"test.txt"
seqscore convert --input-labels BIOES --output-labels BIO $NEMO_SPMRL_DIR/"dev.txt" $NEMO_SPMRL_CONLL/"dev.txt"
seqscore convert --input-labels BIOES --output-labels BIO $NEMO_SPMRL_DIR/"train.txt" $NEMO_SPMRL_CONLL/"train.txt"

# AnCora ---------------------------------------------
echo "Copying AnCora Spanish"
ANCORA_SPA="orig/AnCora/spa"
ANCORA_SPA_CONLL=$CONLL_FORMATTED_DIR/"AnCora/spa/"
mkdir -p $ANCORA_SPA_CONLL
cp $ANCORA_SPA/*train* $ANCORA_SPA_CONLL/train.txt
cp $ANCORA_SPA/*dev* $ANCORA_SPA_CONLL/dev.txt
cp $ANCORA_SPA/*test* $ANCORA_SPA_CONLL/test.txt

echo "Copying AnCora Catalan"
ANCORA_CAT="orig/AnCora/cat"
ANCORA_CAT_CONLL=$CONLL_FORMATTED_DIR/"AnCora/cat/"
mkdir -p $ANCORA_CAT_CONLL
cp $ANCORA_CAT/*train* $ANCORA_CAT_CONLL/train.txt
cp $ANCORA_CAT/*dev* $ANCORA_CAT_CONLL/dev.txt
cp $ANCORA_CAT/*test* $ANCORA_CAT_CONLL/test.txt

echo "Copying Galician"
GALICIAN="orig/SLI_Galician_Corpora/glg/"
GALICIAN_CONLL=$CONLL_FORMATTED_DIR/"SLI_Galician_Corpora/glg"
mkdir -p $GALICIAN_CONLL
cp $GALICIAN/*train* $GALICIAN_CONLL/train.txt
cp $GALICIAN/*test* $GALICIAN_CONLL/test.txt

# BarNER -------------------------------------------------------------------------------------------
echo "Copying Bavarian"
BarNER="orig/BarNER/bar/"
BarNER_CONLL="$CONLL_FORMATTED_DIR/BarNER/bar"
mkdir -p $BarNER_CONLL
cp $BarNER/*train* $BarNER_CONLL/train.txt
cp $BarNER/*test* $BarNER_CONLL/test.txt
cp $BarNER/*dev* $BarNER_CONLL/dev.txt

# UNER -------------------------------------------------------------------------------
echo "Formatting UNER datasets"
ORIG="orig"

# Do for loop over each UNER dataset and use uner_to_conll.py script to convert
CHINESE_GSD="UNER_Chinese_GSD/cmn"
CHINESE_GSDSIMP="UNER_Chinese_GSDSIMP/cmn"
ENG_EWT="UNER_English_EWT/eng"
PORT_BOSQUE="UNER_Portuguese-Bosque/por"
SLOVAK_SNK="UNER_Slovak_SNK/slk"
SWEDISH_TALKBANKEN="UNER_Swedish_Talkbanken/swe"
NARABIZI="UNER_Maghrebi_Arabic_French-Arabizi/arq"

for DATASET_DIR in "$CHINESE_GSD" "$CHINESE_GSDSIMP" "$ENG_EWT" "$PORT_BOSQUE" "$SLOVAK_SNK" "$SWEDISH_TALKBANKEN" "$NARABIZI";
  do mkdir -p "$CONLL_FORMATTED_DIR/$DATASET_DIR";
  echo "Formatting $DATASET_DIR"
  for SPLIT in "train" "dev" "test";
  do python scripts/uner_to_conll.py "$ORIG/$DATASET_DIR/$SPLIT.iob2" "$CONLL_FORMATTED_DIR/$DATASET_DIR/$SPLIT.txt"
done
done

# WNUT17 -------------------------------------------------------------------------------------------
echo "Copying WNUT17"
WNUT_DIR="orig/WNUT17/eng"
WNUT_CONLL=$CONLL_FORMATTED_DIR/"WNUT17/eng"
mkdir -p $WNUT_CONLL
cp $WNUT_DIR/*train* $WNUT_CONLL/train.txt
cp $WNUT_DIR/*dev* $WNUT_CONLL/dev.txt
cp $WNUT_DIR/*test* $WNUT_CONLL/test.txt


# ArmanPersoNER -------------------------------------------------------------------------------------------
echo "Copying ArmanPersoNER fold 1"
ARMAN_PERSONER="orig/ArmanPersoNER/fas"
ARMAN_PERSONER_CONLL=$CONLL_FORMATTED_DIR/"ArmanPersoNER/fas"
mkdir -p $ARMAN_PERSONER_CONLL
# Original work does 3 fold cross validation, we choose fold 1 for canonical test split
cp $ARMAN_PERSONER/train_fold1.txt $ARMAN_PERSONER_CONLL/train.txt
cp $ARMAN_PERSONER/test_fold1.txt $ARMAN_PERSONER_CONLL/test.txt
