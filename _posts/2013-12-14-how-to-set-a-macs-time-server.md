---
layout: single
title: "How To: Set a Macs Time Server"
date: 2013-12-14 23:00:26 
header:
  teaser: /assets/images/2013/12/DateTime-300x300.png
categories:
  - "How to"
tags:
  - "MCX"
  - "NTP"
  - "Scripting"
---

![Date&Time](/assets/images/2013/12/DateTime-300x300.png)

A [recent post](<http://macmule.com/2013/11/30/how-to-sync-time-with-ntp-via-script/> "How To: Sync Time With NTP via Script") showed how to forcibly update a Macs time against a given NTP server, i've since been asked how to set the Macs NTP server.

This post will try & show you how.



<!--more-->

 

1st way is via a script, I use  single script which is an almagamation of 2 scripts that used to come with Casper Resource Kit & these can be found at the following: [setTimeServers.sh](<https://jamfnation.jamfsoftware.com/viewProductFile.html?id=135&fid=471>) & [setTimeZone.sh](<https://jamfnation.jamfsoftware.com/viewProductFile.html?id=135&fid=472>).

I run the above as part of my post imaging script BEFORE the AD Bind.

2nd, to enforce the settings further I use the MCX shown below.

> **Display Name:** Time Server  
> **Application Domain:** com.apple.MCX  
> **Key Name:** timeServer  
> **Key Type:** string  
> **Key Value:** yourntp.fqdn

This has the added benefit of greying out the Time Server setting under System Preferences > Date & Time, allowing users to change the Timezone themselves but still keep the Mac pointing to the NTP server you've set.

[![timeserver](/assets/images/2013/12/timeserver-1024x915.png)](</assets/images/2013/12/timeserver.png>)
