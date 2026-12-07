---
layout: single
title: "macOS Mojave & Screen Sharing changes"
date: 2018-10-09 22:37:38 
header:
  teaser: /assets/images/2018/10/OK-ScreenSharing.png
categories:
  - "Musing"
tags:
  - "macOS mojave"
  - "mdm"
  - "Screen Sharing"
---

![](/assets/images/2018/10/OK-ScreenSharing.png)

A week ago today, I presented at [MacSysAdmin.](<https://macmule.com/2018/10/07/mucking-about-with-mojave/>) Within my talk I advised of a change with the kickstart command & macOS Mojave.

Well, things have changed some. See below for more details.



<!--more-->

 

# Last Week

Within my [MacSysAdmin](<https://macmule.com/2018/10/07/mucking-about-with-mojave/>) talk, I ran through the Apple KB ["Prepare your institution for iOS 12 or macOS Mojave"](<https://support.apple.com/en-gb/HT209028>)

One of the points within, contained the below (& still does at the time of writing):
    
    
    For increased security, using the kickstart command to enable remote management on a Mac will only allow you to observe it when sharing its screen. If you wish to control the Mac while sharing its screen, enable remote management in System Preferences.

# This Week 

A new KB has surfaced today: ["Use the kickstart command-line utility on macOS Mojave 10.14"](<https://support.apple.com/en-us/HT209161>).

The first section states pretty much what is quoted above, but the latter:
    
    
    **Use Screen Sharing to control a Mac that's enrolled in MDM**
    
    If your Mac is enrolled in Mobile Device Management (MDM) via [User Approved MDM enrollment](<https://support.apple.com/kb/ht208019>) or via [Device Enrollment](<https://support.apple.com/kb/ht204142>), you can allow theMac to be controlled with Screen Sharing.
    
    1. Use [kickstart to enable Remote Management](<https://support.apple.com/kb/ht201710>).
    2. Use the [Privacy Preferences Policy Control](<https://developer.apple.com/go/?id=configuration-profile-reference>) payload. Use the PostEvent key and set the the Identifier string to com.apple.screensharing.agent. Set the IdentifierType string to bundleID.

# Next Week

I dare not speculate..
