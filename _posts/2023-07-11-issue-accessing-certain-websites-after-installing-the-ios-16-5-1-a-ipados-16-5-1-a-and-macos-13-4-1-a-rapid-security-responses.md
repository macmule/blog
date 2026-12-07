---
layout: single
title: "Issue accessing certain websites after installing the iOS 16.5.1 (a), iPadOS 16.5.1 (a), and macOS 13.4.1 (a) Rapid Security Responses"
date: 2023-07-11 21:21:04 
header:
  teaser: /assets/images/2023/07/Screenshot-2023-07-11-at-20.21.03-972x1024.png
categories:
  - "Errors"
tags:
  - "Rapid Security Response"
  - "Ventura"
---

[![](/assets/images/2023/07/Screenshot-2023-07-11-at-20.21.03-972x1024.png)](</assets/images/2023/07/Screenshot-2023-07-11-at-20.21.03.png>)

Yesterday, [Apple released Rapid Security Responses (RSR's)](<https://support.apple.com/en-gb/HT201224>) for [iOS 16.5.1, iPadOS 16.5.1,](<https://support.apple.com/en-us/HT213823>) and [macOS 13.4.1](<https://support.apple.com/en-us/HT213825>).

However, not long after it's released people started to see issues accessing certain websites via Safari.

In response to this, [Apple posted the above shown KB.](<https://support.apple.com/en-us/HT213827>) This KB advises Rapid Security Responses iOS 16.5.1 (b), iPadOS 16.5.1 (b), and macOS 13.4.1 (b) will be available soon to address this issue, and how to remove the RSR's.

See below for some more details on the issue affecting the [iOS 16.5.1, iPadOS 16.5.1,](<https://support.apple.com/en-us/HT213823>) and [macOS 13.4.1](<https://support.apple.com/en-us/HT213825>) RSR's, how to remove and detect.



<!--more-->

 

## What's the issue?

![This image has an empty alt attribute; its file name is Screenshot-2023-07-11-at-20.08.56-1-1024x926.png](/assets/images/2023/07/Screenshot-2023-07-11-at-20.08.56-1-1024x926.png)

After applying the (a) Rapid Security Responses for[ iOS 16.5.1, iPadOS 16.5.1,](<https://support.apple.com/en-us/HT213823>) and [macOS 13.4.1](<https://support.apple.com/en-us/HT213825>), people started to see issues like the above when accessing Facebook, Instagram, WhatsApp, Zoom, and other websites via Safari.

## Removal

Apple has detailed in both the original [iOS 16.5.1, iPadOS 16.5.1,](<https://support.apple.com/en-us/HT213823>) and [macOS 13.4.1](<https://support.apple.com/en-us/HT213825>) KB's and the follow up [If you applied Rapid Security Response iOS 16.5.1 (a), iPadOS 16.5.1 (a), or macOS Ventura 13.4.1 (a)](<https://support.apple.com/en-us/HT213827>), how to remove the RSR.

This boils down to manual removal (as is the way with all RSR's), and the steps to remove as per the below:

> > _iPhone or iPad: Open Settings > About > iOS Version, then tap "Remove Security Response." Tap Remove to confirm._
>> 
>> Mac: Choose the Apple menu  > About this Mac, then click More Information. Under macOS, click the Info (i) button next to the version number. Click Remove and Restart, then click to confirm.
> 
> <https://support.apple.com/en-us/HT213825>

## Detection using Jamf Pro

[![](/assets/images/2023/07/Screenshot-2023-07-11-at-20.54.20-1024x955.png)](</assets/images/2023/07/Screenshot-2023-07-11-at-20.54.20.png>)

Starting with [Jamf Pro 10.46.0](<https://learn.jamf.com/bundle/jamf-pro-release-notes-10.46.0/page/New_Features_and_Enhancements.html#ariaid-title2>), Jamf added supported for reporting on RSR versions via the declarative device management status channel and can be located under the Operating System of a device record.

As such, you can search within your Jamf Pro instance for devices with the RSR and advise accordingly.

## Detecting RSR releases locally on macOS

In the talk that is the subject of [my prior post](<https://macmule.com/2023/07/10/macad-uk-2023-whats-new-in-macos-ventura-for-mac-admins/>), I detailed a method to get the RSR release details of macOS locally.

Well, starting with macOS Ventura the _sw_vers_ binary has been updated with a new flag, named: ProductVersionExtra

The below is taken from the _sw_vers_ man page and details this new flag:

> _The ProductVersionExtra property defines the Rapid Security Response version, if one is installed on the operating system (for example, "(a)" or "(b)").  _

What this omits, is that when there is no RSR installed the ProductVersionExtra then returns nothing.

Anyways, this can be employed to check to see if a macOS device is running an RSR.
