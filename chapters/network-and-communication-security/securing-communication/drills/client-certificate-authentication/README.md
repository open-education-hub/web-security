# Client Certificate Authentication

Connect via HTTPS to https://141.85.224.102:31443.
Use client certificate authentication to retrieve the flag.

See the `../../media/client-certificate-authentication/` folder for details.

## Structure

- `src/`: CA and scripts that generate the certificates and the archive handed to participants
- `deploy/`: `nginx` server that requires a client certificate signed by the challenge CA
- `sol/`: reference solution
- `support/`: generated archive handed to participants (`public.zip`, not committed)

Everything runs in containers, so only Docker is required.

## Generate

```console
make -C src
```

This builds the generator image and creates `support/public.zip`, the archive handed to participants.
It contains the CA certificate (`certs/ca.crt`), the CA key (`private/ca.key`) and the OpenSSL config file (`openssl.cnf`).
They need to create their client certificate and sign it with the same authority as that of the server.

The CA key is protected by a password, that they can obtain by inspecting the `../../media/client-certificate-authentication/` folder in the repository: `sss-web-ca`.

The CA itself is committed in `src/ca/`.
To create a new one, run `make -C src ca`, then commit it and hand participants the new `support/public.zip`.
The scripts are based on <https://jamielinux.com/docs/openssl-certificate-authority/create-the-root-pair.html>.

## Deploy

```console
make -C deploy
```

The server certificate is created while building the image and is signed by the CA in `src/ca/`.
It is valid for the names in `SERVER_NAMES` (`141.85.224.102`, `127.0.0.1`, `localhost` and `host.docker.internal` by default).
To deploy on another host, add its name or address:

```console
make -C deploy SERVER_NAMES="<host> 127.0.0.1 localhost"
```

`nginx` requires a client certificate signed by the challenge CA.
Any subject name is accepted, as long as the certificate is signed by the CA.
Without a valid client certificate, the server returns `403 Forbidden`.

## Solution

The solution runs in a container and only uses the files in `support/public.zip`.
It creates a client key and certificate request, signs the request with the CA (using `openssl ca` and the provided `openssl.cnf`), then connects to the server with the client certificate.

Against a local deployment:

```console
make -C sol local
```

For a deployment on another host or port, set `HOST` and `PORT`:

```console
make -C sol local HOST=<host> PORT=<port>
```

`HOST` must be one of the `SERVER_NAMES` the server certificate was created for.

Against the remote deployment:

```console
make -C sol remote
```

If they manage to successfully connect, they will be prompted the flag.
