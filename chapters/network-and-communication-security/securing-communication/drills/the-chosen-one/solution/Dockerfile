FROM debian:12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends openssl unzip \
    && rm -rf /var/lib/apt/lists/*

COPY solution.sh /usr/local/bin/solution.sh
RUN chmod +x /usr/local/bin/solution.sh

# The archive handed to participants is mounted in /support (see Makefile).
ENTRYPOINT ["/usr/local/bin/solution.sh"]
CMD ["/support/certs.zip"]
