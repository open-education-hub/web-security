#!/bin/bash
# SPDX-License-Identifier: BSD-3-Clause
#
# Create ../support/certs.zip, the archive handed to participants: two CAs and
# 100 certificates. 99 certificates hold fake flags and are signed by ca_one;
# the one holding the real flag (from ../flag) is signed by ca_two.

set -euo pipefail

cd "$(dirname "$0")/scripts"

mkdir -p ../../support
rm -f ../../support/certs.zip

./create_ca.sh ca_one
./create_ca.sh ca_two

good_flag=$(cat ../../flag)
good_flag_id=$((RANDOM % 100 + 1))

for i in $(seq 1 100); do
    if test "$good_flag_id" -ne "$i"; then
        current_fake_flag='SSS{'$(sed -n "${i}p" ./fake_flags.txt)'}'
        echo "$current_fake_flag"
        ./create_cert.sh ca_one "$i" "$current_fake_flag"
    fi
done
./create_cert.sh ca_two "$good_flag_id" "$good_flag"

zip ../../support/certs.zip certs/*.crt
