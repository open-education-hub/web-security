IMAGE := securing-communication_inspect-me-der-sol

.PHONY: run build

# Find the flag in ../support/example.der.
run: build
	docker run --rm -v "$(CURDIR)/../support:/support:ro,z" $(IMAGE)

build:
	docker build -t $(IMAGE) .
