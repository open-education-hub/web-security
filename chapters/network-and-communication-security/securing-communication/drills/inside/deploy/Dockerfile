# Build from the challenge directory: docker build -f deploy/Dockerfile .

# Stage 1: create the certificates of the two virtual hosts; the flag goes in
# the spqr.net certificate.
FROM debian:12-slim AS builder

RUN apt-get update \
    && apt-get install -y --no-install-recommends openssl \
    && rm -rf /var/lib/apt/lists/*

ARG FLAG
COPY src/generate_self_signed_certs.sh /usr/local/bin/generate_self_signed_certs.sh
RUN test -n "$FLAG" \
    && bash /usr/local/bin/generate_self_signed_certs.sh "$FLAG" /out

# Stage 2: nginx serving pax.imperia.org (default) and spqr.net.
FROM debian:12

RUN apt-get update \
    && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /out/spqr.net.crt /out/pax.imperia.org.crt /etc/ssl/certs/
COPY --from=builder /out/spqr.net.key /out/pax.imperia.org.key /etc/ssl/private/

COPY deploy/spqr.net.conf /etc/nginx/sites-available/spqr.net.conf
COPY deploy/pax.imperia.org.conf /etc/nginx/sites-available/pax.imperia.org.conf

RUN rm /etc/nginx/sites-enabled/default \
    && ln -sfn /etc/nginx/sites-available/spqr.net.conf /etc/nginx/sites-enabled/ \
    && ln -sfn /etc/nginx/sites-available/pax.imperia.org.conf /etc/nginx/sites-enabled/

COPY deploy/spqr.net/html/index.html /var/www/spqr.net/html/index.html
COPY deploy/pax.imperia.org/html/index.html /var/www/pax.imperia.org/html/index.html

EXPOSE 80 443

CMD ["nginx", "-g", "daemon off;"]
