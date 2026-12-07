---
layout: single
title: "Microsoft Office For Mac Changes & Versioning Shenanigans"
date: 2018-09-24 22:09:30 
header:
  teaser: /assets/images/2015/12/Microsoft-Office-2016-for-Mac_thumb800.jpg
categories:
  - "Musing"
tags:
  - "Microsoft Office"
---

![](/assets/images/2015/12/Microsoft-Office-2016-for-Mac_thumb800.jpg)

Today, not only was [Mojave released](<https://www.apple.com/uk/macos/mojave/>) but Microsoft released [Microsoft Office 2019 for Mac](<https://www.microsoft.com/en-us/microsoft-365/blog/2018/09/24/office-2019-is-now-available-for-windows-and-mac/>) (sort of).

Below, I will try to explain the qualifier above & some other bits & bobs.



<!--more-->

 

# Versioning

So, let's dive right in:

  * Office 2016 is on 16.16.x
  * Office 2019 starts at 16.17.x
  * Office 365 can be both 16.16.x & 16.17.x



# Operating System Requirements

Microsoft have also announced an n-2 support policy, as per the article [here.](<https://support.office.com/en-gb/article/microsoft-changes-os-requirements-for-office-2019-for-mac-and-office-365-for-mac-16b8414f-08ec-4b24-8c91-10a918f649f8?ui=en-US&rs=en-GB&ad=GB>)

And as such:

  * Office 2016 supports 10.10+, (but for [Mojave a 16.6.2+ update](<https://support.office.com/en-us/article/microsoft-office-support-for-macos-10-14-mojave-3593253c-95dc-4522-a8f7-8fb4fd16aff3>) is required).
  * Office 2019 supports 10.12+ (as per [this previously mentioned article](<https://support.office.com/en-gb/article/microsoft-changes-os-requirements-for-office-2019-for-mac-and-office-365-for-mac-16b8414f-08ec-4b24-8c91-10a918f649f8?ui=en-US&rs=en-GB&ad=GB>)).



Office 365? Well, see above.

# Volume License Serialiser

As [blogged before](<https://macmule.com/2015/12/11/microsoft-office-2016-for-mac-serialisation-changes/>), Microsoft bundle a Volume License Serialiser with Office Suite media downloaded from the [Volume Licensing Service Center](<https://www.microsoft.com/Licensing/servicecenter/default.aspx>).

For 2016, there have been 2 versions of the Volume License Serialiser:

  * v1: 32-bit serialiser, has to be installed after Office.
  * v2: 64-bit serialiser, can be installed before or after installing Office 2016.


    
    
    **NOTE:** The above will only serialise Office 2016

Within the [Volume Licensing Service Center](<https://www.microsoft.com/Licensing/servicecenter/default.aspx>) today, you should see the below:

![](/assets/images/2018/09/VL2019.png)

This includes:

  * v3: 64-bit serialiser, can be installed before or after installing Office 2019.


    
    
    **NOTE:** The above will only serialise Office 2019

And, just to make things clear. All 3 serialisers write out the same file: /Library/Preferences/com.microsoft.office.licensingv2.plist

# Wait, what?

So, the below is an attempt to explain the above.

 | Office 2016 (16.16.x)| Office 2019 (16.17.x)| Office 365  
---|---|---|---  
macOS 10.10 - 10.11| Yes| No| Office 2016 apps (16.16.x)  
macOS 10.12+| Yes*| Yes| Office 2016 apps (16.16.x) / Office 2019 apps (16.17.x)**  
Volume License Serialiser 1-2| Yes| No| N/A  
Volume License Serialiser 3| No| Yes| N/A  
  
_*[Mojave  support requires a 16.6.2+ update](<https://support.office.com/en-us/article/microsoft-office-support-for-macos-10-14-mojave-3593253c-95dc-4522-a8f7-8fb4fd16aff3>)_

_**As per:  [https://support.office.com/en-gb/article/upgrade-your-macos-to-access-new-office-365-for-mac-features-f6efc6b6-90f8-4e69-82dd-d0de32a111aa?ui=en-US&rs=en-GB&ad=GB](<https://support.office.com/en-gb/article/upgrade-your-macos-to-access-new-office-365-for-mac-features-f6efc6b6-90f8-4e69-82dd-d0de32a111aa?ui=en-US&rs=en-GB&ad=GB>)_

_As part of the upcoming September 2018 update, Office 365 for Mac users on macOS 10.12 or later will receive an update from the Office 2016 for Mac client to Office 2019 for Mac in order to maintain access to new feature releases and updates. Office 365 customers remaining on older macOS versions with Office 2016 for Mac will receive mainstream support, but not new Office 365 features._

# tl;dr

macOS 10.10-10.11 deploy 16.16.x

macOS 10.12+ deploy 16.17.x

After which, if wanting to volume license you'll need to apply the correct Volume License Serialiser.

# AutoPkg

If you're using AutoPkg, (& if not, why not?), please also read this post from [Anthony Reimer.](<https://maclabs.jazzace.ca/2018/09/16/office-autopkg-recipes.html>)

# Patch

If you're using Jamf's patch, double check your definitions as there are a number of discussions on these changes on Jamf Nation:

  * <https://www.jamf.com/jamf-nation/feature-requests/5415/office-365-patching#responseChild24237>
  * <https://www.jamf.com/jamf-nation/discussions/26775/ms-changed-version-numbering-for-2016#responseChild172878>
