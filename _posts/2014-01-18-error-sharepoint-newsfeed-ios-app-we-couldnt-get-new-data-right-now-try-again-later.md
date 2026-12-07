---
layout: single
title: "SharePoint Newsfeed iOS App \"We couldn't get new data right now, try again later.\""
date: 2014-01-18 22:25:05 
header:
  teaser: /assets/images/2014/01/5ff19f00-b766-47c1-86a0-db3638446eccimageTypews_icon_large.png
categories:
  - "Errors"
tags:
  - "ios"
  - "SharePoint 2013"
---

![5ff19f00-b766-47c1-86a0-db3638446ecc?imageType=ws_icon_large](/assets/images/2014/01/5ff19f00-b766-47c1-86a0-db3638446eccimageTypews_icon_large.png)

Shortly after we resolved the an issue where the [SharePoint Newsfeed iOS App was crashing](<http://macmule.com/2014/01/18/ios-sharepoint-newsfeed-app-crashing-when-signing-in/> "iOS: SharePoint Newsfeed App Crashing When Signing In"), we found an issue where some people's NewsFeed apps were getting the error  "We couldn't get new data right now, try again later."

There are actually 2 solutions to this error, the 2nd is below & more than a little bit of hair pulling was involved!



<!--more-->

 

The 1st solution is to make sure that in the username field, you prefix the username with the domain, like;

  * 


If that still doesn't work, then please proceed!!

Shown below on the is the app with an issue...

[![Newsfeed_Broken_1](/assets/images/2014/01/Newsfeed_Broken_1-576x1024.png)](</assets/images/2014/01/Newsfeed_Broken_1.png>)

Shown below is the app working:

![Newsfeed_Fixed_1](/assets/images/2014/01/Newsfeed_Fixed_1-576x1024.png)

The setting that is causing the issue is actually present in both of the the above images, if you missed it i'll give you a hint;

[![Newsfeed_Fixed_2](/assets/images/2014/01/Newsfeed_Fixed_2.png)](</assets/images/2014/01/Newsfeed_Fixed_2.png>)

![Newsfeed_Broken_2](/assets/images/2014/01/Newsfeed_Broken_2.png)

As you can see above, the issue was caused by those iOS devices that had the issue having their Clock set to 12-Hour time & not 24-Hour time. This also showed on the logs on SharePoint as the problematic devices were requesting data from 01/01/1970.
