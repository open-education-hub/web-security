#!/bin/bash
#
# Reference solution: the flag is in the certificate details.

set -euo pipefail

cert="${1:-$(dirname "$0")/../support/example.der}"

openssl x509 -noout -text -inform der -in "$cert" | grep -o 'SSS{.*}'
