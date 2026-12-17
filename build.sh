#!/bin/bash
set -eu
mkdir -p cache/f out/days out/cards
export OPENBLAS_NUM_THREADS=1 LP_NUM_THREADS=3
python3 src/data.py
python3 src/score.py
python3 src/render.py
python3 src/printshop.py
bash src/export.sh
python3 src/book.py
