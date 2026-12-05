IMAGE := securing-communication_inspect-me-der-gen

# Run the generator image with the challenge directory mounted, as the current
# user, so generated files are not owned by root.
DOCKER_RUN := docker run --rm --user "$(shell id -u):$(shell id -g)" \
	-v "$(CURDIR)/..:/challenge:z" -w /challenge $(IMAGE)

.PHONY: all build

# Create ../support/example.der, the certificate handed to participants.
all: build
	$(DOCKER_RUN) generate_self_signed_cert.sh flag support/example.der

build:
	docker build -t $(IMAGE) .
