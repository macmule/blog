---
layout: single
title: "Adobe Admin Console Packages - 2.0"
date: 2024-06-17 13:45:30 
header:
  teaser: /assets/images/2024/06/adminconsole2.0.png
categories:
  - "Info"
tags:
  - "Adobe"
  - "AutoPKG"
  - "munki"
---

[![](/assets/images/2024/06/adminconsole2.0.png)](</assets/images/2024/06/adminconsole2.0.png>)

In June 2023, Adobe announced on that [flat packages were available via the Adobe Admin Console.](<https://community.adobe.com/t5/enterprise-teams-discussions/new-packaging-features-on-the-adobe-admin-console/m-p/13877948>) However, at the time these were limited to [templates](<https://helpx.adobe.com/uk/enterprise/using/package-templates.html>) which would include one or more titles chosen by Adobe. Prior to this all macOS packages created by the Adobe Admin Console were bundle packages.

Fast forward to April 2024, and Adobe announced that the [Adobe Admin Console now defaults to creating flat packages for macOS](<https://helpx.adobe.com/uk/enterprise/using/create-flat-packages.html>) and the content of these packages are defined by the admin within the Adobe Admin Console.

Why does this matter? Well, bundle packages were deprecated in macOS 14.4 and if you're testing macOS Sequoia (and you really should be), you'll find that bundle packages are no longer supported.

A new version of our [Adobe Admin Console Packages recipes and processor](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%20Admin%20Console%20Packages#readme>) have been released, which add flat package support, moves the uninstall step to a script and if you import a bundle package it will set the maximum OS to 14.99. For full details, please see the [readme](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%20Admin%20Console%20Packages#readme>).

If you want to know more about our [Adobe Admin Console Packages recipes](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%20Admin%20Console%20Packages#readme>), please see the prior post [here.](<https://macmule.com/2022/03/27/adobe-admin-console-packages-and-autopkg/>)
