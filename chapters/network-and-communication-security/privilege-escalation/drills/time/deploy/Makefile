EXTERNAL_PORT := 2023
INTERNAL_PORT := 22
NAME := sss-web-privilege-escalation_time
FLAG := $(shell cat ../flag)

run: build
	docker run -d -it --hostname=time -p $(EXTERNAL_PORT):$(INTERNAL_PORT) --name $(NAME) $(NAME)

build:
	docker build --build-arg FLAG=$(FLAG) -f Dockerfile -t $(NAME) ..

stop:
	docker stop $(NAME)

clean: stop
	docker rm $(NAME)

.PHONY: build run stop clean
