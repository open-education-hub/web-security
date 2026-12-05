EXTERNAL_HTTP_PORT := 3180
EXTERNAL_HTTPS_PORT := 31443
NAME := securing-communication_client-certificate-authentication
FLAG := $(shell cat ../flag)

# Names the server certificate is valid for; the first one is the CN.
SERVER_NAMES ?= 141.85.224.102 127.0.0.1 localhost host.docker.internal

run: build
	docker run -d -p $(EXTERNAL_HTTP_PORT):80 -p $(EXTERNAL_HTTPS_PORT):443 --name $(NAME) -t $(NAME)

build:
	docker build --build-arg FLAG="$(FLAG)" --build-arg SERVER_NAMES="$(SERVER_NAMES)" -t $(NAME) -f Dockerfile ..

stop:
	docker stop $(NAME)

clean: stop
	docker rm $(NAME)
	docker image rm $(NAME):latest

.PHONY: run build stop clean
