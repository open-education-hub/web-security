EXTERNAL_HTTP_PORT := 3380
EXTERNAL_HTTPS_PORT := 33443
NAME := securing-communication_inside
FLAG := $(shell cat ../flag)

run: build
	docker run -d -p $(EXTERNAL_HTTP_PORT):80 -p $(EXTERNAL_HTTPS_PORT):443 --name $(NAME) -t $(NAME)

build:
	docker build --build-arg FLAG="$(FLAG)" -t $(NAME) -f Dockerfile ..

stop:
	docker stop $(NAME)

clean: stop
	docker rm $(NAME)
	docker image rm $(NAME):latest

.PHONY: run build stop clean
