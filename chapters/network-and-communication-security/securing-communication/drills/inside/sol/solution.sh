#!/bin/bash
# SPDX-License-Identifier: BSD-3-Clause
#
# Reference solution: ask for the spqr.net certificate (SNI) and find the flag
# in its Subject Alternative Name.

set -euo pipefail

port=33443

if [[ $# -eq 1 ]] && [[ $1 == "local" ]]; then
    ip='127.0.0.1'
elif [[ $# -eq 1 ]] && [[ $1 == "remote" ]]; then
    ip='141.85.224.117'
elif [[ $# -eq 2 ]]; then
    ip=$1
    port=$2
else
    echo "Usage:"
    echo "$0 {local,remote}"
    echo "or"
    echo "$0 <ip> <port>"
    exit 1
fi

openssl s_client -connect "$ip:$port" -servername spqr.net -showcerts < /dev/null 2> /dev/null \
    | openssl x509 -text -noout | grep -o 'SSS{[^}]*}'
