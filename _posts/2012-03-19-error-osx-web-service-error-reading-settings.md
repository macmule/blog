---
layout: single
title: "Error: OSX Web Service \"Error Reading Settings\""
date: 2012-03-19 13:13:19 
header:
  teaser: /assets/images/2015/05/osx-server.png
categories:
  - "Errors"
tags:
  - "10.7"
  - "Apache"
  - "OSX Server"
---

[![](/assets/images/2015/05/osx-server.png)](</assets/images/2015/05/osx-server.png>)

After upgrading my servers to 10.7.3, I received the error message "Error Reading Settings" when clicking the "Web Service" in "Server.app".

With the release of 10.7.3 Server you can now perform port redirects via the "Server.app." With that in mind & the fact that I had manually added a redirect as mentioned [here](<http://macmule.com/2011/09/20/how-to-port-redirect-web-traffic-on-lion-server/> "How To: Port Redirect Web Traffic On Lion Server"), i decided to revert my web service back to the default settings & then apply the redirect using "Server.app"

To reset the web service back to default settings i ran the below with Server.app not running:
    
    
    sudo serveradmin command web:command=restoreFactorySettings

I then relaunched "Server.app" clicked web service & we were back in business!
