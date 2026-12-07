---
layout: single
title: "Jamf Switcher - 1.3.1"
date: 2021-10-24 11:58:39 
header:
  teaser: /assets/images/2020/01/Jamf-Switcher-512x512-1-e1586979497608.png
categories:
  - "Application"
tags:
  - "jamfswitcher"
---

![](/assets/images/2020/01/Jamf-Switcher-512x512-1-e1586979497608.png)

Yesterday, [we](<https://datajar.co.uk>) released [Jamf Switcher](<https://github.com/jamf/Jamf-Switcher/>), bringing the app to [1.3.1](<https://github.com/jamf/Jamf-Switcher/releases/tag/1.3.1>).

This release is needed if you're running Jamf Pro 10.33+.  Due to the Self Service Bookmark XML in Jamf 10.33.0 changing the element  `<attribute name="jssdescription" type="string">JSS</attribute>` to: `<attribute name="serverdescription" type="string">JSS</attribute>`.

Without this change, no data is shown.

[Jamf Switcher](<https://github.com/jamf/Jamf-Switcher/>) will now check for either XML element, meaning this release will work for 10.33+ and prior.
