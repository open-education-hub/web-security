#!/bin/bash
# SPDX-License-Identifier: BSD-3-Clause
#
# Reference solution: ask for the smokey.burger.com virtual host by setting
# the Host header.

set -euo pipefail

PORT=3280

if [[ $# -eq 1 ]] && [[ $1 == "local" ]]; then
    url='http://127.0.0.1:'$PORT
elif [[ $# -eq 1 ]] && [[ $1 == "remote" ]]; then
    url='http://141.85.224.117:'$PORT
elif [[ $# -eq 2 ]]; then
    url='http://'$1':'$2
else
    echo "Usage:"
    echo "$0 {local,remote}"
    echo "or"
    echo "$0 <ip> <port>"
    exit 1
fi

curl -s -H "Host: smokey.burger.com" "$url" | grep -o 'SSS{.*}'
