IMAGE := securing-communication_the-chosen-one-gen

# Run the generator image with the challenge directory mounted, as the current
# user, so generated files are not owned by root.
DOCKER_RUN := docker run --rm --user "$(shell id -u):$(shell id -g)" \
	-v "$(CURDIR)/..:/challenge:z" -w /challenge/src $(IMAGE)

.PHONY: all generate build clean

all: generate

# Create ../support/certs.zip, the archive handed to participants.
generate: build
	$(DOCKER_RUN) ./generate_support_archive.sh
	$(MAKE) clean

build:
	docker build -t $(IMAGE) .

clean:
	rm -rf scripts/serial* scripts/index* scripts/certs scripts/newcerts scripts/private scripts/csr scripts/crl
