---
layout: single
title: "How To: Allow All Users To Add Or Remove Printers"
date: 2011-07-27 21:23:26 
header:
  teaser: /assets/images/2011/07/PrintScanPref-300x300.png
categories:
  - "How to"
tags:
  - "10.5"
  - "10.6"
  - "OSX"
  - "Scripting"
---

[![](/assets/images/2011/07/PrintScanPref-300x300.png)](</assets/images/2011/07/PrintScanPref.png>)

Apples KB article on [this](<http://support.apple.com/kb/HT3511>), gives examples on how to add a network group or mobile account user to the lpadmin group.

If you simply wish each mac account to be a member of the lpadmin group, run the following:
    
    
    sudo dseditgroup -o edit -n /Local/Default -a everyone -t group lpadmin
