#!/bin/bash

STANDARDIZED="standardized/"
CORE="core_types/"

# Check if the number of arguments ($#) is equal to 0 (-eq 0)
if [ "$#" -eq 0 ]; then
  >&2 echo "Error: No arguments provided. Usage: $0 <version-tag> e.g. v1.0.0"
  exit 1
fi

echo "Generating files for GitHub Release"

echo "Checking for existing archives..."

if [ -f "standardized.zip" ]; then
  rm "standardized.zip"
  echo "Removed standardized.zip"
fi

if [ -f "standardized.tar.gz" ]; then
  rm "standardized.tar.gz"
  echo "Removed standardized.tar.gz"
fi

if [ -f "core_types.zip" ]; then
  rm "core_types.zip"
  echo "Removed core_types.zip"
fi

if [ -f "core_types.tar.gz" ]; then
  rm "core_types.tar.gz"
  echo "Removed core_types.tar.gz"
fi

if [[ -e "$STANDARDIZED" ]]; then
  echo "Generating archives 'standardized.zip' and 'standardized.tar.gz'..."
  zip -rq standardized.zip $STANDARDIZED
  tar czf standardized.tar.gz $STANDARDIZED
  echo "Generated archives 'standardized.zip' and 'standardized.tar.gz'"
else
  echo "$STANDARDIZED does not exist."
  exit 1
fi

if [[ -e "$CORE" ]]; then
  echo "Generating archives 'core_types.zip' and 'core_types.tar.gz'..."
  zip -rq core_types.zip $CORE
  tar czf core_types.tar.gz $CORE
  echo "Generated archives 'core_types.zip' and 'core_types.tar.gz'"
else
  echo "$CORE does not exist."
  exit 1
fi

gh release create $1 \
  standardized.zip standardized.tar.gz \
  core_types.zip core_types.tar.gz \
  --title "Release $1" --notes "Release $1 of OpenNER"
