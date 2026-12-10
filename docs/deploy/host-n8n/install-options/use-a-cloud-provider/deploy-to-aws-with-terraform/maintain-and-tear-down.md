---
description: Upgrade the terraform-aws-n8n module, manage encryption keys, verify database TLS, and configure deletion protection.
layout:
  description:
    visible: false
---

# Maintain and tear down the AWS deployment

This page covers how to upgrade a deployment made with the [terraform-aws-n8n](https://github.com/n8n-io/terraform-aws-n8n) module, and the encryption key and database protection settings to check before you recover or tear one down. For troubleshooting, see the module's documentation on [GitHub](https://github.com/n8n-io/terraform-aws-n8n).

## Upgrade the module

Each module release installs one n8n Helm chart version, and that chart sets the n8n version. To upgrade n8n, upgrade the module:

1. Read the [changelog](https://github.com/n8n-io/terraform-aws-n8n/blob/main/CHANGELOG.md) for every release between your version and the one you're moving to.
2. Back up the database and the n8n encryption key. See [Back up and restore](../../../keep-n8n-running/backup-and-restore.md).
3. Download the new module version:

    ```bash
    terraform init -upgrade
    ```

4. Run `terraform plan`, review the plan, then run `terraform apply`.

A `version = "~> 1.0"` constraint keeps you on module 1.x. To run a different n8n 3.x version from the one the module installs, set `n8n_image_tag`.

If the apply fails, the module doesn't roll the n8n release back. Fix the cause, then apply again.

## Upgrade from a pre-release module version

Module 1.0 moves a deployment from n8n 2.x to n8n 3.x.

{% hint style="warning" %}
**The upgrade to n8n 3.0 is one way**

n8n 3.0 changes the database on its first start, and n8n 2.x can't run on the changed database. To go back, you restore a database backup from before the upgrade and return to the module version you upgraded from.
{% endhint %}

Before you apply:

1. Update n8n to the latest 2.x version by setting `n8n_image_tag`. Newer 2.x versions check more of the changes in n8n 3.0.
2. In n8n, open **Instance settings** > **Migration report** as an instance owner or admin. Fix the issues marked **Upgrade blocked** and **Executions will fail**. See [n8n 3.0 migration tool](https://app.gitbook.com/s/hhM8Cox90Piiv0u0EgHM/v30-migration-tool).
3. Back up the database, and keep the n8n encryption key with the backup.
4. Remove `n8n_image_tag`, or change it to an n8n 3.x version. An n8n 2.x tag fails the plan.
5. Change the module's `version` to `"~> 1.0"`.

Module 1.0 also changes these defaults:

| What changes | To keep the earlier behavior |
|---|---|
| JavaScript tasks in the Code node stop after 60 seconds instead of 300. | Set `n8n_task_runner_timeout = 300`. |
| Each worker runs 10 executions at a time instead of 100. | Set `n8n_execution_concurrency_limit = 100`. |
| The module rejects `EXECUTIONS_DATA_PRUNE` in `n8n_extra_env` and `n8n_worker_extra_env`. | Set `n8n_pruning_enabled = false` in the same change, or pruning turns on. |

A failed apply also no longer rolls the n8n release back. Keep that default for this upgrade, because a rollback would start n8n 2.x on a database that n8n 3.x has already changed.

Then follow the steps in [Upgrade the module](#upgrade-the-module). The module's [changelog](https://github.com/n8n-io/terraform-aws-n8n/blob/main/CHANGELOG.md) lists every change in 1.0. For what changes in n8n itself, see [n8n 3.0 breaking changes](https://app.gitbook.com/s/hhM8Cox90Piiv0u0EgHM/v30-breaking-changes).

## Bring your own KMS key

By default, the module creates and manages its own KMS key to encrypt the RDS instance and the S3 bucket. To encrypt with a key you already own instead, for example one a central security team controls:

```hcl
create_db_kms_key = false
db_kms_key_arn    = "arn:aws:kms:eu-west-1:123456789012:key/1a2b3c4d-..."

create_s3_kms_key = false
s3_kms_key_arn    = "arn:aws:kms:eu-west-1:123456789012:key/1a2b3c4d-..."
```

Set both the boolean and the ARN together: the boolean alone stops the module creating its own key, and the ARN alone is ignored.

{% hint style="info" %}
**The CloudWatch Logs group needs its own key policy statement**

RDS can use your key through a grant, but CloudWatch Logs rejects a key that doesn't explicitly name the regional Logs service principal in its key policy. Without that statement, the module's `postgresql` log group falls back to CloudWatch's own managed key instead of yours. Add a statement granting `kms:Encrypt`, `kms:Decrypt`, `kms:ReEncrypt*`, `kms:GenerateDataKey*`, and `kms:DescribeKey` to the `logs.<region>.amazonaws.com` principal, then set `db_logs_kms_key_enabled = true` and `db_logs_kms_key_arn` to the same key.
{% endhint %}

## Verify the PostgreSQL TLS certificate

By default, the connection between n8n and the module's RDS instance is encrypted but unverified (`DB_POSTGRESDB_SSL_REJECT_UNAUTHORIZED=false`), because the RDS server certificate chains to Amazon's own certificate authority, which Node.js doesn't trust by default. To verify the server identity as well as encrypt the connection:

```hcl
db_postgresdb_ssl_reject_unauthorized = true
db_postgresdb_ssl_ca_pem              = file("${path.module}/global-bundle.pem")
```

Download the combined CA bundle from AWS's trust store at `https://truststore.pki.rds.amazonaws.com`. The module mounts it read-only on every n8n pod and points `DB_POSTGRESDB_SSL_CA_FILE` at it.

## KMS keys after terraform destroy

The module schedules its managed KMS keys for deletion seven days after a `terraform destroy`, rather than deleting them immediately. A key becomes unusable as soon as deletion is scheduled, even though permanent loss only occurs once the seven-day window completes. To reuse a key after a completed destroy, cancel its deletion, enable it, and import it back into Terraform state before re-applying:

```bash
aws kms cancel-key-deletion --key-id <key-id>
aws kms enable-key --key-id <key-id>
```

{% hint style="warning" %}
**A pending-deletion key blocks recovery, even with a retained snapshot or S3 objects**

RDS snapshots and S3 objects encrypted with the module's own KMS keys can't be decrypted once the key enters `PendingDeletion`. If you need encrypted backups to outlive a `terraform destroy`, manage a retained KMS key outside the module. For existing deployments, copy RDS snapshots with that key and re-encrypt or copy S3 objects before destroying; changing the configured key doesn't re-encrypt existing data.
{% endhint %}

## Deletion protection and teardown

The module defaults to teardown-friendly settings, so example deployments can be destroyed cleanly:

| Setting | Default | Production value |
|---|---|---|
| `db_deletion_protection` | `false` | `true` |
| `db_skip_final_snapshot` | `true` | `false` (also set `db_final_snapshot_identifier`) |
| `db_delete_automated_backups` | `true` | `false` |
| `s3_force_destroy` | `true` | `false` |

All four are in-place changes on an existing deployment and don't force replacement. Apply these settings before running `terraform destroy`. Terraform uses the values in state, not un-applied configuration. Editing a `.tfvars` file and immediately running destroy therefore still uses the old values.

## Related resources

* [Deploy to AWS with Terraform](./)
* [Deploy your first n8n instance on AWS](deploy-your-first-instance.md)
* [Scale and run at high availability on AWS](scale-and-run-at-high-availability.md)
* [Configure Enterprise features on AWS](use-enterprise-features-on-aws.md)
* [Customize the AWS infrastructure](customize-the-infrastructure.md)
