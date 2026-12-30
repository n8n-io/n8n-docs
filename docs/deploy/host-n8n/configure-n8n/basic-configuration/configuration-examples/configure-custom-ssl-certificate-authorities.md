---
title: Configure n8n to use your own certificate authority
description: >-
  Customize the n8n container to work with self signed certificates when
  connecting to services.
contentType: howto
nodeTitle: Configure custom SSL certificate authorities
originalFilePath: hosting/configuration/configuration-examples/custom-certificate-authority.md
originalUrl: >-
  https://docs.n8n.io/hosting/configuration/configuration-examples/custom-certificate-authority
url: >-
  https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/configuration-examples/configure-custom-ssl-certificate-authorities
layout:
  description:
    visible: false
---

# Configure n8n to use your own certificate authority or self-signed certificate <a href="#configure-n8n-to-use-your-own-certificate-authority-or-self-signed-certificate" id="configure-n8n-to-use-your-own-certificate-authority-or-self-signed-certificate"></a>

You can add your own certificate authority (CA) or self-signed certificate to n8n. This means you are able to trust a certain SSL certificate instead of trusting all invalid certificates, which is a potential security risk.

{% hint style="info" %}
**Feature availability**

You can use your own certificate authority or self-signed certificate starting from n8n 1.42.0.
{% endhint %}

To use this feature, place your certificates in a folder and mount the folder to `/opt/custom-certificates` in the container. The external path that you map to `/opt/custom-certificates` must be writable by the container.

{% hint style="info" %}
**Default entrypoint required**

n8n's default `docker-entrypoint.sh` script processes `/opt/custom-certificates` at startup. If you override the container entrypoint (for example, with `command` in a Kubernetes Pod spec or `--entrypoint` in Docker), `c_rehash` doesn't run and n8n doesn't load your custom certificates.
{% endhint %}

## Docker <a href="#docker" id="docker"></a>

The examples below assume you have a folder called `pki` that contains your certificates in either the directory you run the command from or next to your docker compose file.

### Docker CLI <a href="#docker-cli" id="docker-cli"></a>
When using the CLI you can use the `-v` flag from the command line:

```bash
docker run -it --rm \
 --name n8n \
 -p 5678:5678 \
 -v ./pki:/opt/custom-certificates \
 n8nio/n8n
```

### Docker Compose <a href="#docker-compose" id="docker-compose"></a>

```yaml
name: n8n
services:
    n8n:
        volumes:
            - ./pki:/opt/custom-certificates
        container_name: n8n
        ports:
            - 5678:5678
        image: n8nio/n8n
```

You should also give the right permissions to the imported certs. You can do this once the container is running (assuming n8n as the container name):

```bash
docker exec --user 0 n8n chown -R 1000:1000 /opt/custom-certificates
```

## Kubernetes

At startup, n8n runs `c_rehash` to create hash symlinks inside `/opt/custom-certificates`, so the directory must be writable by the `node` user (UID `1000`). Because Kubernetes `Secret` and `ConfigMap` volume mounts are read-only, mounting them directly at `/opt/custom-certificates` causes `c_rehash` to fail.

To work around this, use an `initContainer` to copy your certificates from a `ConfigMap` or `Secret` into a writable `emptyDir` volume mounted at `/opt/custom-certificates`:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: n8n
spec:
  template:
    spec:
      initContainers:
        - name: copy-custom-certs
          image: busybox:1.36
          command: ["sh", "-c", "cp /certs-ro/* /opt/custom-certificates/"]
          volumeMounts:
            - name: custom-certs-ro
              mountPath: /certs-ro
              readOnly: true
            - name: custom-certs-rw
              mountPath: /opt/custom-certificates
      containers:
        - name: n8n
          image: n8nio/n8n
          volumeMounts:
            - name: custom-certs-rw
              mountPath: /opt/custom-certificates
      volumes:
        - name: custom-certs-ro
          configMap:
            name: <your-certs-configmap>
        - name: custom-certs-rw
          emptyDir: {}
```

If you store your certificates on a writable `PersistentVolume` instead, set `securityContext.fsGroup: 1000` on the Pod so the `node` user can write to `/opt/custom-certificates`.

## Certificate requirements for Custom Trust Store <a href="#certificate-requirements-for-custom-trust-store" id="certificate-requirements-for-custom-trust-store"></a>

Supported certificate types:

- Root CA Certificates: these are certificates from Certificate Authorities that sign other certificates. Trust these to accept all certificates signed by that CA.
- Self-Signed Certificates: certificates that servers create and sign themselves. Trust these to accept connections to that specific server only.

You must use PEM format:

- Text-based format with BEGIN/END markers
- Supported file extensions: `.pem`, `.crt`, `.cer`
- Contains the public certificate (no private key needed)
- One certificate per file: `c_rehash` (`openssl rehash`) skips files containing multiple certificates. If your CA provides a certificate bundle or chain in a single file, split it into separate files with one certificate in each file.

For example:

```
-----BEGIN CERTIFICATE-----
MIIDXTCCAkWgAwIBAgIJAKoK/heBjcOuMA0GCSqGSIb3DQEBBQUAMEUxCzAJBgNV
[base64 encoded data]
-----END CERTIFICATE-----
```

The system doesn't accept:

- DER/binary format files
- PKCS#7 (.p7b) files
- PKCS#12 (.pfx, .p12) files
- Private key files
- Convert these formats to PEM before use.

## Related resources

* [Configuration examples](./)
