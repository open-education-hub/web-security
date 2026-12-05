#!/bin/bash
#
# Reference solution: the flag is in the certificate details.

set -euo pipefail

cert="${1:-$(dirname "$0")/../support/example.crt}"

openssl x509 -noout -text -in "$cert" | grep -o 'SSS{.*}'
