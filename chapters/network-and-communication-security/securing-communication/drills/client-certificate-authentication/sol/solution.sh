#!/bin/bash
# SPDX-License-Identifier: BSD-3-Clause
#
# Reference solution for "Client Certificate Authentication".
#
# Meant to run inside the solver container (see Makefile), with the archive
# handed to participants (public.zip) available at $ARCHIVE.
# Steps:
#   1. Unpack the CA certificate, the encrypted CA key and openssl.cnf.
#   2. Create a client key and a certificate signing request (CSR).
#   3. Sign the CSR with the CA (its password is a hint in the
#      ../../media/client-certificate-authentication/ folder).
#   4. Connect to the server with the client certificate and get the flag.

set -euo pipefail

port=31443
archive="${ARCHIVE:-/support/public.zip}"
ca_pass=sss-web-ca

if [[ $# -eq 1 ]] && [[ $1 == "local" ]]; then
    host='127.0.0.1'
elif [[ $# -eq 1 ]] && [[ $1 == "remote" ]]; then
    host='141.85.224.102'
elif [[ $# -eq 2 ]]; then
    host=$1
    port=$2
else
    echo "Usage:"
    echo "$0 {local,remote}"
    echo "or"
    echo "$0 <host> <port>"
    exit 1
fi

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cd "$work"

# 1. Unpack the files given to participants.
unzip -q "$archive"

# 2. Create the client key and the CSR. The CA policy (`policy_strict` in
# openssl.cnf) requires the country, state and organization to match the CA.
openssl genrsa -out client.key 2048 2> /dev/null
openssl req -config openssl.cnf -key client.key -new -sha256 \
    -subj "/C=RO/ST=Bucharest/O=University POLITEHNICA of Bucharest/CN=sss-player" \
    -out client.csr

# 3. Sign the CSR with the CA. `openssl ca` needs its database files.
mkdir -p newcerts
touch index.txt
openssl rand -hex 16 > serial
openssl ca -config openssl.cnf -batch -passin pass:"$ca_pass" \
    -days 30 -notext -md sha256 -in client.csr -out client.crt 2> /dev/null
openssl verify -CAfile certs/ca.crt client.crt

# 4. Connect without and with the client certificate.
url="https://$host:$port/"
status=$(curl -s -o /dev/null -w '%{http_code}' --cacert certs/ca.crt "$url" || true)
echo "Without client certificate: HTTP $status"

curl -sS --cacert certs/ca.crt --cert client.crt --key client.key "$url" \
    | grep -o 'SSS{[^}]*}'
