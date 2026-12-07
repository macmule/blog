---
layout: single
title: "AirWatch Self Service Portal Not Showing All Enrolled Devices For A User"
date: 2014-05-23 23:58:46 
header:
  teaser: /assets/images/2014/05/SELFSERVICE2-1024x855.png
categories:
  - "Errors"
tags:
  - "Airwatch"
---

![](/assets/images/2014/05/SELFSERVICE2-1024x855.png)

We use AirWatch as our Mobile Device Management platform, & recently we launched the "Self Service Portal" to our user base.

However, we hit an issue where only a few devices were available within the "Self Service Portal".

Below is what we found, and how we resolved this issue.



<!--more-->

 

# Cause and effect

This issue coincided with restructuring our AirWatch SaaS instance, after which we noticed that devices could only be seen that we enrolled into the new organisation group.

But we only had 20 devices in this new structure, with 500 enrolled on the old. So those that were on the old structure would see the below when logging into the "Self Service Portal."

[![](/assets/images/2014/05/SELFSERVICE22-1024x587.png)](</assets/images/2014/05/SELFSERVICE22.png>)

# The resolution

After a couple of weeks of troubleshooting, which verified that we had all setup correctly, AirWatch support pointed us to a simple solution.

AirWatch uses a strict hierarchical system throughout, you can apply things a level to all enclosed organisation group's. But not to same level or sibling organisation group's. Our users accounts were being brought into the AirWatch console via the "AirWatch Cloud Connector" at the root organisation group, so there was no issue there.

The issue was that, even though we had an "AirWatch Cloud Connector" at the root organisation group that had "Self Service Portal" enabled as well as "Directory Service", we changed our "Simplified Enrolment" to point from one child  organisation group to another of the same level.

So when logging into the "Self Service Portal" via the URL: **https:// <yourAirWatchConsoleURL>/MyDevice**, it would prompt for an email address (replace yourAirWatchConsoleURL with your Console URL):

[![SELFSERVICE](/assets/images/2014/05/SELFSERVICE-1024x484.png)](</assets/images/2014/05/SELFSERVICE.png>)

With "Simplified Enrolment" enabled, (which I thought was only applicable during enrolment), the same organisation group auto discovery process is used by the "Self Service Portal."

Therefore when re-setting up "Simplified Enrolment"onto this new structure, anyone authenticating to the "Self Service Portal" were then being taken to view all devices for the account logging in at the new structure 's organisation group, which as it was a sibling to the old structure would then not show their devices.

The solution is to get the Group ID of your root organisation group  then change the "Self Service Portal" URL used before to: **https:// <yourAirWatchConsoleURL>/MyDevice?=<groupID> **(replacing yourAirWatchConsoleURL & groupID accordingly).

The "Self Service Portal" should load, but instead of asking for the users email address, it will ask for their Username & Password.

[![SELFSERVICE3](/assets/images/2014/05/SELFSERVICE31-1024x509.png)](</assets/images/2014/05/SELFSERVICE31.png>)

Users logging in will then be able to see all their devices from the root organisation group down, which for use meant those devices that are on both the old & new structure.
