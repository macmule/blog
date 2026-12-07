---
layout: single
title: "Disabling Safari 5.1.x's &amp; 6.x's Pop-Up Blocker From Terminal"
date: 2012-07-31 23:20:44 
header:
  teaser: /assets/images/2010/09/image-015.png
categories:
  - "How to"
tags:
  - "Safari"
  - "Scripting"
---

[![](/assets/images/2010/09/image-015.png)](</assets/images/2010/09/image-015.png>)

Way back in [2010 I posted a little note on disabling Safari’s Pop-Up Blocker From Terminal](<http://macmule.com/2010/09/25/disabling-safaris-pop-up-blocker-from-terminal/>)..

Well it looks like with Safari 5.1.x & 6.x things have changed, the below should now perform the same:
    
    
    defaults write com.apple.Safari  com.apple.Safari.ContentPageGroupIdentifier.WebKit2JavaScriptCanOpenWindowsAutomatically -bool true

Via MCX:

> **Display Name:** Safari 5.1+ Disable Pop-Up Blocker  
> **Application Domain:** com.apple.Safari  
> **Key Name:** com.apple.Safari.ContentPageGroupIdentifier.WebKit2JavaScriptCanOpenWindowsAutomatically  
> **Key Type:** boolean  
> **Key Value:** true
