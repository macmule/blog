---
layout: single
title: "Adobe Creative Cloud 2019, the death of Creative Cloud Packager, Serial Numbers & Device Pool Licensing"
date: 2018-10-15 22:24:05 
header:
  teaser: /assets/images/2018/10/ccp-rip.png
categories:
  - "Musing"
tags:
  - "Adobe"
---

![](/assets/images/2018/10/ccp-rip.png) Earlier today at Adobe's annual [Adobe Max Creativity Conference](<https://max.adobe.com>), Adobe announced [Adobe Creative Cloud 2019.](<https://news.adobe.com/press-release/creative-cloud/adobe-announces-next-generation-creative-cloud-max-2018>) Whilst that announcement will not surprise many an admin, there are some other changes that will impact us. Details on these can be found below. 

# Creative Cloud 2019

[MacRumors](<https://www.macrumors.com/2018/10/15/adobe-fall-creative-cloud-updates-max/>) has a decent little writeup listing some of the app changes & updates included within Creative Cloud 2019. https://twitter.com/MacRumors/status/1051820242953850881 

# Death of Creative Cloud Packager

Love it or loathe it, Creative Cloud Packager (CCP) has been around since [mid-2013,](<http://blogs.adobe.com/deployment/2013/06/creative-cloud-packager-1-1-a-big-week-for-cc-team-enterprise-customers.html>) & has been a helpful tool for us Admins to create PKG's for the various Creative Cloud releases. Around mid 2016, [Adobe published a KB](<https://helpx.adobe.com/enterprise/package/help/ccp-automation.html>) on automating CCP using some specially crafted XML. Soon after, both [mosen](<https://github.com/mosen/ccp-recipes/commit/b030c95d49238535dce98d96580f42d4994d4b15>) & [tvsutton](<https://github.com/timsutton/adobe-ccp-automation/commit/277fd458bb1cd9a3403c4254af013cc4756f425b>) started to experiment in leveraging this automation. This later became the [adobe-ccp-recipes](<https://github.com/autopkg/adobe-ccp-recipes>) repo, of which I am happy to have [contributed to](<https://github.com/autopkg/adobe-ccp-recipes/commits?author=macmule>). However.... https://twitter.com/foigus/status/1051891516287975424 This new kb, [Apps not available in Creative Cloud Packager | CC 2019](<https://helpx.adobe.com/enterprise/kb/apps-not-available-in-ccp.html>), details that: 
    
    
    You cannot use Creative Cloud Packager to create packages that include CC 2019 apps or later. This means that when creating a package, the Creative Cloud Packager **Applications and Updates** screen will **not** display CC 2019 apps

However, there is a solution: 
    
    
    To create packages for CC 2019 apps, go to the **Packages** tab in the [Admin Console](<https://adminconsole.adobe.com/enterprise>). For help on creating packages, see [Package apps in the Admin Console](<https://helpx.adobe.com/enterprise/using/package-apps-admin-console.html>). For more information, see the [Packaging user guide](<https://helpx.adobe.com/enterprise/package/user-guide.html>).

But, if you have a Teams license, you might not see the above option due to: 
    
    
    We are transitioning to a **redesigned** **Admin Console**. However, if you currently have the following Admin Console experience, you cannot use CCP or the Admin Console to package CC 2019 apps and deploy these for your end users

After reaching out to Adobe, all accounts on the "old" Admin Console will be transitioned by end of Jan 2019. If you're not sure which console you have, see [this kb.](<https://helpx.adobe.com/creative-cloud/help/manage-teams-membership.html>), with the "old" console on the left & the "new" console on the right. So, if you're on the "old" console.. wait until Jan or maybe Adobe Support can create the PKG's for you as per the form from the [Apps not available in Creative Cloud Packager | CC 2019](<https://helpx.adobe.com/enterprise/kb/apps-not-available-in-ccp.html>) kb: 
    
    
    If, for some reason, you are unable to deploy the Creative Cloud desktop app to your end-user computers, [contact Adobe support](<https://helpx.adobe.com/contact.html>) for a package that includes CC 2019 apps.

I didn't have [much luck](<https://gist.githubusercontent.com/macmule/9cc9d6cf0d311b846ee1a2cb3e45a04d/raw/018dde691a8a86b5113cf2607f1d363099d31300/gistfile1.txt>) there, however. 

# Device Licensing

Earlier this year, there was an Adobe Webinar on [Adobe updating it's licensing technology](<https://www.adobeeventsonline.com/enterprise/2018/Update/invite.html>). The main news from that was: 
    
    
    **_Serial Number End of Life Notification_**
    **At the end of 2019, we plan to start decommissioning the use of serial numbers.** Once decommissioned, a serial number will not work, and thus the applicable products, applications, and services will no longer work. To continue your use of these products, applications, and services, they must be deployed via the named user deployment method.

If you are an Education customer, then you might also have had [device licenses.](<https://helpx.adobe.com/enterprise/using/manage-device-licenses.html>) [This kb](<https://helpx.adobe.com/enterprise/using/manage-device-licenses.html>) incorrectly states "Creative Cloud 2017 is the last version of Creative Cloud available on device licenses.", as device licenses gave worked throughout CC 2018. However, it appears that they no longer work for CC 2019. Reaching out to [Adobe Support](<https://gist.githubusercontent.com/macmule/9cc9d6cf0d311b846ee1a2cb3e45a04d/raw/018dde691a8a86b5113cf2607f1d363099d31300/gistfile1.txt>), I received the response: 
    
    
    You can use 2018 version in that sign in not required. 2019 is only available in named user license.
