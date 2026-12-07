---
layout: single
title: "Deploying &amp; Installing Safari Toolbars"
date: 2012-08-01 23:29:49 
header:
  teaser: /assets/images/2015/09/Safari-extension-e1447527487287.png
categories:
  - "How to"
tags:
  - "Safari"
  - "Safari Extensions"
  - "Scripting"
---

![Safari-extension](/assets/images/2015/09/Safari-extension-e1447527487287.png)
    
    
    **NOTE:** With Safari 6.1x & 7.2x the method to deploy Safari extensions has changed, please see the new method [here.](<https://macmule.com/2014/10/15/deploying-installing-safari-extensions-on-safari-6-1-7-2/>)

I was asked sometime ago to deploy my companies bookmarks to Safari on all our managed Macs.

I went through a lot of pain trying to add a folder to the Bookmarks bar with my companies website & preserve the users bookmarks. But, Benjamin Bailey on the Mac Enterprise list mentioned Safari Extensions.. & I soon had a branded toolbar to deploy!  


# How to deploy?

  1. Well first of all package & deploy your toolbar extension to ~/Library/Safari/Extensions/.
  2. Then enable Safari Extension using the below.
  3. We then run the below via a launch agent so it's installed at every login (if missing).



I'm sure the below can be tweaked for non-toolbar extensions too.

# The Script
