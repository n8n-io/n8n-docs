---
title: mcp
---
| Variable | Type | Default | Description |
| :------- | :--- | :------ | :---------- |
| `N8N_MCP_MANAGED_BY_ENV` | Boolean | `false` | Set to `true` to manage MCP settings from environment variables. When `true`, n8n applies the MCP variables on every startup and locks the matching UI controls. |
| `N8N_MCP_ACCESS_ENABLED` | Boolean | `false` | Whether to enable instance-level MCP access (`true`) or not (`false`). |
| `N8N_MCP_PREFERENCES_ENABLED` | Boolean | Unset | Whether MCP clients can read and save preferences. Requires instance-level MCP access and preferences for the instance. If unset, n8n uses the saved MCP preference setting, or off on Enterprise and on for other plans if there's no saved setting. |
| `N8N_MCP_SKILLS_ENABLED` | Boolean | - | Whether MCP clients can use skills through the MCP skills extension (`true`) or not (`false`). When `N8N_MCP_MANAGED_BY_ENV` is `true`, this sets the **Skills** setting in **Instance settings** > **Instance-level MCP**. The `128_mcp_skills_extension` feature flag must also be on. If you don't set `N8N_MCP_SKILLS_ENABLED`, n8n keeps the saved setting. Without a saved setting, the extension is off on an Enterprise plan and on for other plans. `N8N_MCP_SKILLS_ENABLED` is available from n8n 3.8.0. |
