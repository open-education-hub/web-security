#!/bin/bash
# SPDX-License-Identifier: BSD-3-Clause
#
# Create a CA: private/<ca_name>.key (password sss-web-<ca_name>) and
# certs/<ca_name>.crt.

set -euo pipefail

if test $# -ne 1; then
    echo "Usage: $0 <ca_name>" 1>&2
    exit 1
fi

ca_name="$1"

mkdir -p certs crl csr newcerts private

touch index.txt
echo 1000 > serial

# Create root key.
openssl genrsa -aes256 -out private/"$ca_name".key -passout pass:sss-web-"$ca_name" 4096

# Create root certificate.
openssl req -config openssl.cnf -key private/"$ca_name".key -passin pass:sss-web-"$ca_name" -subj "/C=RO/ST=Bucharest/L=Bucharest/O=University POLITEHNICA of Bucharest/OU=Computer Science and Engineering Department/CN=ca.security.cs.pub.ro" -new -x509 -days 7300 -sha256 -extensions v3_ca -out certs/"$ca_name".crt
