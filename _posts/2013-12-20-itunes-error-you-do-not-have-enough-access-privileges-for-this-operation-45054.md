---
layout: single
title: "iTunes Error: \"You do not have enough access privileges for this operation.\" (-45054)."
date: 2013-12-20 23:10:14 
header:
  teaser: /assets/images/2013/12/Screen-Shot-2013-12-20-at-22.41.08-1.png
categories:
  - "Errors"
tags:
  - "iTunes"
  - "Scripting"
---

[![](/assets/images/2013/12/Screen-Shot-2013-12-20-at-22.41.08-1.png)](</assets/images/2013/12/Screen-Shot-2013-12-20-at-22.41.08-1.png>)

[![](/assets/images/2013/12/Screen-Shot-2013-12-20-at-22.41.12-1.png)](</assets/images/2013/12/Screen-Shot-2013-12-20-at-22.41.12-1.png>)

After migrating to a new Mac I was getting the errors above when launching iTunes.

Below is why I was seeing these errors, and how I resolved.



<!--more-->

 

# The issue

A quick Google later & it appears you can get this error when there is no Shared folder in /Users/ as iTunes requires this folder to write some hidden files to.

This issue came about as the Mac I had moved to I had thin provisioned but had partitioned the HD into Macintosh HD & Users HD then used FSTAB to mount Users HD in /Users as per [this post.](<http://macmule.com/2012/07/31/how-to-use-fstab-within-a-casper-imaging-workflow/> "How To: Use fstab within a Casper Imaging workflow") By following that method the /Users/Shared folder is not created.

# The solution

I have now added the below to my post imaging first run script in Casper.
