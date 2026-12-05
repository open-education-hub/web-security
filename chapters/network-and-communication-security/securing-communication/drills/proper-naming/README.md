# Proper Naming

The server hosts a secret webpage under the domain `smokey.burger.com`, however, the domain does not resolve via public DNS.
The flag is in that `index.html` file.

We need to formulate a request that tricks Nginx into serving the `smokey.burger.com` virtual host.

Nginx relies strictly on the HTTP Host header (or SNI in TLS/HTTPS environments) to determine which server block handles the traffic.
If you browse directly to http://<host>:<port>, the Host header defaults to that address.
Since this doesn't match smokey.burger.com, Nginx falls back to its default configuration, hiding the flag.

Solution script in `./solution/solution.sh`.

Alternative:

We can modify the local hosts file (i.e., `/etc/hosts`) to resolve the domain to the server:
```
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

Against the remote deployment:

```console
make -C solution remote
```
