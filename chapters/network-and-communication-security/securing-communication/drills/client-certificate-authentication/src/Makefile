IMAGE := securing-communication_client-certificate-authentication-gen

# Run the generator image with the challenge directory mounted, as the current
# user, so generated files are not owned by root.
DOCKER_RUN := docker run --rm --user "$(shell id -u):$(shell id -g)" \
	-v "$(CURDIR)/..:/challenge:z" -w /challenge $(IMAGE)

.PHONY: all build public ca clean

all: public

build:
	docker build -t $(IMAGE) .

# Create the archive handed to participants: ../support/public.zip
public: build
	$(DOCKER_RUN) create-public-archive src/ca support/public.zip

# Regenerate the CA in ca/ (overwrites the committed CA).
ca: build
	$(DOCKER_RUN) env FORCE=1 create-ca src/ca

clean:
	rm -f ../support/public.zip
	rm -rf ca/index.txt* ca/serial* ca/newcerts
