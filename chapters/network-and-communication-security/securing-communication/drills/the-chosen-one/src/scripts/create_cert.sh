#!/bin/bash
# SPDX-License-Identifier: BSD-3-Clause
#
# Create certs/<cert_name>.crt, signed by the <ca_name> CA, with <flag> as the
# common name.

set -euo pipefail

if test $# -ne 3; then
    echo "Usage: $0 <ca_name> <cert_name> <flag>" 1>&2
    exit 1
fi

ca_name="$1"
cert_name="$2"
flag="$3"

rm -f index.txt*
touch index.txt
touch index.txt.attr

# Create key.
openssl genrsa -out private/"$cert_name".key 2048

# Create certificate request.
subj="/C=RO/ST=Bucharest/L=Bucharest/O=University POLITEHNICA of Bucharest"
subj="$subj/OU=Computer Science and Engineering Department/CN=$flag"
openssl req -config openssl_"$ca_name".cnf -key private/"$cert_name".key -subj "$subj" \
    -new -sha256 -out csr/"$cert_name".csr

# Create certificate (with CA).
openssl ca -config openssl_"$ca_name".cnf -batch -passin pass:sss-web-"$ca_name" \
    -days 3750 -notext -md sha256 -in csr/"$cert_name".csr -out certs/"$cert_name".crt

# Verify certificate.
openssl verify -CAfile certs/"$ca_name".crt certs/"$cert_name".crt
