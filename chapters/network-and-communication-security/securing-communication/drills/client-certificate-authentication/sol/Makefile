IMAGE := securing-communication_client-certificate-authentication-sol
SUPPORT := $(CURDIR)/../support

# Where the local deployment listens (see ../deploy/Makefile).
HOST ?= 127.0.0.1
PORT ?= 31443

# Host networking lets the solver reach a challenge deployed on this machine.
DOCKER_RUN := docker run --rm --network host -v "$(SUPPORT):/support:ro,z" $(IMAGE)

.PHONY: local remote build support

# Solve the challenge deployed locally (make -C ../deploy).
local: build support
	$(DOCKER_RUN) $(HOST) $(PORT)

# Solve the challenge deployed remotely.
remote: build support
	$(DOCKER_RUN) remote

build:
	docker build -t $(IMAGE) .

# Create ../support/public.zip, the archive handed to participants.
support:
	$(MAKE) -C ../src public
