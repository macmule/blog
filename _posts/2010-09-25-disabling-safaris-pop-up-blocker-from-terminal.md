---
layout: single
title: "Disabling Safari's 5.0.x's Pop-Up Blocker From Terminal"
date: 2010-09-25 23:14:24 
header:
  teaser: /assets/images/2010/09/image-015-300x300.png
categories:
  - "How to"
tags:
  - "Safari"
  - "Scripting"
---

**UPDATE:** For Safari 5.1.+ see <http://macmule.com/2012/07/31/disabling-safari-5-1-xs-6-xs-pop-up-blocker-from-terminal-2/>

![image-015](/assets/images/2010/09/image-015-300x300.png)

To disable Safari's Pop-Up blocker for the currently logged in user, run the following:
    
    
    defaults write com.apple.Safari WebKitJavaScriptCanOpenWindowsAutomatically -bool true

Via MCX:

> **Display Name:** Safari 5.0.x Disable Pop-Up Blocker  
> **Application Domain:** com.apple.Safari  
> **Key Name:** WebKitJavaScriptCanOpenWindowsAutomatically  
> **Key Type:** boolean  
> **Key Value:** true
