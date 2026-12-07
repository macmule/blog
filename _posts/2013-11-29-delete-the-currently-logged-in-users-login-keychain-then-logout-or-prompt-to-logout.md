---
layout: single
title: "How To: Delete The Currently Logged In Users Login.Keychain & Then Logout Or Prompt To Logout"
date: 2013-11-29 09:12:51 
header:
  teaser: /assets/images/2013/11/Keychain-300x300.png
categories:
  - "How to"
tags:
  - "Scripting"
---

[![](/assets/images/2013/11/Keychain-300x300.png)](</assets/images/2013/11/Keychain.png>)

The below will delete the currently logged in users login.keychain, if the $logoutPrompt is set to Y then it will bring up the standard OSX logout prompt, else it will kill the loginwindow process & force logout.

When the user nexts logs in they will recreate the login.keychain.

We have this a an item in Self Service.



<!--more-->


