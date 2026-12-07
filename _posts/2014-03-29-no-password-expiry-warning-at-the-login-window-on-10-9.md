---
layout: single
title: "No Password Expiry Warning At The Login Window On 10.9"
date: 2014-03-29 21:13:11 
header:
  teaser: /assets/images/2014/03/10.8-Password-Expiration.png
categories:
  - "Errors"
tags:
  - "10.9"
---

**UPDATE:** My fork of ADPassMon has now been merged with main & many changes have been made, for more information follow this [link.](<https://macmule.com/projects/adpassmon/>)

[![10.8 Password Expiration](/assets/images/2014/03/10.8-Password-Expiration.png)](</assets/images/2014/03/10.8-Password-Expiration.png>)

Over the past few Mac OS revisions, you've been able to alert users to impending password expiry. Shown above is this on 10.8.

Below are details on how I set the above, and the issue with Mavericks



<!--more-->

 

# Setting this up

This was set by using the following command, or converted to MCX:
    
    
    sudo defaults write /Library/Preferences/com.apple.loginwindow PasswordExpirationDays 10

# The issue

Sadly, this no longer seems to work in 10.9. I've a bug logged with Apple (ID: 15339885) since 29/10/13 & as of yet this issue is still outstanding.

The change password box still appears on the day of expiry, but sadly doesn't stop users from not able to login if their account expires over a weekend.

[![10.9 Reset Password Prompt](/assets/images/2014/03/10.9-Reset-Password-Prompt.png)](</assets/images/2014/03/10.9-Reset-Password-Prompt.png>)

Others are finding [the same](<https://discussions.apple.com/message/23869036#23869036>), & i'd also agree with the advice given in that thread by Apple Support to look at: [ADPassMon](<https://macmule.com/projects/adpassmon/>).
