# The Chosen One

This challenge generates an archive comprising 100 certificates.
Each contains a possible flag.
The archive also provides two CAs: one of the CAs was used to sign the certificate containing the right flag, while the other one was used to sign the other certificates.
Using `openssl verify`, you need to find the only certificate that is correctly verified by one of the CAs.

## Structure

- `src/`: scripts that generate the archive handed to participants
- `support/`: generated archive handed to participants (`certs.zip`, not committed)
- `solution/`: reference solution

Everything runs in containers, so only Docker is required.

## Generate

```console
make -C src
```

This creates `support/certs.zip`.
The certificate with the real flag (from `flag`) gets a random number from 1 to 100 and is signed by `ca_two`; the other 99 hold fake flags and are signed by `ca_one`.

## Solution

```console
make -C solution
```

The solution generates `support/certs.zip` first, if it is missing.
