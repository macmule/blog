---
layout: single
title: "SharePoint Newsfeed iOS App Crashing When Signing In"
date: 2014-01-18 21:47:48 
header:
  teaser: /assets/images/2014/01/5ff19f00-b766-47c1-86a0-db3638446eccimageTypews_icon_large.png
categories:
  - "Errors"
tags:
  - "ios"
  - "Kerberos"
  - "SharePoint 2013"
---

[![5ff19f00-b766-47c1-86a0-db3638446ecc?imageType=ws_icon_large](/assets/images/2014/01/5ff19f00-b766-47c1-86a0-db3638446eccimageTypews_icon_large.png)](</assets/images/2014/01/5ff19f00-b766-47c1-86a0-db3638446eccimageTypews_icon_large.png>)

We recently went live with a SharePoint 2013 project, the projects launch included the [SharePoint NewsFeed iOS App](<https://itunes.apple.com/gb/app/sharepoint-newsfeed/id595847617?mt=8>) too.

However, before go live we noticed an issue where under some circumstances the SharePoint Newsfeed iOS App (1.0-1.2) would crash when trying to sign in.

After a period of troubleshooting, we found that the app only crashed when connecting directly to some of our SharePoint 2013 sites. But those same sites would work fine when connecting externally via our TMG.



<!--more-->

 

We enabled Kerberos on the same troublesome sites to allow for Single Sign On (SSO) for both our Mac & PC clients, it appears that by enabling SSO we inadvertently caused the Newsfeed App to crash (but as the primary site compromised various SharePoint sites, SSO was needed for both Mac & PC - leading to being stuck between a rock  & a hard place).

[Others have had the issue too](<http://social.technet.microsoft.com/Forums/sharepoint/en-US/61a32580-70ae-4ee8-98b6-3707f5d9ffb3/sharepoint-newsfeed-ios-app-crashes-to-home-screen?forum=sharepointgeneral>), & advised various threads advised that SSO did cause the issue.

When connecting externally via TMG, the app would work fine as it would not be presented with a Kerberos authentication request.

To resolve our SharePoint Team created a new URL for the Newsfeed app that was not kerberized, once this was done we pointed the app to that new URL & it worked fine both internally & externally.
