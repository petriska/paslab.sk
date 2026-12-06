HUGO ?= hugo
BASEURL ?= https://paslab.sk/

.PHONY: build serve drafts check clean

build:
	$(HUGO) --minify --baseURL $(BASEURL)

serve:
	$(HUGO) server --bind 0.0.0.0 --port 1313 --baseURL http://localhost:1313/

drafts:
	$(HUGO) server -D --bind 0.0.0.0 --port 1313 --baseURL http://localhost:1313/

check: build
	python3 scripts/check_site.py public

clean:
	rm -rf public public-drafts resources .hugo_build.lock
