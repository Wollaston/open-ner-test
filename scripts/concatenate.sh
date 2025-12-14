#!/usr/bin/env bash

input_directory="$1"
output_directory="$2"
mkdir $output_directory
test_file="$output_directory/output_test.txt"
train_file="$output_directory/output_train.txt"
dev_file="$output_directory/output_dev.txt"

rm $test_file
rm $train_file
rm $dev_file

for file in "${input_directory}"/*test*; do
  cat "$file" >> "$test_file"
  echo ""  >> "$test_file"
done

for file in "${input_directory}"/*train*; do
  cat "$file" >> "$train_file"
  echo ""  >> "$train_file"
done

for file in "${input_directory}"/*dev*; do
  cat "$file" >> "$dev_file"
  echo ""  >> "$dev_file"
done

echo "Concatenation complete."
