---
layout: single
title: "Jamf Switcher - 1.3"
date: 2021-07-02 22:31:32 
header:
  teaser: /assets/images/2020/01/Jamf-Switcher-256x256-1.png
categories:
  - "Application"
tags:
  - "jamfswitcher"
---

![](/assets/images/2020/01/Jamf-Switcher-256x256-1.png)

[We've](<https://datajar.co.uk>) just released a little update to [Jamf Switcher](<https://github.com/jamf/Jamf-Switcher/releases/tag/1.3>), bringing the app to [1.3](<https://github.com/jamf/Jamf-Switcher/releases/tag/1.3>).

This release is needed if you're running Jamf Pro 10.30+. As the location and the format of Self Service bookmarks changed with this release from being XML files located within "/Library/Application Support/JAMF/Self Service/Managed Plug-ins/" to a single file located at: "~/Library/Application Support/com.jamfsoftware.selfservice.mac/CocoaAppCD.storedata"

[Jamf Switcher](<https://github.com/jamf/Jamf-Switcher/releases/tag/1.3>) will automatically switch over to this new file when present.
