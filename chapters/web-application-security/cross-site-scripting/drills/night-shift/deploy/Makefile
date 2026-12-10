# SPDX-License-Identifier: BSD-3-Clause
NAME := cross-site-scripting_night-shift
EXTERNAL_PORT := 30028
INTERNAL_PORT := 8080
FLAG := $(shell cat ../flag)

.PHONY: build run stop clean

build:
	docker build -f Dockerfile --build-arg FLAG="$(FLAG)" -t $(NAME) ..

run: build
	docker run -d --rm --name $(NAME) -p $(EXTERNAL_PORT):$(INTERNAL_PORT) $(NAME)

stop:
	-docker stop $(NAME)

clean: stop
	-docker rmi $(NAME)
