# Build from the challenge directory: docker build -f deploy/Dockerfile .

# Stage 1: write the flag into the secret page.
FROM debian:12-slim AS builder

ARG FLAG
COPY deploy/smokey.burger.com/html/index.html /tmp/index.html
RUN test -n "$FLAG" \
    && mkdir /out \
    && sed "s/__FLAG__/${FLAG}/g" /tmp/index.html > /out/index.html

# Stage 2: nginx with a default site and the smokey.burger.com virtual host.
FROM debian:12

RUN apt-get update \
    && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*

COPY deploy/smokey.burger.com.conf /etc/nginx/sites-available/smokey.burger.com.conf
RUN ln -sfn /etc/nginx/sites-available/smokey.burger.com.conf /etc/nginx/sites-enabled/

# Served by the default site, for any other host name.
COPY deploy/index.html /var/www/html/index.html

COPY --from=builder /out/index.html /var/www/smokey.burger.com/html/index.html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
