---
description: Install self-hosted n8n on Red Hat OpenShift with the official n8n Helm chart, under the default restricted-v2 security context constraint.
layout:
  description:
    visible: false
---

# Install on OpenShift

The official n8n Helm chart installs self-hosted n8n on Red Hat OpenShift under the default `restricted-v2` security context constraint (SCC), with no SCC grants and no cluster admin rights.

This page builds on [Install with Helm](../install-with-helm.md). It covers the settings that OpenShift needs, and links to that guide for everything that works the same way on any Kubernetes cluster.

n8n tested the OpenShift settings on this page in queue mode on Red Hat OpenShift Service on AWS (ROSA) with hosted control planes, on OpenShift 4.22 and 5.0. n8n expects the same values to work on other OpenShift clusters, such as Azure Red Hat OpenShift or a self-managed cluster, but hasn't tested them there.

This page needs chart 2.1.0 or later, which installs n8n 3.x. On chart 1.x, OpenShift also needs a writable home directory on every pod, and chart 1.22.1 or later if you turn on the chart's network policy. n8n recommends that you upgrade to chart 2.x instead. See [Upgrade to Helm chart 2.0](upgrade-to-helm-chart-20.md).

The commands in this guide use the project `n8n` and the release name `n8n`. If you choose other names, replace them in each command.

## Prerequisites for OpenShift

* An OpenShift cluster that you can log in to with `oc`, the OpenShift command-line tool. This page doesn't cover how to create a cluster. For ROSA, see [Get started with ROSA](https://docs.aws.amazon.com/rosa/latest/userguide/getting-started.html) in the AWS documentation.
* Permission to create a project. You don't need cluster admin rights.
* [Helm](https://helm.sh/docs/intro/install/) 3.12 or later.
* OpenSSL, to generate the encryption key and the task runner token.
* For the quick start, a default storage class in the cluster, for n8n's persistent volume.
* For queue mode, a PostgreSQL database and a Redis instance that the cluster can reach.

### Create the project and the core Secret

The chart reads n8n's encryption key and the task runner token from a Secret that you create. Every installation on this page uses this project and Secret, so create them once:

```bash
oc new-project n8n

oc create secret generic n8n-core-secrets --namespace n8n \
	--from-literal=N8N_ENCRYPTION_KEY="$(openssl rand -base64 32)" \
	--from-literal=N8N_RUNNERS_AUTH_TOKEN="$(openssl rand -base64 32)"
```

An OpenShift project is a Kubernetes namespace, so the `--namespace n8n` option in each command refers to the project. For what the two keys do, see [Create the namespace and the core Secret](../install-with-helm.md#create-the-namespace-and-the-core-secret) in the Helm guide.

## Settings that OpenShift needs

Every values file on this page includes the same two settings. Without them, n8n's pods don't start on OpenShift:

```yaml
podSecurityContext:
  shared:
    fsGroup: null
    runAsUser: null
    runAsGroup: null

homeEmptyDir:
  enabled: true
```

| Setting | What it does | Why OpenShift needs it |
| --- | --- | --- |
| `podSecurityContext.shared` with `fsGroup`, `runAsUser`, and `runAsGroup` set to `null` | Removes the user and group ID 1000 that the chart sets by default. | The `restricted-v2` SCC gives each pod a user ID, a group ID, and an `fsGroup` from the project's range. It rejects pods that ask for an ID outside that range. |
| `homeEmptyDir.enabled: true` | Mounts an empty volume at `/home/node` on the main, worker, and webhook processor pods. It also points n8n and npm at that directory. | The user ID that OpenShift assigns can't write to the image's `/home/node` directory. Without the volume, n8n stops at startup. |

Keep these points in mind:

* Don't grant the `anyuid` SCC to make the pods start. The chart already sets `runAsNonRoot` and the `RuntimeDefault` seccomp profile, which `restricted-v2` accepts.
* OpenShift removes the volume at `/home/node` when it deletes or replaces the pod. n8n's data directory, `/home/node/.n8n`, is a separate volume on the main pod. With `persistence.enabled: true`, it keeps its data.
* `homeEmptyDir` is available from chart 2.1.0.

## Quick start with a single n8n pod

The quick start runs n8n in standalone mode: one pod, with a SQLite database on a persistent volume. It needs no other services. To run n8n for a team or in production, continue to [Install n8n in queue mode on OpenShift](#install-n8n-in-queue-mode-on-openshift) next.

### Install the chart in standalone mode

Create a values file, then install the chart with it:

```bash
cat > values.yaml <<'EOF'
queueMode:
  enabled: false

database:
  type: sqlite

redis:
  enabled: false

persistence:
  enabled: true

secretRefs:
  existingSecret: n8n-core-secrets

# OpenShift assigns the user and group IDs, so remove the chart's.
podSecurityContext:
  shared:
    fsGroup: null
    runAsUser: null
    runAsGroup: null

# Give the assigned user a home directory it can write to.
homeEmptyDir:
  enabled: true
EOF

helm install n8n oci://ghcr.io/n8n-io/n8n-helm-chart/n8n \
	--namespace n8n \
	--values values.yaml \
	--version '^2.1.0'
```

`--version '^2.1.0'` selects the latest chart 2.x version from 2.1.0. The persistent volume uses the cluster's default storage class.

### Check that n8n is running

Wait for the rollout to finish, then run the chart's connection test:

```bash
oc rollout status deployment --namespace n8n \
	--selector app.kubernetes.io/instance=n8n
helm test n8n --namespace n8n
```

To see the pod, run `oc get pods --namespace n8n`. Standalone mode runs one `n8n-main` pod with two containers. Its `READY` column should show `2/2`.

If no pod appears, or the pod doesn't become ready, see [Troubleshoot n8n on OpenShift](#troubleshoot-n8n-on-openshift).

### Open n8n

The chart creates a `ClusterIP` Service, which is only reachable inside the cluster. Forward a local port to it:

```bash
oc port-forward service/n8n-main --namespace n8n 5678:5678
```

Open `http://localhost:5678` and create the owner account. To stop forwarding, press `Ctrl+C`. To reach n8n at a public address instead, see [Expose n8n with an OpenShift Route](#expose-n8n-with-an-openshift-route).

## Install n8n in queue mode on OpenShift

Use queue mode for production-scale deployments. Main pods serve the editor and API, and worker pods take executions from a Redis queue. Queue mode needs PostgreSQL and Redis. For how it works, see [Enable queue mode](../../configure-n8n/scaling/enable-queue-mode.md).

If the quick start release is still running, remove it before you continue. Queue mode starts as a new instance, because the quick start keeps its data in SQLite, which doesn't carry over to PostgreSQL.

{% hint style="danger" %}
**Uninstalling the quick start deletes its data**

Helm deletes the release's volume with the release. This removes the quick start's workflows, credentials, and owner account. Back up anything you want to keep first. See [Back up and restore](../../keep-n8n-running/backup-and-restore.md).
{% endhint %}

The project and the core Secret stay, so n8n keeps the same encryption key:

```bash
helm uninstall n8n --namespace n8n
```

### Provide PostgreSQL and Redis

The chart doesn't install PostgreSQL or Redis. Use services that you already run, for example managed services from your cloud provider. n8n creates its tables on startup, but not the database itself. Create an empty database that n8n's user owns first. For supported PostgreSQL versions, see [Choose n8n's database](../../configure-n8n/choose-n8ns-database.md).

{% hint style="warning" %}
**PostgreSQL and Redis inside the cluster need a persistent volume**

If you run PostgreSQL or Redis in the OpenShift cluster, give each one a persistent volume for its data directory. The user ID that OpenShift assigns can't write to an image's own data directory. Redis then starts, but fails minutes later with a `MISCONF` error, and n8n pods that start afterward crash.

Don't use the example manifests from [Deploy PostgreSQL and Redis](../install-with-helm.md#deploy-postgresql-and-redis) in the Helm guide without changes. n8n hasn't tested them on OpenShift, and the Redis example has no data volume.
{% endhint %}

Store the database password in a Secret. The first command asks for the password without showing it on screen:

```bash
printf "PostgreSQL password: "; IFS= read -r -s N8N_DB_PASSWORD; echo
oc create secret generic n8n-db-secret --namespace n8n \
	--from-literal=password="$N8N_DB_PASSWORD"
```

### Install the chart in queue mode

Replace the content of `values.yaml` with the following, or create the file if you skipped the quick start. Replace `<your-postgresql-host>` and `<your-redis-host>` with your hosts, and change the database name and user if yours differ:

{% code title="values.yaml" %}
```yaml
queueMode:
  enabled: true
  workerReplicaCount: 2

database:
  type: postgresdb
  host: <your-postgresql-host>
  database: n8n
  user: n8n
  passwordSecret:
    name: n8n-db-secret
    key: password

redis:
  enabled: true
  host: <your-redis-host>

secretRefs:
  existingSecret: n8n-core-secrets

# OpenShift assigns the user and group IDs, so remove the chart's.
podSecurityContext:
  shared:
    fsGroup: null
    runAsUser: null
    runAsGroup: null

# Give the assigned user a home directory it can write to.
homeEmptyDir:
  enabled: true
```
{% endcode %}

Then install the chart with it:

```bash
helm install n8n oci://ghcr.io/n8n-io/n8n-helm-chart/n8n \
	--namespace n8n \
	--values values.yaml \
	--version '^2.1.0'
```

For passwords, TLS, and other connection settings, see [`values.yaml`](https://github.com/n8n-io/n8n-hosting/blob/main/charts/n8n/values.yaml) in the chart.

In queue mode, n8n stores binary data, such as uploaded files, in the database. It needs no shared volume and no object storage. For other options, see [Binary data](https://github.com/n8n-io/n8n-hosting/blob/main/charts/n8n/README.md#binary-data) in the chart's README.

### Check that queue mode is running

Wait for the rollout to finish, then run the chart's connection test:

```bash
oc rollout status deployment --namespace n8n \
	--selector app.kubernetes.io/instance=n8n
helm test n8n --namespace n8n
```

To see the pods, run `oc get pods --namespace n8n`. Queue mode runs one `n8n-main` pod and two `n8n-worker` pods. Each worker's `READY` column shows `2/2` because a worker pod has two containers: n8n and the task runner sidecar.

To open the editor, forward a port with `oc port-forward service/n8n-main --namespace n8n 5678:5678`, then open `http://localhost:5678`.

## Expose n8n with an OpenShift Route

To reach n8n from outside the cluster, turn on the chart's Ingress. OpenShift creates a Route for each Ingress, and its router serves the Route over HTTPS with the cluster's wildcard certificate. You don't need a Gateway or a certificate of your own for a host under the cluster's application domain.

### Choose the host for n8n

Hosts under the cluster's application domain work without a DNS record of your own. To find the domain, print the web console's address:

```bash
oc whoami --show-console
```

The address looks like `https://console-openshift-console.apps.<cluster-domain>`. Use a host under the same `apps.<cluster-domain>` domain, and set it for the next command:

```bash
export N8N_DOMAIN=n8n.apps.<cluster-domain>
```

### Add the Ingress to the values file

Add the Ingress to `values.yaml`, then apply the change. Run the `cat` command once. If `values.yaml` already has an `ingress` block, edit that block instead:

```bash
cat >> values.yaml <<EOF

ingress:
  enabled: true
  className: openshift-default
  annotations:
    route.openshift.io/termination: edge
    haproxy.router.openshift.io/timeout: 300s
    haproxy.router.openshift.io/timeout-tunnel: 1h
  hosts:
    - host: $N8N_DOMAIN
      paths:
        - path: /
          pathType: Prefix
  # Used by the second Ingress that the chart creates for webhook processors.
  webhook:
    annotations:
      route.openshift.io/termination: edge
      haproxy.router.openshift.io/timeout: 300s
      haproxy.router.openshift.io/timeout-tunnel: 1h
EOF

helm upgrade n8n oci://ghcr.io/n8n-io/n8n-helm-chart/n8n \
	--namespace n8n \
	--values values.yaml \
	--version '^2.1.0'
```

The annotations configure the Route:

| Annotation | What it does |
| --- | --- |
| `route.openshift.io/termination: edge` | The router ends TLS and sends plain HTTP to the n8n pods. n8n hasn't tested the `reencrypt` termination. |
| `haproxy.router.openshift.io/timeout: 300s` | Lets the router wait up to 300 seconds for n8n to send data. The router's default is 30 seconds. Without this annotation, a webhook that takes longer than that to respond gets a `504` response. |
| `haproxy.router.openshift.io/timeout-tunnel: 1h` | Keeps upgraded connections open, such as the editor's WebSocket. |

The chart sets n8n's editor and webhook URLs to `https://` and the host, so webhook and OAuth callback URLs use your domain.

### Open n8n at the Route's host

List the Routes that OpenShift created:

```bash
oc get routes --namespace n8n
```

The `HOST/PORT` column shows your host. Open it in a browser with `https://` in front, for example `https://n8n.apps.<cluster-domain>`.

With an Ingress, the chart sets `N8N_PROXY_HOPS` to `1`, so n8n reads the client's IP address from the header that the router adds. If you rely on client IP addresses, for example in IP allowlists on **Webhook** nodes, make sure that only the router and the release's own pods can reach the n8n pods. See [Client IP addresses](https://github.com/n8n-io/n8n-hosting/blob/main/charts/n8n/README.md#client-ip-addresses) in the chart's README.

## Use network policies on OpenShift

The chart doesn't need a network policy on OpenShift. With `networkPolicy.enabled: true` and no rules of your own, the chart's policy allows all outgoing traffic, so DNS works.

If you set your own `networkPolicy.egress` rules, allow DNS on port 5353 as well as port 53, for both UDP and TCP. OpenShift's DNS pods listen on port 5353 behind the `dns-default` Service, so a rule for port 53 alone can block DNS lookups.

A list in `networkPolicy.egress` replaces the chart's rules, so n8n can only reach what your rules allow. The example shows the DNS rule only. Add rules for PostgreSQL, Redis, and every service that your workflows call, or n8n can't reach them:

```yaml
networkPolicy:
  enabled: true
  egress:
    # DNS: OpenShift's DNS pods listen on 5353.
    - ports:
        - protocol: UDP
          port: 53
        - protocol: TCP
          port: 53
        - protocol: UDP
          port: 5353
        - protocol: TCP
          port: 5353
    # Add your rules for PostgreSQL, Redis, and other services here.
```

## License, scaling, and upgrades on OpenShift

These tasks work the same way on OpenShift as on any Kubernetes cluster. Follow the Helm guide, and keep the [settings that OpenShift needs](#settings-that-openshift-needs) in your values file:

* [Add your n8n license key](../install-with-helm.md#add-your-n8n-license-key)
* [Scale n8n with the Helm chart](../install-with-helm.md#scale-n8n-with-the-helm-chart)
* [Upgrade the Helm chart](../install-with-helm.md#upgrade-the-helm-chart)

In the Helm guide's commands, replace `--version '^2.0.0'` with `--version '^2.1.0'`. You can run its `kubectl` commands unchanged, or with `oc` in place of `kubectl`.

If you turn on webhook processors with `webhookProcessor.enabled: true`, the chart creates a second Ingress for the production webhook paths, and OpenShift creates Routes for it. The `ingress.webhook.annotations` block from [Add the Ingress to the values file](#add-the-ingress-to-the-values-file) gives those Routes the same timeouts.

## Uninstall n8n from OpenShift

Remove the release, then the project:

```bash
helm uninstall n8n --namespace n8n
oc delete project n8n
```

{% hint style="danger" %}
**Deleting the project deletes your data**

Deleting the project removes everything in it. This includes the encryption key and n8n's volume. Back up anything you want to keep first.
{% endhint %}

## Troubleshoot n8n on OpenShift

Start with the project's events and the main pod's logs:

```bash
oc get events --namespace n8n --sort-by=.lastTimestamp
oc logs deployment/n8n-main --namespace n8n
```

### No pods appear, and the events mention a security context constraint

The events show `unable to validate against any security context constraint`, with a message that `1000` isn't an allowed user or group ID. The chart's default IDs are outside the project's range.

Set `fsGroup`, `runAsUser`, and `runAsGroup` to `null` under `podSecurityContext.shared`, as in [Settings that OpenShift needs](#settings-that-openshift-needs). Don't grant the `anyuid` SCC instead.

### n8n stops with `EACCES: permission denied, mkdir '/.n8n'`

The user ID that OpenShift assigns has no home directory that it can write to. Set `homeEmptyDir.enabled: true`. The same setting fixes community package installations that fail with `EACCES` on `/.npm`.

`homeEmptyDir` needs chart 2.1.0 or later. To check which chart version your release runs, look at the `CHART` column of `helm list --namespace n8n`.

### A webhook returns a `504` response after 30 seconds

By default, the OpenShift router closes a request when n8n sends no data for 30 seconds. Add the `haproxy.router.openshift.io/timeout` annotation to the Ingress, as in [Add the Ingress to the values file](#add-the-ingress-to-the-values-file).

### n8n logs `EAI_AGAIN` errors after you add your own network policy

`EAI_AGAIN` means that n8n can't resolve a host name. If the errors started with your egress rules, the rules probably block DNS. Allow port 5353 as well as port 53, as in [Use network policies on OpenShift](#use-network-policies-on-openshift).

### Pods stay in `ImagePullBackOff` with a rate limit error

On a new cluster, the first image pulls can reach Docker Hub's limit for anonymous pulls. The pod's events then show `toomanyrequests`. Pull the same images from GitHub Container Registry instead. Add this block to `values.yaml`, then run `helm upgrade`:

```yaml
image:
  repository: ghcr.io/n8n-io/n8n

taskRunners:
  image:
    repository: ghcr.io/n8n-io/runners
```

### A Code node stops after 60 seconds

This limit isn't specific to OpenShift. The task runner stops a Code node task after 60 seconds by default. To allow longer tasks, set `N8N_RUNNERS_TASK_TIMEOUT` in both `env.shared` and `env.taskRunner`, because n8n and the task runner each apply the limit. The value is in seconds:

```yaml
env:
  shared:
    N8N_RUNNERS_TASK_TIMEOUT: 300
  taskRunner:
    N8N_RUNNERS_TASK_TIMEOUT: 300
```

### `helm upgrade` fails after you turn on persistence with Helm 4

If you set `persistence.enabled: true` on a release that you installed without it, Helm 4 can fail with `spec.strategy.rollingUpdate: Forbidden: may not be specified when strategy type is 'Recreate'`. This also isn't specific to OpenShift. Run that upgrade once with `--server-side=false`.

## Next steps

* [`openshift.yaml`](https://github.com/n8n-io/n8n-hosting/blob/main/charts/n8n/examples/openshift.yaml): the chart's complete OpenShift example, in queue mode with webhook processors.
* [Security context](https://github.com/n8n-io/n8n-hosting/blob/main/charts/n8n/README.md#security-context) in the chart's README: how the chart's security settings work, including `homeEmptyDir`.
* [Next steps](../install-with-helm.md#next-steps) in the Helm guide: the chart's other examples and settings.

## Related resources

* [Install with Helm](../install-with-helm.md)
* [Upgrade to Helm chart 2.0](upgrade-to-helm-chart-20.md)
* [Enable queue mode](../../configure-n8n/scaling/enable-queue-mode.md)
* [Production requirements](../production-requirements.md)
