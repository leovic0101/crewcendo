#!/bin/bash
# Local offline Spec Kit JSON adapter. No branch interpolation or eval.
set -eu
cd "$(dirname "$0")/../../.."
exec python3 -I -B walk/prerequisites.py "$@"
