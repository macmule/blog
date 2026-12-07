---
layout: single
title: "Apple Business Manager and School Manager Terms Updates"
date: 2020-09-17 14:44:02 
header:
  teaser: /assets/images/2020/09/Screenshot-2020-09-17-at-14.22.28-1024x833.png
categories:
  - "Tips"
tags:
  - "ABM"
  - "Apple"
  - "apple classroom"
  - "ASM"
  - "AxM"
  - "dep"
  - "mdm"
  - "Terms"
---

![](/assets/images/2020/09/Screenshot-2020-09-17-at-14.22.28-1024x833.png)

Apple has issued updated terms to both Apple Business Manager and School Manager.

Not much has changed here from [my prior post](<https://macmule.com/2020/06/16/apple-business-manager-terms-update/>) on these and the [linked post before that](<https://macmule.com/2019/09/20/dep-errors-after-updated-software-license-agreements/>) on the mechanisms at play here and the impact (though there are no outstanding issues this time around).

The impact of not agreeing these terms are:

> In Apple School Manager, Apple Business Manager, and the Device Enrollment Program, you can’t assign new devices to your MDM server, even if you have selected the option to automatically assign new purchases to a specific MDM server.
> 
> https://support.apple.com/en-gb/HT203063

However, Jamf Pro has a new alert is shown if you have an Apple School Manager integration with with Jamf Pro for Classroom data, and as such is worth noting when these new terms are released for Apple School Manager:

![](/assets/images/2020/09/Screenshot-2020-09-17-at-10.42.23-1024x297.png)

Lastly, it appears that accepting the new terms seems to take upto an hour to now sync through, instead of the near immediate change it has been prior.
