#!/bin/bash
# SPDX-License-Identifier: BSD-3-Clause
#
# Create the self-signed certificates of the two virtual hosts in <out_dir>:
#   pax.imperia.org.{crt,key} - default certificate, lists spqr.net as SAN
#   spqr.net.{crt,key}        - holds the flag in its SAN
#
# Used when building the deploy image (see ../deploy/Dockerfile).

set -euo pipefail

if test $# -ne 2; then
    echo "Usage: $0 <flag> <out_dir>" 1>&2
    exit 1
fi

flag="$1"
out_dir="$2"

mkdir -p "$out_dir"
cd "$out_dir"

openssl req -x509 -newkey rsa:4096 -sha256 -days 3650 -nodes \
  -keyout pax.imperia.org.key -out pax.imperia.org.crt -extensions san -config \
  <(echo "[req]";
    echo distinguished_name=req;
    echo "[san]";
    echo subjectAltName=DNS:pax.imperia.org,DNS:spqr.net,IP:10.0.0.1
    ) \
  -subj "/CN=pax.imperia.org"

openssl req -x509 -newkey rsa:4096 -sha256 -days 3650 -nodes \
  -keyout spqr.net.key -out spqr.net.crt -extensions san -config \
  <(echo "[req]";
    echo distinguished_name=req;
    echo "[san]";
    echo "subjectAltName=DNS:spqr.net,DNS:$flag,IP:10.0.0.1"
    ) \
  -subj "/CN=spqr.net"
