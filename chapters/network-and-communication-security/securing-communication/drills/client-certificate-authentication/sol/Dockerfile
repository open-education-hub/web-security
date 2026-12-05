FROM debian:12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl openssl unzip \
    && rm -rf /var/lib/apt/lists/*

COPY solution.sh /usr/local/bin/solution.sh
RUN chmod +x /usr/local/bin/solution.sh

# The participants' archive (public.zip) is mounted in /support (see Makefile).
ENV ARCHIVE=/support/public.zip

ENTRYPOINT ["/usr/local/bin/solution.sh"]
CMD ["remote"]
