---
title: Manage users with SAML
description: How to manage users and user logins with SAML enabled.
contentType: howto
nodeTitle: Manage users with SAML
originalFilePath: user-management/saml/managing.md
originalUrl: 'https://docs.n8n.io/user-management/saml/managing'
url: >-
  https://docs.n8n.io/administer/manage-users-and-access/verify-user-identity/use-saml/manage-users-with-saml
layout:
  description:
    visible: false
---

# Manage users with SAML <a href="#manage-users-with-saml" id="manage-users-with-saml"></a>

When SAML is enabled, you can exempt individual users from SAML sign-in and remove users you've deleted from your IdP.

{% include "https://app.gitbook.com/s/GixZThfitWP21x2gQFpD/~/reusable/9DXSTQsxYGisAV8xk6p4/" %}

## Exempt users from SAML <a href="#exempt-users-from-saml" id="exempt-users-from-saml"></a>

You can allow users to log in without using SAML. To do this:

1. Go to **Instance settings** > **Users**.
2. Select the menu icon by the user you want to exempt from SAML.
3. Select **Allow Manual Login**.

## Deleting users <a href="#deleting-users" id="deleting-users"></a>

If you remove a user from your IdP, they remain logged in to n8n. You need to manually remove them from n8n as well. Refer to [Manage users](../../manage-users/add-and-remove-users.md) for guidance on deleting users.

## Related resources

* [Use SAML](./)
* [Set up SAML](set-up-saml.md)
* [Okta Workforce Identity SAML setup](set-up-okta-workforce-identity-saml.md)
* [Azure AD SAML setup](set-up-azure-ad-saml.md)
* [Troubleshoot SAML](troubleshoot-saml.md)
