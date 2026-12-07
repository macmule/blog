---
layout: single
title: "Authenticating 10.7 Macs To A RADIUS Server With Certificate Enabled PEAP Authentication"
date: 2012-05-16 23:47:54 
header:
  teaser: /assets/images/2021/11/lion-240.png
categories:
  - "How to"
tags:
  - "10.7"
  - "Configuration Profile"
  - "JSS"
  - "RADIUS"
---

![](/assets/images/2021/11/lion-240.png)

Subject's a mouthful eh? Basically, I needed for my 10.7 Macs to authenticate to our RADIUS wireless network using PEAP authentication & the Mac's Certificate from our domain.

Below are the steps taken.

# Pre-reqs

The Macs need to be bound to AD and managed by Jamf.

With these items covered, the below can be attempted.

# Steps

  1. Follow [this Apple KB article](<http://support.apple.com/kb/HT4784>) to get the Mac Client to request a certificate from our Domain. upload this & deploy toyour 10.7 clients as a Computer Level profile.
  2. Next create a new Computer Level Configuration Profile in our JSS with our Wireless Networks SSID & certificates.Under Protocols, tick PEAP, Directory Authentication & in the Username field enter "$COMPUTERNAME" (as below)



[![](/assets/images/2012/05/radius-authen-casper-cut.png)](</assets/images/2012/05/radius-authen-casper-cut.png>)

The Mac client should now authenticate as itself to the RADIUS server using it's certificate from AD.
