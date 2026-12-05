FROM debian:12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends openssl zip \
    && rm -rf /var/lib/apt/lists/*

# The challenge directory is mounted here (see Makefile).
WORKDIR /challenge/src
