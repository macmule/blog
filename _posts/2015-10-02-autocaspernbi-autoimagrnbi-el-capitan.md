---
layout: single
title: "AutoCasperNBI, AutoImagrNBI & El Capitan"
date: 2015-10-02 08:30:15 
header:
  teaser: /assets/images/2015/10/The-Captain.png
categories:
  - "Musing"
tags:
  - "10.11"
  - "AutoCasperNBI"
  - "AutoImagrNBI"
  - "csrutil"
  - "sip"
---

**Update 25/10/15:** The post has been updated with my findings & explains the additions in AutoCasperNBI & AutoImagrNBI where applicable.

![The Captain](/assets/images/2015/10/The-Captain.png)

On Wednesday Apple unleashed the 11th iteration of OS X, El Capitan.

This release has had a number of under the hood changes that have affected [AutoCasperNBI](<https://macmule.com/projects/autocaspernbi/>) & [AutoImagrNBI](<https://macmule.com/projects/autoimagrnbi/>), some like [csrutil have been detailed here](<https://macmule.com/2015/09/21/faffing-about-with-csrutil/>). The two main issues can be found in greater detail below.

Now, don't fret, these changes are not insurmountable. They just mean that neither [AutoCasperNBI](<https://macmule.com/projects/autocaspernbi/>) nor [AutoImagrNBI](<https://macmule.com/projects/autoimagrnbi/>) will have 10.11 releases available for a few weeks.

This should be fine as there's no urgency for 10.11 NBIs as, at the time of writing, all current Macs can boot to 10.10.

# AutoImagrNBI

As [AutoImagrNBI](<https://macmule.com/projects/autoimagrnbi/>) is based off of AutoCasperNBI I have been [making some changes to AutoCasperNBI for 10.11](<https://github.com/macmule/AutoCasperNBI/milestones/1.3>) that will make their way to [AutoImagrNBI](<https://macmule.com/projects/autoimagrnbi/>) in the next release.

Also, in the below where I mention [AutoCasperNBI](<https://macmule.com/projects/autocaspernbi/>) in the below, that can largely be interchanged with [AutoImagrNBI](<https://macmule.com/projects/autoimagrnbi/>)

# System Integrity Protection (SIP)

You're going to hear ALOT about SIP & [csrutil](<https://macmule.com/2015/09/21/faffing-about-with-csrutil/>).

If SIP is unknown to you, crawl out from your rock & [hop over to Derflounder](<https://derflounder.wordpress.com/?s=System+Integrity+Protection>).

I have been seeing if there is a way in AutoCasperNBI that I can pull a list of NetBoot servers via the JSS API & then add them to a Macs whitelist via [csrutil](<https://macmule.com/2015/09/21/faffing-about-with-csrutil/>). Forget the chicken & egg nature of that for now, it's an idea to see if I can reduce some of this new faffing around.

However, 10.11 NBI's created with a pre-release AutoCasperNBI have had SIP enabled.

![Screenshot 2015-09-29 21.03.34](/assets/images/2015/10/Screenshot-2015-09-29-21.03.34-1024x759.png)

BUT, I've seen the same with NBI's created with Apple's System Image Utility.

This issue is [here](<https://github.com/macmule/AutoCasperNBI/issues/63>), tbh this may not be resolvable in a scalable or not hacky way. So this may not be resolved.

## Update

As mentioned above, even NBI's created with Apple's System Image Utility have SIP enabled & adding the automator action "Bless NetBoot Server" does not add the NetBoot servers to the whitelist due to SIP being enabled.

It therefore appears that that action only works in an Install or Recovery environment, I have logged a bug (23251163) to ask for better clarification within the Automator action on this limitation.

# PlatformSupport.plist & NBImageInfo.plist

This is actually the bigger release stopping issue.

I've blogged about the [Enabled/Disabled identifiers in NBImageInfo.plist](<https://macmule.com/2015/05/04/enableddisabled-identifiers-nbimageinfo-plist/>) before.

Well on 10.11 Apple have removed/omitted the "SupportedModelProperties" array from the PlatformSupport.plist found at: /System/Library/CoreServices/PlatformSupport.plist.

Instead there is a mechanism using the SIU private framework that takes a devices boardID such as: Mac-031B6874CF7F642A & spits out the corresponding Model, like: MacPro6,1. (They have been picked at random).

This issue will affect offering NBI's to the correct clients via OS X server & BSDPy, & can be found [here.](<https://github.com/macmule/AutoCasperNBI/issues/61>)

Also, as AutoCasperNBI can create 10.7+ NBI's on 10.9+, with OS's not needing to match.. Utilising that private framework will bust this & I am very keen to keep this functionaility.

I'm thinking about something along the lines of [AutoDMG's Update Profiles](<https://github.com/MagerValp/AutoDMG/wiki/Maintaining-Custom-Update-Profiles>), where AutoCasperNBI holds a NBImageInfo.plist pre-populated with a "SupportedModelProperties" per each 10.11 OS Build.

That's a fair amount of change however & whilst I have logged a bug with Apple about this new behaviour, (22677569). It was closed as a dupe of 22799473, so potentially this behaviour is incorrect.

## Update

10.11's PlatformSupport.plist found at: /System/Library/CoreServices/PlatformSupport.plist only contains "SupportedBoardIDs" & not the "SupportedModelProperties" needed to model filter on NetBoot servers such as BSDPy.

When generating a NBI on 10.11 via SIU a private framework included within 10.11 is called to resolve the "SupportedBoardIDs" to "SupportedModelProperties". However, as AutoCasperNBI & AutoImagrNBI allow for the creation of 10.7+ NBI's on 10.9+ this private framework cannot be used by either AutoCasperNBI & AutoImagrNBI.

Therefore, within AutoCasperNBI's & AutoImagrNBI's /Contents/Resources/ is a folder called "10.11NBImageInfo"

Within which NBImageInfo.plists for each build of 10.11 can be found (these are named per build). Also a NBImageInfo.plist called "Latest.plist"

![Screenshot 2015-10-25 21.42.27](/assets/images/2015/10/Screenshot-2015-10-25-21.42.27-1024x513.png)

If an OS.dmg is selected for a build that does not have an NBImageInfo.plist within AutoCasperNBI or AutoImagrNBI, then AutoCasperNBI or AutoImagrNBI will attempt to download the missing NBImageInfo.plist from here.

![Screenshot 2015-10-25 16.08.00](/assets/images/2015/10/Screenshot-2015-10-25-16.08.00-1024x279.png)

If the build specific NBImageInfo.plist is found, it will be downloaded to the app bundle for use when creating NBI's for that build. However, if the build specific NBImageInfo.plist cannot be found or downloaded due to lack of internet connectivity then the "Latest.plist" will be used & a dialog box like the below will be shown:

![Screenshot 2015-10-25 16.08.21](/assets/images/2015/10/Screenshot-2015-10-25-16.08.21-1024x643.png)

Many thanks for msardes & foigus on the macadmins.org Slack for their help with the above.

## Update to the Update

With 10.11.2 Apple have added the the “SupportedModelProperties” array missing from the PlatformSupport.plist on 10.11-10.11.1.

So I've made appropriate changes to AutoCasperNBI & soon AutoImagrNBI.

# ~~Want to Help?~~

~~PULL REQUESTS ACCEPTED!!~~

~~The latest[commit of AutoCasperNBI](<https://github.com/macmule/AutoCasperNBI>) should contain all of the amendments for 10.11 support so far, please pull & attempt to resolve the above.~~

~~Especially the "PlatformSupport.plist & NBImageInfo.plist" issue, I may well be looking at this in the wrong way & options appreciated.~~

~~Thanks in advance!!~~
