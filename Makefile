.PHONY: build run

IMAGE_NAME = virtual-column

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run --rm -v $(CURDIR):/app $(IMAGE_NAME) pytest