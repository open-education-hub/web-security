# Proper Naming

The server hosts a secret web page under the domain `smokey.burger.com`, however, the domain does not resolve via public DNS.
The flag is in that `index.html` file.

We need to formulate a request that tricks `nginx` into serving the `smokey.burger.com` virtual host.

`nginx` relies strictly on the HTTP Host header (or the `SNI` extension in TLS/HTTPS environments) to determine which server block handles the traffic.
If you browse directly to `http://<host>:<port>`, the Host header defaults to that address.
Since this doesn't match `smokey.burger.com`, `nginx` falls back to its default configuration.
This hides the flag.

Solution script in `./solution/solution.sh`.

Alternative:

We can modify the local hosts file (i.e., `/etc/hosts`) to resolve the domain to the server:

```text
<IP>    smokey.burger.com
```

## Deploy

```console
make -C deploy
```

The challenge runs on port 3280.
The flag is taken from `flag` when building the image.

## Solution

The solution runs in a container.

Against a local deployment:

```console
make -C solution local
```

For a deployment on another host or port, set `HOST` and `PORT`:

```console
make -C solution local HOST=<host> PORT=<port>
```

Against the remote deployment:

```console
make -C solution remote
```
