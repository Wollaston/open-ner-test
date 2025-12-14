#!/usr/bin/env bash
search_dir=$1
for subdir in $search_dir/*;
do echo $subdir;
  find "$subdir" -type f -exec seqscore validate --labels BIO --parse-comment-lines {} \;
done
