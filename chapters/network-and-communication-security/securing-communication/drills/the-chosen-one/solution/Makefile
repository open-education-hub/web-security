IMAGE := securing-communication_the-chosen-one-sol
SUPPORT := $(CURDIR)/../support

.PHONY: run build support

# Find the flag in ../support/certs.zip.
run: build support
	docker run --rm -v "$(SUPPORT):/support:ro,z" $(IMAGE)

build:
	docker build -t $(IMAGE) .

# Create ../support/certs.zip if it is missing (it is not committed).
support:
	test -f $(SUPPORT)/certs.zip || $(MAKE) -C ../src
