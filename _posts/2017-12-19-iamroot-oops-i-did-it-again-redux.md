---
layout: single
title: "#iamroot - Oops!... I Did It Again / redux"
date: 2017-12-19 09:24:07 
header:
  teaser: /assets/images/2017/12/slack-imgs.com_.gif
categories:
  - "Vulnerability"
tags:
  - "iamroot"
  - "macOS High Sierra"
---

![](/assets/images/2017/12/slack-imgs.com_.gif) This post is a redux of the [#iamroot](<https://macmule.com/tag/iamroot/>) vulnerability. The vulnerability was fully patched in 10.13.2, so there is nothing new here. Secondly, this is also another excuse to post a dancing Groot gif. 

# So, what happened?

Well, when Apple released the [original version of 2017-001,](<https://macmule.com/2017/11/30/imaroot-its-fixed-somethings-broken-fixed-that-now-too/#Fix_Attempt_1>) this update could be applied to 10.13.1 & up. This [original version of 2017-001](<https://macmule.com/2017/11/30/imaroot-its-fixed-somethings-broken-fixed-that-now-too/#Fix_Attempt_1>) also changed the build number of 10.13.1 to 17B1002. 

# Yes, yes. What happened?

The second release of [2017-001](<https://macmule.com/2017/11/30/imaroot-its-fixed-somethings-broken-fixed-that-now-too/#Fix_Attempt_2>) is where an issue crept in. This update, when applied to 10.13.1 changed the build number to 17B1003, BUT this update was also being offered & applied to 10.13.0 clients. 

# So, what's the problem?

The issue is that when a 10.13.0 Mac is patched, then updated to 10.13.1 the patch is reverted (as it's not included within the 10.13.1 update). Therefore You'll need to apply [2017-001](<https://macmule.com/2017/11/30/imaroot-its-fixed-somethings-broken-fixed-that-now-too/#Fix_Attempt_2>) all over again once at 10.13.1. 

# Ohh...

Yep! Thankfully 10.13.2 contains the fix from within [2017-001](<https://macmule.com/2017/11/30/imaroot-its-fixed-somethings-broken-fixed-that-now-too/#Fix_Attempt_2>) so this is all you need & hopefully everyone whom is on 10.13 is now on 10.13.2.
