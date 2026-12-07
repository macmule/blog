---
layout: single
title: "Jamf Pro - No more DEP sync errors"
date: 2020-04-10 16:04:35 
header:
  teaser: /assets/images/2020/04/Screenshot-2020-04-10-15.51.59-1024x164.png
categories:
  - "Info"
tags:
  - "dep"
  - "Jamf Pro"
---

![](/assets/images/2020/04/Screenshot-2020-04-10-15.51.59-1024x164.png)

With the release of Jamf Pro 10.20.0, Jamf has fixed [[PI-007508]](<https://docs.jamf.com/10.20.0/jamf-pro/release-notes/Bug_Fixes_and_Enhancements.html>). This is the PI for DEP Sync failing due to TLS changes being needed for on-prem installs & one which I blogged [here.](<https://macmule.com/2019/10/01/more-dep-sync-errors/>)

The fix from Jamf forces TLS1.2 for connections to Apple for DEP/Automated Device Enrollment.

So, if you made a change to your TLS settings as I mentioned in my [previous blog post](<https://macmule.com/2019/10/01/more-dep-sync-errors/>), you can remove those changes.

At [dataJAR,](<https://datajar.co.uk>) we've been running all [datajar.mobi](<https://datajar.co.uk/fully-managed/>) deployments with no TLS settings enforced via our [setenv.sh](<https://github.com/dataJAR/Reference-Kubernetes-Build/blob/master/build/jss/config/setenv.sh#L4>) for a couple of weeks now & all is syncing as expected.
