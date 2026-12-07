---
layout: single
title: "How To: Stop Directory Utility Mounting Home Folder At Login"
date: 2011-07-27 21:43:38 
header:
  teaser: /assets/images/2011/09/DirectoryUtility-300x300.png
categories:
  - "How to"
tags:
  - "10.6"
  - "Active Directory"
  - "OSX"
  - "Scripting"
---

[![](/assets/images/2011/09/DirectoryUtility-300x300.png)](</assets/images/2011/09/DirectoryUtility.png>)

OSX's built-in AD Plugin allows for the automated mounting of home/profile folders. The following can be used to disable this mounting:
    
    
    sudo dsconfigad -useuncpath disable
