Based on [this guide](https://jamielinux.com/docs/openssl-certificate-authority/create-the-root-pair.html).

You can create a CA with a custom name using the script:

`./create_ca.sh myca`

You can then create a certificate signed by the CA and inject the flag as the common name (`CN`):

`./create_cert.sh myca mycert "SSS{flag}"`

`create_cert.sh` uses the `openssl_myca.cnf` configuration file, so `myca` must be `ca_one` or `ca_two`.
