---
layout: single
title: "Apple platform deployment - Accessing the latest version when your locale is neither en-ca or en-us"
date: 2023-06-06 09:29:51 
header:
  teaser: /assets/images/2023/06/Screenshot-2023-06-06-at-09.09.15-1-1024x857.png
categories:
  - "Info"
tags:
  - "Apple platform deployment"
---

[![](/assets/images/2023/06/Screenshot-2023-06-06-at-09.09.15-1-1024x857.png)](</assets/images/2023/06/Screenshot-2023-06-06-at-09.09.15-1.png>)

TL;DR - To get the latest version of Apple platform deployment which has been updated as per the above when your locale is neither en-ca or en-us, go to: <https://support.apple.com/en-ca/guide/deployment/welcome/web>

More details on this below.



<!--more-->

 

## Déjà vu

Yep, this was the same issue last year and mentioned in prior post on [Apple platform deployment and locales](<https://macmule.com/2022/11/08/apple-platform-deployment-now-available-in-a-locale-near-you/>).

Essentially whilst Apple platform deployment has been updated, accessing it from a locale other than en-ca or en-us results in a page that whilst it shows as having been updated June 2023, actually has older content.

[![](/assets/images/2023/06/Screenshot-2023-06-06-at-09.09.03-1024x857.png)](</assets/images/2023/06/Screenshot-2023-06-06-at-09.09.03.png>)

## How to check?

To verify, access the "What's New?" section within the "Table of Contents", and when accessing from a browser with a non en-ca or en-us locale.

The below is what greets you when accessing the site with a locale of en-gb, for example:

[![](/assets/images/2023/06/Screenshot-2023-06-06-at-09.09.08-1024x857.png)](</assets/images/2023/06/Screenshot-2023-06-06-at-09.09.08.png>)<https://support.apple.com/en-gb/guide/deployment/dep950aed53e/web>

## Why en-ca and not en-us?

en-us seems to redirect to your browsers locale, you can test this by accessing the following when your locale is neither en-ca or en-us: <https://support.apple.com/en-us/guide/deployment/welcome/web>

The URL should change, redirecting to your locale and the older version of Apple platform deployment.

## When will Apple platform deployment be available in other locales?

There is a 2 week turnaround in updating Apple platform deployment to other locales.

## Feedback

In my prior post, I mentioned that I filed some feedback on this and I've just updated to advise that the issue has returned with the latest updates.
    
    
    FB11718598 (When a locales documentation isn’t available, redirect to en-US)
