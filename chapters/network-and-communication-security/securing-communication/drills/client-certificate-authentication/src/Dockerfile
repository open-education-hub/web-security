FROM debian:12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends openssl zip \
    && rm -rf /var/lib/apt/lists/*

COPY openssl.cnf /opt/client-cert/openssl.cnf
COPY scripts/ /opt/client-cert/scripts/
RUN chmod +x /opt/client-cert/scripts/*

ENV PATH="/opt/client-cert/scripts:${PATH}"

# The challenge directory is mounted here (see Makefile).
WORKDIR /challenge
