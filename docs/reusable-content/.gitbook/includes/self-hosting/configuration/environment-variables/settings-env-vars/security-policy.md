---
title: security-policy
---
| Variable | Type | Default | Description |
| :------- | :--- | :------ | :---------- |
| `N8N_SECURITY_POLICY_MANAGED_BY_ENV` | Boolean | `false` | Set to `true` to manage the security policy from environment variables. When `true`, n8n applies the security policy variables on every startup and locks the matching UI controls. |
| `N8N_MFA_ENFORCED_ENABLED` | Boolean | `false` | Whether to enforce two-factor authentication for all users (`true`) or not (`false`). |
| `N8N_PERSONAL_SPACE_PUBLISHING_ENABLED` | Boolean | `true` | Whether users can publish from their personal space (`true`) or not (`false`). |
| `N8N_PERSONAL_SPACE_SHARING_ENABLED` | Boolean | `true` | Whether users can share resources from their personal space (`true`) or not (`false`). |
| `N8N_DATA_REDACTION_ENFORCEMENT_SCOPE` | Enum string: `none`, `production`, `manual-and-production` | `none` | The minimum redaction scope that n8n enforces on every workflow:<ul><li>`none`: n8n doesn't enforce redaction. Each workflow uses its own redaction settings.</li><li>`production`: n8n redacts data from production executions.</li><li>`manual-and-production`: n8n redacts data from manual and production executions.</li></ul>Requires an Enterprise license with the data redaction feature. When `N8N_SECURITY_POLICY_MANAGED_BY_ENV` is `true`, n8n doesn't start if the value isn't one of these three. Available from n8n 2.50.7 and n8n 3.7.0. |
