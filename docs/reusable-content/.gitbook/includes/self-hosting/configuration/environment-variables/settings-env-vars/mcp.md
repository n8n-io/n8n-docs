---
title: mcp
---
| Variable | Type | Default | Description |
| :------- | :--- | :------ | :---------- |
| `N8N_MCP_MANAGED_BY_ENV` | Boolean | `false` | Set to `true` to manage MCP settings from environment variables. When `true`, n8n applies the MCP variables on every startup and locks the matching UI controls. |
| `N8N_MCP_ACCESS_ENABLED` | Boolean | `false` | Whether to enable instance-level MCP access (`true`) or not (`false`). |
| `N8N_MCP_PREFERENCES_ENABLED` | Boolean | Unset | Whether MCP clients can read and save preferences. Requires instance-level MCP access and preferences for the instance. If unset, n8n uses the saved MCP preference setting, or off on Enterprise and on for other plans if there's no saved setting. |
