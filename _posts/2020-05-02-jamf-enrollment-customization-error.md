---
layout: single
title: "Jamf Enrollment Customization - kCFErrorDomainCFNetwork:303"
date: 2020-05-02 16:43:48 
header:
  teaser: /assets/images/2020/05/Screenshot-2020-05-02-16.14.39-300x203.png
categories:
  - "Errors"
tags:
  - "Jamf Pro"
---

![](/assets/images/2020/05/Screenshot-2020-05-02-16.14.39-300x203.png)

At [dataJAR](<https://datajar.co.uk>), I recently worked with a customer which wanted to make use of [Jamf Pro's Enrollment Customization](<https://docs.jamf.com/jamf-pro/administrator-guide/Enrollment_Customization_Settings.html>) option.

However, with everything setup, we were presented with the message ["Error <kCFErrorDomainCFNetwork:303>"](<https://developer.apple.com/documentation/cfnetwork/cfnetworkerrors/cferrorhttpparsefailure>) whenever trying to load any of the defined PreStage Panes.

I reached out to Jamf Support, but they hadn't see this issue & searching the [macadmins Slack](<https://www.macadmins.org>) didn't bring up anything either.

Long story short (& in an attempt to not create my own [DenverCoder9](<https://xkcd.com/979/>) moment), we discovered the issue to be down to the environments ingress controller being configured with HTTP/2 support by default.

As soon as we disabled HTTP/2, everything worked as expected.

Hope this helps someone else too.
