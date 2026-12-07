---
layout: single
title: "How To: Enable Virtual Hosts on Lion Server"
date: 2011-09-20 22:40:56 
header:
  teaser: /assets/images/2015/05/osx-server.png
categories:
  - "How to"
tags:
  - "10.7"
  - "Apache"
  - "OSX"
---

**UPDATE:** The below can now be completed using 'Server.app' & as such i'd not advise you perform redirects this way. If you have performed the redirects as directed below, you may have an error which has a resolution mentioned [here](<http://macmule.com/2012/03/19/error-osx-web-service-error-reading-settings/> "Error: OSX Web Service “Error Reading Settings”").

[![](/assets/images/2015/05/osx-server.png)](</assets/images/2015/05/osx-server.png>)

With the move to Lion Server, Apple stripped moved administering the Web service from the new Server.app.

This over-simplification has caused me some head scratching as many of the options I'd become familiar with had been replaced with little more than an On/Off switch.

But don't fret! It turns out that these options still exist, it's just you need to hunt for them.

Virtual hosts are best explained in the opening paragraph [here](<http://httpd.apache.org/docs/1.3/vhosts/>). To enable this on Lion Server do the following



<!--more-->

 

  1. In Terminal type: sudo nano /private/etc/apache2/httpd.conf
  2. Uncomment out (remove the # at the start) of the line that reads: Include /private/etc/apache2/extra/httpd-vhosts.conf
  3. Press "CTRL + X"
  4. Press "Y"
  5. Press Enter
  6. Restart the Web service from with Server .app (flick the switch).
  7. ...errr that's it.



To actually use Virtual Hosts, you'll need to modify /private/etc/apache2/extra/httpd-vhosts.conf. Further information on how to edit this file can be found [here.](<http://httpd.apache.org/docs/2.2/vhosts/>)
