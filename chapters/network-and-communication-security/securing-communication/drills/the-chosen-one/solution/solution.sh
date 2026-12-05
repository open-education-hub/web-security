#!/bin/bash
# SPDX-License-Identifier: BSD-3-Clause
#
# Reference solution: find the only certificate signed by ca_two; its common
# name is the flag.

set -euo pipefail

archive="$(realpath "${1:-$(dirname "$0")/../support/certs.zip}")"

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cd "$work"

unzip -q "$archive"

for i in $(seq 1 100); do
    if openssl verify -CAfile ./certs/ca_two.crt ./certs/"$i".crt > /dev/null 2>&1; then
        openssl x509 -noout -subject -in ./certs/"$i".crt | grep -o 'SSS{.*}'
    fi
done
