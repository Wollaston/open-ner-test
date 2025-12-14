set -euo pipefail

INPUT_DIR="conll-formatted"
OUTPUT_DIR="validated"

# AQMAR --------------------------------------------------------------------------------------------
echo "Validating and / or repairing AQMAR"
AQMAR_PATH="AQMAR/ara/"
AQMAR_CONLL="$INPUT_DIR/AQMAR/ara/"
AQMAR_VALID="$OUTPUT_DIR/$AQMAR_PATH"
mkdir -p $AQMAR_VALID

cp $AQMAR_CONLL/* $AQMAR_VALID/
./run_validation.sh $AQMAR_VALID

# CONLL02 ------------------------------------------------------------------------------------------
echo "Validating and / or repairing CoNLL02"
CONLL_SPA_PATH="CONLL02/spa/"
CONLL_NLD_PATH="CONLL02/nld/"
SPA_CONLL_FORMAT="$INPUT_DIR/$CONLL_SPA_PATH"
NLD_CONLL_FORMAT="$INPUT_DIR/$CONLL_NLD_PATH"
SPA_VALID="$OUTPUT_DIR/$CONLL_SPA_PATH"
NLD_VALID="$OUTPUT_DIR/$CONLL_NLD_PATH"
mkdir -p $SPA_VALID
mkdir -p $NLD_VALID

cp $NLD_CONLL_FORMAT/* $NLD_VALID/
for filename in $SPA_CONLL_FORMAT/*
  do seqscore repair -q $filename "$SPA_VALID/$(basename $filename)" --labels BIO --repair-method conlleval
done

# EverestNER ---------------------------------------------------------------------------------------

echo "Validating and / or repairing EverestNER"
EVEREST_PATH="EverestNER/nep/"

EVEREST_CONLL="$INPUT_DIR/$EVEREST_PATH"

EVEREST_VALID="$OUTPUT_DIR/$EVEREST_PATH"

mkdir -p $EVEREST_VALID

for filename in $EVEREST_CONLL/*
  do seqscore repair -q $filename "$EVEREST_VALID/$(basename $filename)" --labels BIO --repair-method conlleval
done


# KazNER -------------------------------------------------------------------------------------------

echo "Validating and / or repairing KazNERD"
LANG_PATH="KazNERD/kaz/"

CONLL_DIR="$INPUT_DIR/$LANG_PATH"

VALID_DIR="$OUTPUT_DIR/$LANG_PATH"

mkdir -p $VALID_DIR

for filename in $CONLL_DIR/*
  do seqscore repair -q $filename "$VALID_DIR/$(basename $filename)" --labels BIO --repair-method conlleval
done

# MahaNER ------------------------------------------------------------------------------------------

echo "Validating and / or repairing MahaNER"
LANG_PATH="L3Cube_MahaNER/mar/"

CONLL_DIR="$INPUT_DIR/$LANG_PATH"

VALID_DIR="$OUTPUT_DIR/$LANG_PATH"

mkdir -p $VALID_DIR

for filename in $CONLL_DIR/*
  do seqscore repair -q $filename "$VALID_DIR/$(basename $filename)" --labels BIO --repair-method conlleval
done

# WikiGold -----------------------------------------------------------------------------------------

echo "Validating and / or repairing WikiGoldSK"
LANG_PATH="WikiGoldSK/slk/"

CONLL_DIR="$INPUT_DIR/$LANG_PATH"

VALID_DIR="$OUTPUT_DIR/$LANG_PATH"

mkdir -p $VALID_DIR

for filename in $CONLL_DIR/*
  do seqscore repair -q $filename "$VALID_DIR/$(basename $filename)" --labels BIO --repair-method conlleval
done

# MasakhaNER 2.0 -----------------------------------------------------------------------------------
echo "Validating and / or repairing MasakhaNER 2.0"

for MASA_LANG in bam bbj ewe fon hau ibo kin lug luo mos nya pcm sna swa tsn twi wol xho yor zul;
  do
  LANG_PATH="MasakhaNER_2.0/$MASA_LANG/"

  CONLL_DIR="$INPUT_DIR/$LANG_PATH"

  VALID_DIR="$OUTPUT_DIR/$LANG_PATH"

  mkdir -p $VALID_DIR

  for filename in $CONLL_DIR/*
    do seqscore repair -q $filename "$VALID_DIR/$(basename $filename)" --labels BIO --repair-method conlleval
  done
done

# Bavarian -----------------------------------------------------------------------------------------
LANG_PATH="BarNER/bar/"
CONLL_DIR="$INPUT_DIR/$LANG_PATH"
VALID_DIR="$OUTPUT_DIR/$LANG_PATH"
mkdir -p $VALID_DIR
# It's already valid, but this removes comments.
# This matches the formatting of other datasets better.
for filename in $CONLL_DIR/*
  do seqscore repair -q $filename "$VALID_DIR/$(basename $filename)" --labels BIO --repair-method conlleval --parse-comment-lines
done

# Copy over rest of datasets -----------------------------------------------------------------------

for LANG_PATH in "DaNE/dan/" "EIEC/eus/" "GermEval/deu" "HiNER/hin" "hr500k/hrv/" "Japanese_GSD/jap" "KIND/ita" \
"MasakhaNER/amh" "MasakhaNER/hau" "MasakhaNER/ibo" "MasakhaNER/kin" "MasakhaNER/lug" \
"MasakhaNER/luo" "MasakhaNER/pcm" "MasakhaNER/swa" "MasakhaNER/wol" "MasakhaNER/yor" \
"NorNE/nno" "NorNE/nob" "RONEC/ron" "ssj500k/slv" "ThaiNNER/tha" "TurkuNLP/fin" "Tweebank/eng" \
"elNER/ell" "NEMO_SPMRL/heb" "NEMO_UD/heb" "AnCora/spa" "AnCora/cat" "SLI_Galician_Corpora/glg" \
"UNER_Chinese_GSD/cmn" "UNER_Chinese_GSDSIMP/cmn" "UNER_English_EWT/eng" \
"UNER_Portuguese-Bosque/por" "UNER_Slovak_SNK/slk" "UNER_Swedish_Talkbanken/swe" "UNER_Maghrebi_Arabic_French-Arabizi/arq" \
"WNUT17/eng" "ArmanPersoNER/fas";
do
  echo "Copying over $LANG_PATH"
  CONLL_DIR="$INPUT_DIR/$LANG_PATH"
  VALID_DIR="$OUTPUT_DIR/$LANG_PATH"
  mkdir -p $VALID_DIR
  cp $CONLL_DIR/* $VALID_DIR/
done

# Rename hrv
echo "Fixing up filenames for hr500k"
mv "$OUTPUT_DIR/hr500k/hrv/hr500k-train.txt" "$OUTPUT_DIR/hr500k/hrv/train.txt"
mv "$OUTPUT_DIR/hr500k/hrv/hr500k-test.txt" "$OUTPUT_DIR/hr500k/hrv/test.txt"
mv "$OUTPUT_DIR/hr500k/hrv/hr500k-dev.txt" "$OUTPUT_DIR/hr500k/hrv/dev.txt"
