IMAGE := securing-communication_proper-naming-sol

# Where the local deployment listens (see ../deploy/Makefile).
HOST ?= 127.0.0.1
PORT ?= 3280

# Host networking lets the solver reach a challenge deployed on this machine.
DOCKER_RUN := docker run --rm --network host $(IMAGE)

.PHONY: local remote build

# Solve the challenge deployed locally (make -C ../deploy).
local: build
	$(DOCKER_RUN) $(HOST) $(PORT)

# Solve the challenge deployed remotely.
remote: build
	$(DOCKER_RUN) remote

build:
	docker build -t $(IMAGE) .
