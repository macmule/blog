---
layout: single
title: "Adobe Shared Device Licensing"
date: 2019-01-30 00:32:26 
header:
  teaser: /assets/images/2018/12/CCDA-1.png
categories:
  - "Tips"
tags:
  - "Adobe"
  - "Adobe Creative Cloud Desktop App"
---

![](/assets/images/2018/12/CCDA-1.png)

[Previously,](<https://macmule.com/2018/10/15/adobe-creative-cloud-2019-the-death-of-creative-cloud-packager-device-licensing/#Device_Licensing>) I have mentioned that Adobe are moving away from Device Pool & Serial Number licensing.

However, at the time we had very little detail on what the new licensing would be.

Well, earlier today Adobe started to release some details. See below for more information & links to Adobes documentation on this new licensing.



<!--more-->

 

# So what changed?

Well at the end of 2018 Adobe announced:
    
    
    **Serial Number End of Life Notification At the end of 2019, we plan to start decommissioning the use of serial numbers.** Once decommissioned, a serial number will not work, and thus the applicable products, applications, and services will no longer work. To continue your use of these products, applications, and services, they must be deployed via the named user deployment method.

Again, I covered the above & some more in [my previous post on this](<https://macmule.com/2018/10/15/adobe-creative-cloud-2019-the-death-of-creative-cloud-packager-device-licensing/>).

# What's the new thing?

Adobe call this "Shared Device Licensing" & depending on your Adobe license you might see mention of this when you login to the [Adobe Admin Console](<https://adminconsole.adobe.com>) for your organisation:

![](/assets/images/2019/01/Bildschirmfoto-2019-01-29-um-11.43.26.png)

# So. we just click migrate right?

Nope!

Please do not click the migrate button just yet!

The issue pertains to the below:

![](https://i1.wp.com/macmule.com/wp-content/uploads/2019/01/Screenshot-2019-01-29-23.46.13.png?fit=687%2C225&ssl=1)<https://helpx.adobe.com/enterprise/kb/migrate-dl-to-sdl.html>

## What license methods are available now?

Well, as per this [Adobe help page](<https://helpx.adobe.com/enterprise/using/licensing.html>), the following is the breakdown of the various licensing methods available during this transition:

![](/assets/images/2019/01/Screenshot-2019-01-29-23.32.25.png)

Let's look the non-legacy license methods.

## Named User Licensing

This is your standard licensing, where the Adobe apps are licensed via an Adobe ID through the Creative Cloud Desktop App.

## Shared Device Licensing

Historically, Device Pool Licensing or Serial Number Licensing might have come under the term of "Shared Device Licensing" as you would license the device once for all user accounts.

With a typical use case being for Labs.

If we then review this [Adobe help page](<https://helpx.adobe.com/enterprise/using/licensing.html>) & expand the "Shared Device Licensing" section we see the below:

![](https://i0.wp.com/macmule.com/wp-content/uploads/2019/01/Screenshot-2019-01-29-23.48.20.png?fit=687%2C481&ssl=1)

## Device License Expiry

So, the above might make it seem that your Device Pool Licensing or Serial Number Licensing will expire:

![](https://i1.wp.com/macmule.com/wp-content/uploads/2019/01/Screenshot-2019-01-29-23.55.29.png?fit=687%2C82&ssl=1)

Well, some folks have also received an email which looks like the below:

![](/assets/images/2019/01/Image-from-iOS-adobe.png)

The last section is the most important here, & one that will allow some to breathe a sigh of relief:

![](https://i0.wp.com/macmule.com/wp-content/uploads/2019/01/Screenshot-2019-01-30-00.00.14.png?fit=687%2C57&ssl=1)

So, if you have Serial Numbers which expire 2021 (for example), you can still use them until then with any CC app which supports Serial Number licensing until they expire (which is CC 2018 & before).

## Migrating to Shared Device Licensing - Admin Console

Before you jump into the migration, there is yet another[ Adobe Help document](<https://helpx.adobe.com/enterprise/using/create-sdl-packages.html>) it's worth reviewing.

Especially the image below, (with the pertinent part pointed out):

![](/assets/images/2019/01/sdl-ftue.png)

So, with this migration folks will need an "identity" to license the apps, every much like the Named User Licensing mentioned above.

This will require licensing using the Creative Cloud Desktop App. So if you are deleting this currently, don't come CC 2019 deployment.

Also, as each user needs an "identity" to license the apps, it may well be worth looking into leveraging [Adobes User Sync Tool.](<https://helpx.adobe.com/uk/enterprise/using/user-sync.html>) Which can create accounts within your Adobe Admin Console from your Active Directory.

There is also mention of a manual method for this within another [Adobe Help document](<https://helpx.adobe.com/enterprise/using/sdl-deployment-guide.html>).

## Migrating to Shared Device Licensing - Devices

Once you have migrated the licenses within the Admin Console & created any accounts etc as per the above, you can then look to license your devices under this new licensing.

However, remember that the transition on the console side & device needs to be completed within 30 days as per:

![](https://i1.wp.com/macmule.com/wp-content/uploads/2019/01/Screenshot-2019-01-29-23.46.13.png?fit=687%2C225&ssl=1)<https://helpx.adobe.com/enterprise/kb/migrate-dl-to-sdl.html>

But, it's not quite as simple as just deploying a new license pkg apparently. 

Below are the steps which Adobe advise, & have been take from this [Adobe Help document](<https://helpx.adobe.com/enterprise/kb/migrate-dl-to-sdl.html>).

![](https://i1.wp.com/macmule.com/wp-content/uploads/2019/01/Screenshot-2019-01-30-00.19.58.png?fit=687%2C421&ssl=1)<https://helpx.adobe.com/enterprise/kb/migrate-dl-to-sdl.html>

So, you need to uninstall the old license before deploying the new.

Well, at [dataJAR](<https://datajar.co.uk>) we have numerous customers for which we deploy the Adobe CC suite to their macOS devices.

Over time some have changed licensing, & we've normally got away with redeploying the new licensing PKG. So I'd like clarity regarding if license removal is actually needed.

# Recommended Reading

Below are the links mentioned above, please read before you do anything.

  * <https://helpx.adobe.com/enterprise/using/licensing.html>
  * <https://helpx.adobe.com/enterprise/kb/migrate-dl-to-sdl.html>
  * <https://helpx.adobe.com/enterprise/using/sdl-deployment-guide.html>
  * <https://helpx.adobe.com/enterprise/using/create-sdl-packages.html>



# Recommended Next Steps

Read the above links & reach out to your Adobe reps.

Plan this migration & complete any user creation pre-reqs in advance.

# Anything else?

![](/assets/images/2019/01/fb0b2527c77639a084af136144dff6eab5d6b53f314198a1fb6283c263e06a31.jpg)
