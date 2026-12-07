---
layout: single
title: "Blocking macOS Catalina with Jamf Pro"
date: 2019-10-07 21:32:21 
header:
  teaser: /assets/images/2019/10/Block-catalina-e1570477877149.png
categories:
  - "How to"
tags:
  - "Jamf Pro"
  - "macOS Catalina"
  - "Restricted Software"
---

![](/assets/images/2019/10/Block-catalina-e1570477877149.png)

[Tonight, Apple released macOS Catalina](<https://www.apple.com/uk/newsroom/2019/10/macos-catalina-is-available-today/>).

See below on how to block this upgrade with Jamf Pro.



<!--more-->

 

## Why block?

As with any new OS release, you might have some required software titles which are not compatible with the new OS & especially some of the more security focused changes.

For example, today [Adobe released a KB](<https://helpx.adobe.com/enterprise/kb/known-issues-macos-1015-catalina.html>) with some details around issues with Creative Cloud Packages & macOS Catalina, below is an excerpt.  


![](https://i0.wp.com/macmule.com/wp-content/uploads/2019/10/Screenshot-2019-10-07-21.02.17.png?fit=687%2C442&ssl=1)<https://helpx.adobe.com/enterprise/kb/known-issues-macos-1015-catalina.html>  


The writing has been on the wall for [32-bit apps since 10.13.4,](<https://support.apple.com/en-gb/HT208436>) & at WWDC this year it was mentioned that Catalina would not support 32-bit apps.

So, you might need to block Catalina whilst some of these needed software titles are updated.

## But we deferred?

Deferral only works for updates, not upgrades.

So, 10.14.x updates. Not the macOS 10.15 upgrade.

## Enter Restricted Software

[](<https://docs.jamf.com/10.15.0/jamf-pro/administrator-guide/Restricted_Software.html>)[Restricted Software](<https://docs.jamf.com/10.15.0/jamf-pro/administrator-guide/Restricted_Software.html>) can be used here as one method to block folks from installing macOS Catalina.

Admittedly, there are methods to subvert this. But they are better discussed elsewhere.

To block macOS Catalina via [Restricted Software,](<https://docs.jamf.com/10.15.0/jamf-pro/administrator-guide/Restricted_Software.html>) see the below:

![](https://i0.wp.com/macmule.com/wp-content/uploads/2019/10/Screenshot-2019-10-07-20.23.05.png?fit=687%2C442&ssl=1)

You can tweak these options as per your requirements, but the above should be the bare minimum. The scope & message etc should all be set as per your organisational needs.

I will advise not to check "Delete Application" as from previous experience, Apple will push the install.app, if deleted.

Also, wildcards might not work currently as their appears to be a Jamf Pro PI around them at the moment.

## There is no step 2!

Actually there is, the [Restricted Software](<https://docs.jamf.com/10.15.0/jamf-pro/administrator-guide/Restricted_Software.html>) setting will only apply to devices within scope one their Management Framework has refreshed.

This happens periodically on macOS devices, but you can force this via the below when ran as sudo:
    
    
    /usr/local/bin/jamf manage  
    

The above is handy for running locally when testing the [Restricted Software](<https://docs.jamf.com/10.15.0/jamf-pro/administrator-guide/Restricted_Software.html>) setting, & once happy you can wait for the clients to perform their periodic Management Framework or push a policy that runs the above once per computer on your check-in interval.

## So, there is no step 3? Right?

There is an optional step, as per:

https://twitter.com/hammen/status/1181295216600338432 

With more steps:

https://twitter.com/hammen/status/1181303814726410240 

When ready to release Catalina, you can then revert this via:
    
    
    /usr/sbin/softwareupdate --reset-ignored

## Is that it?

Well, not really.

As mentioned, there are ways that folks can circumvent the [Restricted Software](<https://docs.jamf.com/10.15.0/jamf-pro/administrator-guide/Restricted_Software.html>) setting. (But come to the [MacAdmins Slack](<https://www.macadmins.org>) to ask about that). 

Let alone methods outside of the booted OS, so you might want to look at [setting a firmware password](<https://docs.jamf.com/10.15.0/jamf-pro/administrator-guide/Administering_Open_Firmware_EFI_Passwords.html>) too.
