#!/bin/bash
# SPDX-License-Identifier: BSD-3-Clause
#
# Create the self-signed certificate handed to participants, DER-encoded.
# The flag is hidden in its Subject Alternative Name (SAN) extension.

set -euo pipefail

if test $# -ne 2; then
    echo "Usage: $0 <flag_file> <output_certificate>" 1>&2
    exit 1
fi

flag=$(cat "$1")
output="$2"

# The private key is not needed by participants.
key=$(mktemp)
trap 'rm -f "$key"' EXIT

openssl req -x509 -newkey rsa:4096 -sha256 -days 3650 -nodes \
  -keyout "$key" -outform der -out "$output" -extensions san -config \
  <(echo "[req]";
    echo distinguished_name=req;
    echo "[san]";
    echo "subjectAltName=DNS:example.com,DNS:$flag,IP:10.0.0.1"
    ) \
  -subj "/CN=example.com"

echo "Created $output"
