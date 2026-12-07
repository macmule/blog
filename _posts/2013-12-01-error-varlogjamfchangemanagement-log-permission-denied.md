---
layout: single
title: "Error: /var/log/jamfChangeManagement.log (Permission denied)"
date: 2013-12-01 23:08:52 
header:
  teaser: /assets/images/2021/11/jssLarge.png
categories:
  - "Errors"
tags:
  - "JSS"
---

[![](/assets/images/2021/11/jssLarge.png)](</assets/images/2021/11/jssLarge.png>)

As mentioned in my [previous post](<http://macmule.com/2013/12/01/error-could-not-connect-to-the-jss-status-503/>), we have a simple cluster setup for our JSS.

However, I've seen and intermittent issue with permissions to /var/log/jamfChangeManagement.log, below are more details as well as a break-fix solution.



<!--more-->

 

# More details

The "cloud" accessible version of our JSS we disable the web app, so if you navigate to it you'll be presented with the below:

[![webdisabled](/assets/images/2013/12/webdisabled1.png)](</assets/images/2013/12/webdisabled1.png>)

To do this you navigate to "Settings" > "General Settings" > "Server Configuration." Select the limited access level, then click "Save."

On occasion, after clicking "Save" I've seen:

[![webdisabled2](/assets/images/2013/12/webdisabled2.png)](</assets/images/2013/12/webdisabled2.png>)

# Break-fix solution

To resolve, I run the below & then try & enable the Limited Access JSS setting again.
    
    
    sudo touch /var/log/jamfChangeManagement.log
    sudo chmod 777 /var/log/jamfChangeManagement.log
