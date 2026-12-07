---
layout: single
title: "KDIHTTPBackingStore: :readBytes _readBytes() attempt 1 returned 0xe00002c2 (-536870206)"
date: 2014-01-07 22:15:55 
header:
  teaser: /assets/images/2015/04/NetBoot-e1430747651408.png
categories:
  - "Errors"
tags:
  - "NetBoot"
  - "OSX Server"
---

[![](/assets/images/2015/04/NetBoot-e1430747651408.png)](</assets/images/2015/04/NetBoot-e1430747651408.png>)

We had an issue where our Macs stopped NetBooting, they would attempt to NetBoot but forever stay at the spinning gear.

On Verbose booting the Macs we saw multiple errors like the below;



<!--more-->

 

# The error
    
    
    KDIHTTPBackingStore: :readBytes _readBytes() attempt 1 returned 0xe00002c2 (-536870206)
    KDIHTTPBackingStore: :readBytes _readBytes() attempt 2 returned 0xe00002c2 (-536870206)
    KDIHTTPBackingStore: :readBytes _readBytes() attempt 3 returned 0xe00002c2 (-536870206)
    KDIHTTPBackingStore: :readBytes _readBytes() attempt 4 returned 0xe00002c2 (-536870206)
    KDIHTTPBackingStore: :readBytes _readBytes() attempt 5 returned 0xe00002c2 (-536870206)

# The issue

These NetBoot were being served over HTTP, & due to change in the way that [JSS v9 allows you to override the default distribution point](<https://jamfnation.jamfsoftware.com/featureRequest.html?id=1804>) I tried to secure this HTTP site by locking it down to a group.

Once I made the change, I attempted a NetBoot & found this issue.

Removing the group lockdown meant that the NetBoot proceeded as normal, to test I also added a redirect to HTTPS using our internal CA cert & this failed too.
