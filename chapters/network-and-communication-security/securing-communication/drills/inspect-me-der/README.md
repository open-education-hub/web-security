# Inspect Me `DER`

The flag is hiding in the certificate details.
We just have to inspect it with `openssl x509`.
The catch is that the certificate is encoded in the `DER` format, so we have to pass the `-inform der` options to `openssl`.

## Structure

- `src/`: script that generates the certificate handed to participants
- `support/`: the certificate handed to participants (`example.der`)
- `solution/`: reference solution

Everything runs in containers, so only Docker is required.

## Generate

```console
make -C src
```

This creates `support/example.der`, with the flag from `flag` in its Subject Alternative Name.

## Solution

```console
make -C solution
```
