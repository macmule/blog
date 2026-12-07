---
layout: single
title: "Project Updates - October 2020"
date: 2020-10-31 16:39:45 
header:
  teaser: /assets/images/2020/10/update-all-the-things.jpg
categories:
  - "Project"
tags:
  - "Jamf Switcher"
  - "jamjar"
  - "Munki Catalog Browser"
  - "notifier"
---

![](/assets/images/2020/10/update-all-the-things.jpg)

Other the past month, all of the [dataJAR](<https://datajar.co.uk>) open source projects have received updates.

See below for details on these updates.



<!--more-->

 

## jamJAR - 2.0

This release primarily contains support for Munki 5.1's shipping Python, as well as [Manual Apple Updates in Munki 5](<https://github.com/munki/munki/wiki/manual-apple-updates-in-Munki-5>).

An example of this can be seen below:

![](/assets/images/2020/10/jamJAR-macosupdates.gif)

More details on the changes found within [jamJAR 2.0](<https://github.com/Jamf-Concepts/jamJAR/>), as well as more workflows utilising [Notifier](<https://github.com/Jamf-Concepts/Notifier/>) can be found within my JNUC 2020 talk: [jamJAR: Three years on.](<https://www.youtube.com/watch?v=JGU48-S-unE>)

For full details on the changes in this release, and to download, please see the below:

<https://github.com/Jamf-Concepts/jamJAR/releases/tag/2.0>

## Jamf Switcher - 1.2

[#4](<https://github.com/jamf/Jamf-Switcher/issues/4>) \- Adds "Find Policy" functionality via CMD + F or Window > Find Policy.  
[#5](<https://github.com/jamf/Jamf-Switcher/issues/5>) \- Adds "Flush Policy" functionality via OPTION+ CMD + F or Window > Flush Policy.  
[#6](<https://github.com/jamf/Jamf-Switcher/issues/6>) \- Adds "Export" functional via CMD + E or Window > Export.  
[#7](<https://github.com/jamf/Jamf-Switcher/issues/7>) \- Adds full screen support.  
[#8](<https://github.com/jamf/Jamf-Switcher/issues/8>) \- Tested on Big Sur with amendments made as needed.

For [#4](<https://github.com/jamf/Jamf-Switcher/issues/4>), [#5](<https://github.com/jamf/Jamf-Switcher/issues/5>), and [#6](<https://github.com/jamf/Jamf-Switcher/issues/6>) these work across any Jamf Pro listed in the main view. So if searching for a sub section then they will be enacted upon our their details will be exported, alone.

[#4](<https://github.com/jamf/Jamf-Switcher/issues/4>) and the [#5](<https://github.com/jamf/Jamf-Switcher/issues/5>) happen via the Jamf Pro API, as such you'll be asked for details which will be stored in your keychain for when those options are ran again.

For full details on the changes in this release, and to download, please see the below:

<https://github.com/jamf/Jamf-Switcher/releases/tag/1.2>

## Munki Catalog Browser - 1.2

[#10](<https://github.com/jamf/Munki-Catalog-Browser/issues/10>) \- Pressing CMD+C when a row is highlighted copies the Munki Name column value for that row.  
[#11](<https://github.com/jamf/Munki-Catalog-Browser/issues/11>) \- Leading spaces no longer present in the CSV output  
[#12](<https://github.com/jamf/Munki-Catalog-Browser/issues/12>) \- CSV output now appended with date and time, for example: `Munki Catalog Browser Export - 2020-10-12-03-40-23.csv`

For full details on the changes in this release, and to download, please see the below:

<https://github.com/jamf/Munki-Catalog-Browser/releases/tag/1.2>

## Notifier - 2.2.3

There have actually been a few releases over the past two months, with the last addressing [#9](<https://github.com/Jamf-Concepts/Notifier/issues/9>):

> `com.apple.notificationcenterui2` has been the bundle ID of Notification Centre up to BS B9.. now it’s `com.apple.notificationcenteru`, which is the same as any macOS before.
> 
> So can revert the changes for this and the issue with the `if #available` API and BS is now moot as not needed for BS checking anymore.

As such, Big Sur b9+ supported.

For full details on the changes in this release, and to download, please see the below:

<https://github.com/Jamf-Concepts/Notifier/releases/tag/2.2.3>

## Other Projects

The below projects are continuously being updated, and worth a mention too:

• **JAMFSoftwareServer.log Messages -** This repo contains a list of messages which can appear in the JAMFSoftwareServer.log, with a note as to what action might be required due to the messages being generated. <https://github.com/dataJAR/JAMFSoftwareServer.log-Messages>

• **Reference Kubernetes Build -** A repository containing reference files to possible review when looking at containerising Jamf Pro. <https://github.com/dataJAR/Reference-Kubernetes-Build>
