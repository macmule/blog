---
layout: single
title: "Deploying Microsoft Office from the Mac App Store"
date: 2019-01-26 21:54:33 
header:
  teaser: https://i2.wp.com/macmule.com/wp-content/uploads/2019/01/Screenshot-2019-01-26-16.06.03.png?fit=687%2C549&amp;ssl=1
categories:
  - "Tips"
tags:
  - "Microsoft Office"
  - "VPP"
---

![](https://i2.wp.com/macmule.com/wp-content/uploads/2019/01/Screenshot-2019-01-26-16.06.03.png?fit=687%2C549&ssl=1)

When macOS Mojave's Mac App Stores new look was unveiled during WWDC 2018 it was also announced that Microsoft would be bringing the [Office suite to the Mac App Store.](<https://appleinsider.com/articles/18/06/04/mac-app-store-getting-ios-treatment-office-365-bbedit-lightroom-cc-and-more>)

Well, earlier this week the [announcement was fulfilled.](<https://appleinsider.com/articles/19/01/24/fulfilling-a-wwdc-promise-microsoft-office-365-arrives-on-the-mac-app-store>)

See below for some information on how this might affect us admins as well as some things to consider.



<!--more-->

 

# Microsoft KB

Microsoft have supplied a KB for use admins centred around deployment, which is available [here.](<https://docs.microsoft.com/en-us/deployoffice/mac/deploy-mac-app-store>)

The following has mostly come from the above, just expanded upon a little further.

# So, I can now just deploy Microsoft Office from the Mac App Store?

Well, no.. or maybe.. erm, it's not quite that simple.

There are a few things to be mindful of beforehand.

## Version

Office 365 is the version of the Office suite which is available via the Mac App Store.

If you see the versioning section in my [previous post on Microsoft Office,](<https://macmule.com/2018/09/24/microsoft-office-for-mac-changes-versioning-shenanigans/#Versioning>) I mention the version 16.17+ being for both 2019 & O365. This is still correct but see below for a difference.

## Licensing

Whilst these Mac App Store apps are the same version as the "2019" suite, the Mac App Store Office Apps cannot be volume license as per:

> No. Perpetual licenses, including Office 2019 and Office 2016, are not supported with Office apps available from the Mac App Store. The [Volume License (VL) Serializer](<https://docs.microsoft.com/en-us/deployoffice/mac/volume-license-serializer>) is not compatible with these apps. Attempts to use a perpetual license with Mac App Store apps will cause the apps to enter [reduced functionality mode](<https://go.microsoft.com/fwlink/?linkid=2060861>).
> 
> [https://docs.microsoft.com/en-us/deployoffice/mac/deploy-mac-app-store](<https://docs.microsoft.com/en-us/deployoffice/mac/deploy-mac-app-store#can-i-use-apps-from-the-mac-app-store-with-my-volume-license>)  
> 

## Operating System Support  


Again, in my previous post I mention which [versions of the Office Suite support which versions of macOS](<https://macmule.com/2018/09/24/microsoft-office-for-mac-changes-versioning-shenanigans/#Operating_System_Requirements>).

And [above](<https://macmule.com/2019/01/26/deploying-microsoft-office-from-the-mac-app-store/?preview_id=2922&preview_nonce=ede2d022ad&preview=true#Version>) I mentioned that, we're looking at the current O365 version of the Office Suite.

So, it should make sense that the O365 apps available on the App Store support 10.12+ & up.

If you support older OS's, (why?), then these are not for you.

# Deployment

Ok, so you've reviewed the above & still wish to go through with your deployment. Below are some more things to bear in mind.

## VPP

As we're talking about apps available on the Mac App Store, you'll need an MDM/EMM to deploy these apps via VPP.

Another item to mention here is that VPP cannot do "Suites", so instead of deploying the Office 365 Suite you'll need to deployment the component apps one-by-one.

## Migrating to the Mac App Store Office Apps

If you are already deploying O365 & wish to move to deploying the Apps via VPP, I'm afraid it's not as simple as deploying the VPP apps on top.

Microsoft do mention this in a [section of their KB](<https://docs.microsoft.com/en-us/deployoffice/mac/deploy-mac-app-store#can-i-convert-an-existing-cdn-based-office-installation-to-mac-app-store>), which I've quoted below:

> There is no automated process for performing a CDN to Mac App Store conversion. Depending on your EMM's capabilities, you may be able to orchestrate the process through a script. The high-level steps for each Mac are as follows:  
> 1\. Close all Office apps  
> 2\. Remove the Office apps from the /Applications folder  
> 3\. Remove the Office entries from the keychain  
> 4\. Remove the Office package registrations (`pkgutil --forget`)  
> 5\. Trigger the MDM server to install the Office apps (such as `jamf recon`)
> 
> <https://docs.microsoft.com/en-us/deployoffice/mac/deploy-mac-app-store#can-i-convert-an-existing-cdn-based-office-installation-to-mac-app-store>

The majority of the above is simple enough, but step 3 refers to items on the User Keychain. 

Paul Bowden[ has a script which can be used for this](<https://github.com/pbowden-msft/NukeOffKeychain>), but depending on if a deployment is multi-user etc this might become a little complex. Especially if you're looking to logout then perform the steps 2-5 above.

At [dataJAR,](<https://datajar.co.uk/>) I've tasked Darren with looking into this & if an elegant workflow is found he'll post it on [his blog.](<https://dazwallace.wordpress.com>)

## Detection

If you're not sure how the Office Apps installed on your devices were installed, Microsoft do note the following:

> • Open Finder, and navigate to the Applications folder  
> • Locate the Office app (such as Microsoft Outlook.app), control-click, and choose **Show Package Contents**  
>  • Navigate into the **Contents**  folder  
> • If a folder named `_MASReceipt` is present, the app was downloaded from the Mac App Store
> 
> <https://docs.microsoft.com/en-us/deployoffice/mac/deploy-mac-app-store#how-can-i-tell-if-an-office-app-was-downloaded-from-the-mac-app-store>

## Reduced Functionality Mode

A valid O365 subscription is needed to be able to edit documents in Word, Excel & PowerPoint, or to send emails within Outlook.

This is important as you might deploy the O365 apps to a Mac, but those apps might not be activated via a valid subscription.

This might be due to the O365 apps not being activated by that user. 

Or the VPP apps have been deployed to a Mac with a Volume License or a Volume License has been deployed post VPP app install.

Microsoft has [another article](<https://support.office.com/en-gb/article/microsoft-office-activation-and-the-mac-app-store-a699bd24-a8f1-4f40-9d19-9b6b6034ec51?ui=en-US&rs=en-GB&ad=GB>) on this, & you have two options if the above is the issue. Which depends on the end goal license:

  1. O365: Completely remove the Office Apps & keychain etc, [as per these steps](<https://docs.microsoft.com/en-us/deployoffice/mac/deploy-mac-app-store#can-i-convert-an-existing-cdn-based-office-installation-to-mac-app-store>), then reinstall from the Mac App Store & activate via a valid O365 license.
  2. 2019: Completely remove the Office Apps installed from the Mac App Store, & re-install the "CDN" versions, [as per these steps.](<https://support.office.com/en-gb/article/microsoft-office-activation-and-the-mac-app-store-a699bd24-a8f1-4f40-9d19-9b6b6034ec51?ui=en-US&rs=en-GB&ad=GB>)



# So, what to do?

Well, at [dataJAR,](<https://datajar.co.uk/>) we are going to leverage VPP for all new O365 deployments.

For those we've historically deployed O365 apps from the "CDN" media, as [the migration steps seem a bit of a faff](<https://docs.microsoft.com/en-us/deployoffice/mac/deploy-mac-app-store#can-i-convert-an-existing-cdn-based-office-installation-to-mac-app-store>) & the end-user is getting the same versions, we'll leave them as they are.

We'll then review this if the migration steps become simpler.
