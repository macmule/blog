---
layout: single
title: "How To: Silently Setup VPN on 10.6 &amp; 10.7"
date: 2011-12-22 23:00:54 
header:
  teaser: /assets/images/2021/11/Network-300x300.png
categories:
  - "How to"
tags:
  - "10.6"
  - "10.7"
  - "Scripting"
---

[![](/assets/images/2021/11/Network-300x300.png)](</assets/images/2021/11/Network.png>)

The below is hugely plagarised from a script posted by [Mark Bolwell to the Mac Enterprise list](<http://groups.google.com/group/macenterprise/tree/browse_frm/thread/bbd1f5e11237a4f6/012c41339154b4a3?rnum=1&_done=%2Fgroup%2Fmacenterprise%2Fbrowse_frm%2Fthread%2Fbbd1f5e11237a4f6%2F012c41339154b4a3%3Ftvc%3D1%26#doc_82f72a531007c92b>).

I use a version of the below in my Casper Imaging workflow to configure the a VPN Cisco IPSec network connection. As i run it at Imaging time i've added some logic so it only runs on MacBook models (which you may wish to remove).

The difference for using the below to the other versions i've seems is that this method can be ran "silently" with no GUI interaction. As such it can be leveraged to be used with Self-Service. 



<!--more-->

 

As mentioned in the title, i've tested this & use it on both 10.6 & 10.7 Macs (even though with 10.7 profile manager can set also do this).

I add the VPN icon to my menubar by copying the following file from my Administrator account using FUT's & FEU's from within Casper.
    
    
    ~/Library/Preferences/com.apple.systemuiserver.plist
