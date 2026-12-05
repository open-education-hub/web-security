FROM debian:12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends openssl \
    && rm -rf /var/lib/apt/lists/*

COPY generate_self_signed_cert.sh /usr/local/bin/generate_self_signed_cert.sh
RUN chmod +x /usr/local/bin/generate_self_signed_cert.sh

# The challenge directory is mounted here (see Makefile).
WORKDIR /challenge
