# Synthetic duplicate-header inventory

This Python module counts duplicate HTTP header names from synthetic, in-memory examples. It uses urllib3's header container and returns compact JSON with sorted lowercase names and occurrence counts.

It accepts a plain list of up to 20 two-item lists or tuples of ASCII strings. Header names are case-insensitive and limited to 'Accept' and 'X-Check'. Values are limited to 64 bytes. Both fields reject carriage returns and line feeds. Every rejected input returns the same error. Header values stay inside the call, and the module performs no file or network I/O.

## Run the example

Use Python 3.10 or later with urllib3 2.8.0. Install the hash-pinned wheel in an isolated environment.

~~~text
python -m pip --isolated install --index-url https://pypi.org/simple --no-deps --only-binary=:all: --require-hashes -r requirements.txt
~~~

~~~python
from header_inventory import inventory_json

inventory_json([("X-Check", "a"), ("x-check", "b"), ("Accept", "json")])
# '{"headers":[{"name":"accept","count":1},{"name":"x-check","count":2}]}'
~~~

## Attribution

An original Open Source Impact study in the [royharden portfolio](https://github.com/royharden). The study uses the [urllib3 2.8.0 release](https://pypi.org/project/urllib3/2.8.0/) and its [reference revision](https://github.com/urllib3/urllib3/commit/b1d30ab61fe0db8f11092805e8c5ac43e091064a). The upstream MIT notice covers the urllib3 dependency. [Third-party notices](THIRD_PARTY_NOTICES.txt)
