# Build from the challenge directory: docker build -f deploy/Dockerfile .

# Stage 1: create the server certificate (signed by the challenge CA) and the
# page holding the flag.
FROM debian:12-slim AS builder

RUN apt-get update \
    && apt-get install -y --no-install-recommends openssl \
    && rm -rf /var/lib/apt/lists/*

COPY src/openssl.cnf /opt/client-cert/openssl.cnf
COPY src/scripts/ /opt/client-cert/scripts/
COPY src/ca/certs/ca.crt /ca/certs/ca.crt
COPY src/ca/private/ca.key /ca/private/ca.key

# Names the server certificate is valid for; the first one is the CN.
ARG SERVER_NAMES="141.85.224.102 127.0.0.1 localhost host.docker.internal"
RUN mkdir /out \
    && set -- $SERVER_NAMES \
    && bash /opt/client-cert/scripts/create-cert /ca "$@" \
    && cp /ca/certs/"$1".crt /out/server.crt \
    && cp /ca/private/"$1".key /out/server.key

ARG FLAG
COPY deploy/index.html /tmp/index.html
RUN test -n "$FLAG" \
    && sed "s/__FLAG__/${FLAG}/g" /tmp/index.html > /out/index.html

# Stage 2: nginx requiring a client certificate signed by the challenge CA.
FROM debian:12

RUN apt-get update \
    && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*

COPY deploy/nginx.conf /etc/nginx/sites-available/default
COPY --from=builder /out/server.crt /etc/ssl/certs/server.crt
COPY --from=builder /out/server.key /etc/ssl/private/server.key
COPY --from=builder /ca/certs/ca.crt /etc/nginx/client_certs/ca.crt
COPY --from=builder /out/index.html /var/www/html/index.html

EXPOSE 80 443

CMD ["nginx", "-g", "daemon off;"]
