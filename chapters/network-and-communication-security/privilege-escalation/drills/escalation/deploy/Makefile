EXTERNAL_PORT := 5555
INTERNAL_PORT := 1234
NAME := sss-web-privilege-escalation_escalation
FLAG1 := $(shell cat ../flag1)
FLAG2 := $(shell cat ../flag2)
FLAG3 := $(shell cat ../flag3)
FLAG4 := $(shell cat ../flag4)

run: build
	docker run -d -it --platform=linux/amd64 --hostname=escalation -p $(EXTERNAL_PORT):$(INTERNAL_PORT) --name $(NAME) $(NAME)

build:
	docker build --platform linux/amd64 \
		--build-arg FLAG1=$(FLAG1) \
		--build-arg FLAG2=$(FLAG2) \
		--build-arg FLAG3=$(FLAG3) \
		--build-arg FLAG4=$(FLAG4) \
		-f Dockerfile -t $(NAME) ..

stop:
	docker stop $(NAME)

clean: stop
	docker rm $(NAME)

.PHONY: build run stop clean
