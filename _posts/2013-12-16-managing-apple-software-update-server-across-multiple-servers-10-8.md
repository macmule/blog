---
layout: single
title: "Managing Apple Software Update Server Across Multiple Servers 10.8+"
date: 2013-12-16 21:26:48 
header:
  teaser: https://i2.wp.com/macmule.com/wp-content/uploads/2015/11/SoftwareUpdate.png?w=256&amp;ssl=1
categories:
  - "How to"
tags:
  - "10.8"
  - "10.9"
  - "OSX Server"
  - "Software Update"
---

![](https://i2.wp.com/macmule.com/wp-content/uploads/2015/11/SoftwareUpdate.png?w=256&ssl=1)

Way back in 2011 I wrote the post: [Managing Apple Software Update Server Across Multiple Servers 10.5/10.6/10.7](<http://macmule.com/2011/08/23/managing-apple-software-update-server-across-mulitple-servers-10-5-10-6-10-7/> "Managing Apple Software Update Server Across Multiple Servers 10.5/10.6/10.7"). This itself was based off of an Apple KB article that seems to have disappeared, but the method outlined in the post above is alive & well, just needs some tweaking for 10.8+.



<!--more-->

 

# Changes?

This is due to that with Server.app 2.+ Apple have started to move Servers config files into /Library/Server.

## Ok, so now what?

Therefore, to point an ASUS  to an internal ASUS (also known as cascading).. follow the below;
    
    
    # Backup the original swupd.plist
    sudo cp /Library/Server/Software\ Update/Config/swupd.plist /Library/Server/Software\ Update/Config/swupd.plist.bak
    
    # Change the MetaIndexURL to point to your own SUS (replace swupdate.example.com with your SUS's FQDN).
    sudo /usr/libexec/PlistBuddy -c 'set metaIndexURL http://swupdate.example.com:8088/catalogs.sucatalog' /Library/Server/Software\ Update/Config/swupd/swupd.plist
