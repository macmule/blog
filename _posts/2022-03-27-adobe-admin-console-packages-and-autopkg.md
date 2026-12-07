---
layout: single
title: "Adobe Admin Console Packages and AutoPkg"
date: 2022-03-27 21:38:32 
header:
  teaser: /assets/images/2021/10/AdobeCreativeCloudDesktopApp-300x300.png
categories:
  - "How to"
tags:
  - "Adobe"
  - "AutoPKG"
---

[![](/assets/images/2021/10/AdobeCreativeCloudDesktopApp-300x300.png)](</assets/images/2021/10/AdobeCreativeCloudDesktopApp.png>)

For several years I've been involved in methods to deal with Adobe Creative Cloud packages via [AutoPkg](<https://github.com/autopkg/autopkg>).

Well, due to changes to the packages contents I've created yet another method (which is hopefully the last one).

Details on this method can be found below, as well as a history of the various methods employed over the years.



<!--more-->

 

# New method?

Say hello to: [Adobe Admin Console Packages](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%20Admin%20Console%20Packages#readme>)

The [ReadMe](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%20Admin%20Console%20Packages#readme>) is purposefully verbose, but the change was needed due to mostly:

  1. Since 2021, more and more of the [Adobe Admin Console](<https://helpx.adobe.com/enterprise/using/admin-console.html>) generated packages have had signed/encrypted payloads. Meaning that they cannot be parsed to check the payload as per normal packages are with [AutoPkg.](<https://github.com/autopkg/autopkg>)
  2. Numerous titles available via the [Adobe Admin Console](<https://helpx.adobe.com/enterprise/using/admin-console.html>) are not on an annual release cadence, so having a repo updated annually was making less sense.
  3. I wanted to create a very verbose processor that will allow folks to easily build their own recipes.



So, with the changes above the [AdobeAdminConsolePackagesPkgInfoCreator](<https://github.com/autopkg/dataJAR-recipes/blob/master/Adobe%20Admin%20Console%20Packages/AdobeAdminConsolePackagesPkgInfoCreator.py>) processor, utilises the file: [AdobeAutoPkgApplicationData.json](<https://github.com/autopkg/dataJAR-recipes/blob/master/Adobe%20Admin%20Console%20Packages/AdobeAutoPkgApplicationData.json>) to generate the needed metadata.

Hopefully, the file: [AdobeAutoPkgApplicationData.json](<https://github.com/autopkg/dataJAR-recipes/blob/master/Adobe%20Admin%20Console%20Packages/AdobeAutoPkgApplicationData.json>) file can just be extended as needed and the [AdobeAdminConsolePackagesPkgInfoCreator](<https://github.com/autopkg/dataJAR-recipes/blob/master/Adobe%20Admin%20Console%20Packages/AdobeAdminConsolePackagesPkgInfoCreator.py>) processor will keep working as needed.

If you are looking for .munki recipes, then the recipes in [Adobe Admin Console Packages](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%20Admin%20Console%20Packages#readme>) might be all you need.

Other than the installs array, these included recipes auto-populate the below items. With values from either the [AdobeAutoPkgApplicationData.json](<https://github.com/autopkg/dataJAR-recipes/blob/master/Adobe%20Admin%20Console%20Packages/AdobeAutoPkgApplicationData.json>) and the PKG's `optionXML.xml` and `Application.json` files

• blocking_applications  
• description  
• display_name  
• installer_type  
• minimum_os_version

If you don't want the above to be set as mentioned, then you'll need to create your own .munki recipes.

Similarly, if you need .jamf recipes etc you'll need to create them.

For more details on how the above items are generated, and more details on the processors etc please see the [ReadMe](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%20Admin%20Console%20Packages#readme>).

## A Brief History

Creative Cloud Packager (CCP) was released around [mid-2013,](<http://blogs.adobe.com/deployment/2013/06/creative-cloud-packager-1-1-a-big-week-for-cc-team-enterprise-customers.html>) & three years later in 2016 [Adobe published a KB](<https://helpx.adobe.com/enterprise/package/help/ccp-automation.html>) on automating CCP using some specially crafted XML.

Soon after, both [mosen](<https://github.com/mosen/ccp-recipes/commit/b030c95d49238535dce98d96580f42d4994d4b15>) & [tvsutton](<https://github.com/timsutton/adobe-ccp-automation/commit/277fd458bb1cd9a3403c4254af013cc4756f425b>) started to experiment in leveraging this automation. This later became the [adobe-ccp-recipes](<https://github.com/autopkg/adobe-ccp-recipes>) repo, of which I am happy to have [contributed to](<https://github.com/autopkg/adobe-ccp-recipes/commits?author=macmule>).

Another three years passed, and in 2019 Adobe killed off CCP for the [Adobe Admin Console](<https://helpx.adobe.com/enterprise/using/admin-console.html>).

https://twitter.com/foigus/status/1051891516287975424 

So in 2019, at [dataJAR](<https://datajar.co.uk>) we created [Adobe CC 2019 recipes](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%20CC%202019>), these were based on the [adobe-ccp-recipes](<https://github.com/autopkg/adobe-ccp-recipes>) but rejigged to deal with locally downloaded pkg's.

In 2020, [2020 recipes](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%202020>) were created and in 2021 (you guessed it), [2021 recipes](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%202021>) were created.

There were two major differences between the 2019, 2020 and 2021 iterations actually came about in 2021 as the a number of the [Adobe Admin Console](<https://helpx.adobe.com/enterprise/using/admin-console.html>) generated packages have had signed/encrypted payloads. Meaning that they cannot be parsed to check the payload as per normal packages are with [AutoPkg.](<https://github.com/autopkg/autopkg>)

In 2021, the [Adobe Substance 3D collection](<https://www.adobe.com/uk/products/substance3d/3d-augmented-reality.html?sdid=JM4FW9YM&mv=search&gclid=CjwKCAjwloCSBhAeEiwA3hVo_VjWdKHMjL_vqzjBwo-tgcRdtrsHSW-1DN-ZaywGNPjGWRaKcl7kXhoCsnoQAvD_BwE>) was added. This added another 4 titles that could be downloaded from the [Adobe Admin Console](<https://helpx.adobe.com/enterprise/using/admin-console.html>) that were not a part of the [Adobe Creative Cloud](<https://www.adobe.com/uk/creativecloud.html>) annual release cadence (alongside Acrobat, Dimension, Premiere Rush and XD).

Adobe also added [Apple Silicon support](<https://www.macworld.com/article/348062/adobe-expands-creative-cloud-m1-support-claims-over-80-better-performance-than-intel.html>) to Adobe 2021 mid 2021.

Towards the end of 2021, around the time of [Adobe MAX 2021](<https://news.adobe.com/news/news-details/2021/Adobe-MAX-2021-Unleashing-Creativity-for-All-with-the-Next-Generation-of-Creative-Cloud/default.aspx>). Adobe released the 2022 iteration of the suite, and come February 2022 Adobe started to offer universal installers for titles via the [Adobe Admin Console](<https://helpx.adobe.com/enterprise/using/admin-console.html>). Which included the 2021, 2022 and other non-annual titles.

So, a fair few changes since mid 2021 to March 2022.

Following the pattern of the [Adobe CC 2019 recipes](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%20CC%202019>), [Adobe 2020 recipes](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%202020>) & [Adobe 2021 recipes](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%202021>), I started to look at creating some 2022 recipes. But instead set upon the [Adobe Admin Console Packages](<https://github.com/autopkg/dataJAR-recipes/tree/master/Adobe%20Admin%20Console%20Packages#readme>), in the hope that they are the can be extended as needed and not needing annual iterations.

Hope they help!

# Creative Cloud Support Policy

In an aside the the above, Adobe announced their [Creative Cloud Support Policy](<https://helpx.adobe.com/uk/support/programs/cc-support-policy.html>). Why is this important?

Well, there are now some releases which can receive: Long Term Supported Version (LTS).

These are only available to some Adobe subscriptions, but you'll be notified of their release via the [Adobe Creative Cloud Product emails I've blogged about prior](<https://macmule.com/2021/10/06/signing-up-to-adobe-creative-cloud-product-update-emails/>).

So, if you don't get the LTS releases due to your Adobe subscription what's the option? Well, update the latest. For clarity this will mean moving from Adobe Photoshop 2021 to Adobe Photoshop 2022 asap.

As the LTS releases seem to be for the N-1 of a title, so Adobe Photoshop 2021.
