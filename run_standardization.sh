set -euo pipefail

VALID_DIR="validated/"
UNIFIED_DIR="standardized/"
TYPE_MAP="type_maps/standardized_type_map.json"

# Thai -----------------------------------------------------------
THAI_DIR="ThaiNNER/tha/"
THAI_VALID="$VALID_DIR/$THAI_DIR"
THAI_UNIFIED="$UNIFIED_DIR/$THAI_DIR"
mkdir -p $THAI_UNIFIED
python scripts/thai_type_collapsing.py "$THAI_VALID/train.txt" "$THAI_VALID/train.collapsed.txt"
python scripts/thai_type_collapsing.py "$THAI_VALID/test.txt" "$THAI_VALID/test.collapsed.txt"

seqscore process \
"$THAI_VALID/train.collapsed.txt" \
"$THAI_UNIFIED/train.txt" \
--type-map $TYPE_MAP \
--labels BIO

seqscore process \
"$THAI_VALID/test.collapsed.txt" \
"$THAI_UNIFIED/test.txt" \
--type-map $TYPE_MAP \
--labels BIO

# Others --------------------------------------------------------

for DATASET_PATH in $VALID_DIR/*;
 do DATASET_DIR=$(basename $DATASET_PATH)
   for LANG_PATH in "$VALID_DIR/$DATASET_DIR"/*;
    do LANG=$(basename $LANG_PATH)
    echo "$VALID_DIR/$DATASET_DIR/$LANG";
    ls "$VALID_DIR/$DATASET_DIR/$LANG";
    #  Skip Thai so don't overwrite
    if [ $DATASET_DIR == "ThaiNNER" ]
    then
	    echo "Thai processed already"
    else
      for FILEPATH in $VALID_DIR/$DATASET_DIR/$LANG/*;

      do
        FILENAME=$(basename $FILEPATH)
        # Skip the KIND io encoded files from last stage
        if [[ $FILENAME != *.io.txt ]]
        then
        mkdir -p "$UNIFIED_DIR/$DATASET_DIR/$LANG/"
        seqscore process \
        "$VALID_DIR/$DATASET_DIR/$LANG/$FILENAME" \
        "$UNIFIED_DIR/$DATASET_DIR/$LANG/$FILENAME" \
        --type-map $TYPE_MAP \
        --labels BIO
        fi
done
    fi

    done;
  done;

