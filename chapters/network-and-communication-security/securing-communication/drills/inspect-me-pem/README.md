# Inspect Me `PEM`

The flag is hiding in the certificate details.
We just have to inspect it with `openssl x509`.

## Structure

- `src/`: script that generates the certificate handed to participants
- `support/`: the certificate handed to participants (`example.crt`)
- `solution/`: reference solution

Everything runs in containers, so only Docker is required.

## Generate

```console
make -C src
```

This creates `support/example.crt`, with the flag from `flag` in its Subject Alternative Name.

## Solution

```console
make -C solution
```
