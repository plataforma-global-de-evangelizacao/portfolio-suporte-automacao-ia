#!/bin/sh
# Apenas encaminha os argumentos à CLI Python. Não exige privilégios.
set -eu
base=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
exec python3 "$base/diagnostico.py" "$@"
