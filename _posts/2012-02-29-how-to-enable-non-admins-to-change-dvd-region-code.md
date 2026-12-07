---
layout: single
title: "How to: Enable non-admins to change DVD region code"
date: 2012-02-29 23:19:07 
header:
  teaser: /assets/images/2021/11/DVD-300x300.png
categories:
  - "How to"
tags:
  - "Scripting"
---

[![](/assets/images/2021/11/DVD-300x300.png)](</assets/images/2021/11/DVD.png>)

I had an issue where a user wished to change DVD region on their mac. Not being an Admin they were not able to change it themselves from what was initially set.

I use the script from the Casper Resource kit titled "unlockRegionCodeSetting.sh" as part of my First run script. This sets the DVD region to the region of the 1st entered DVD. So this didn't resolve the issue of letting a non-admin change the DVD region code themselves.

The blog post [here](<http://themacadmin.com/?p=136> "here"), explains the situation & what is required. The below script will merely perform what is mentioned in the bottom section of that post. Therefore allowing non-admins to change region code if they are prompted too.



<!--more-->


