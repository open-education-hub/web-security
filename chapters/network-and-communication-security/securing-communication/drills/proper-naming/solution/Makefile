IMAGE := securing-communication_proper-naming-sol

# Host networking lets the solver reach a challenge deployed on this machine.
DOCKER_RUN := docker run --rm --network host $(IMAGE)

.PHONY: local remote build

# Solve the challenge deployed locally (make -C ../deploy).
local: build
	$(DOCKER_RUN) local

# Solve the challenge deployed remotely.
remote: build
	$(DOCKER_RUN) remote

build:
	docker build -t $(IMAGE) .
