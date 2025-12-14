set -euo pipefail
./conll_format.sh
./run_repairs.sh
./run_standardization.sh
./run_core_types.sh
