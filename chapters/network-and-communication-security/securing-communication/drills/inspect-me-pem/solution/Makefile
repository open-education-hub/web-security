IMAGE := securing-communication_inspect-me-pem-sol

.PHONY: run build

# Find the flag in ../support/example.crt.
run: build
	docker run --rm -v "$(CURDIR)/../support:/support:ro,z" $(IMAGE)

build:
	docker build -t $(IMAGE) .
