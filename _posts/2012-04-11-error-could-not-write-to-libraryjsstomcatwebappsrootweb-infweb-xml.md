---
layout: single
title: "Error: Could not write to /Library/JSS/Tomcat/webapps/ROOT/WEB-INF/web.xml"
date: 2012-04-11 11:59:35 
header:
  teaser: /assets/images/2021/11/JSS.png
categories:
  - "Errors"
tags:
  - "JSS"
  - "OSX Server"
---

[![](/assets/images/2021/11/JSS.png)](</assets/images/2021/11/JSS.png>)

When trying to setup a clustered DMZ server as a computer only JSS I received the below error:
    
    
    Could not write to /Library/JSS/Tomcat/webapps/ROOT/WEB-INF/web.xml

To resolve I needed to enable change management in the JSS. But as the JSS did not have write permission to /var/logs/ I couldn't enable change management.

So I changed the log location & enabled change management. I could then enable the JSS instance as computer management only version.
