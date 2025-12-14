OUTDIR="core_types"
INDIR="standardized"
TYPE_MAP="type_maps/core_types_map.json"

mkdir -p $OUTDIR
for dir in $INDIR/*;
do for lang in $dir/*;
do for file in $lang/*;

do CURRENT_DIR=$OUTDIR/$(basename $dir)/$(basename $lang)
  mkdir -p $CURRENT_DIR
  echo $file
  seqscore process $file $CURRENT_DIR/"$(basename $file).temp" --labels BIO --type-map $TYPE_MAP;
  seqscore process $CURRENT_DIR/"$(basename $file).temp" $CURRENT_DIR/"$(basename $file)" --labels BIO --keep-types PER,LOC,ORG;
  # SeqScore needs to do this in two steps, remove temp file
  rm $CURRENT_DIR/"$(basename $file).temp"
done; done; done
