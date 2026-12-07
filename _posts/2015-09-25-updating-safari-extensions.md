---
layout: single
title: "Updating Safari Extensions"
date: 2015-09-25 22:32:08 
header:
  teaser: /assets/images/2015/09/Extension-300x300.png
categories:
  - "How to"
tags:
  - "Safari Extensions"
  - "Scripting"
---

![Extension](/assets/images/2015/09/Extension-300x300.png)

As blogged [here,](<https://macmule.com/2012/08/01/deploying-installing-safari-toolbars/>) [here](<https://macmule.com/2014/10/15/deploying-installing-safari-extensions-on-safari-6-1-7-2/>) & [here](<https://macmule.com/2012/07/31/enabling-extensions-in-safari-5-x-6-x/>) I've had some fun deploying & [creating Safari Extensions.](<https://macmule.com/2014/05/20/how-to-create-a-custom-safari-extension-bar/>)

Recently I needed to update our deployed Extension Bar & like a daft person I didn't follow [Apple's advised Extension update method](<https://developer.apple.com/library/safari/documentation/Tools/Conceptual/SafariExtensionGuide/UpdatingExtensions/UpdatingExtensions.html>)..

However, past me was not _that_ daft & had [already discovered](<https://macmule.com/2014/10/15/deploying-installing-safari-extensions-on-safari-6-1-7-2/#Updating_The_Extension>) that all that is needed to "update" an existing Extension is to replace it. Which is pretty much what the below script does.

Many thanks to [Peter Bukowinski](<https://macadmins.slack.com/messages/@pmbuko>) & [Erik Berglund](<https://macadmins.slack.com/messages/@erikberglund>) for helping me with this in the #bash channel in the [macadmins Slack](<http://macadmins.org>).

See below for the script



<!--more-->

 

# Overview

This script will search /Users/*/Library/Safari/Extensions/ for an Extension matching the regex specified at $4 & then replace with the Extension specified at $5.

This below is to be run as root & as mentioned, all that is needed is to replace the existing Extension with the new. However this Extension may be suffixed with a number, (this may have been due to my [deployment methods though](<https://macmule.com/2014/10/15/deploying-installing-safari-extensions-on-safari-6-1-7-2/>)).

Below is example output & the script is below that:
    
    
    Script result: Replacing extensions with a name matching: macmule Toolbar with extension located at /private/var/tmp/macmule Toolbar.safariextz...
    /private/var/tmp/macmule Toolbar.safariextz -> /Users/Administrator/Library/Safari/Extensions/macmule Toolbar-2.safariextz
    /private/var/tmp/macmule Toolbar.safariextz -> /Users/Administrator/Library/Safari/Extensions/macmule Toolbar.safariextz
    /private/var/tmp/macmule Toolbar.safariextz -> /Users/btoms/Library/Safari/Extensions/macmule Toolbar.safariextz
    /private/var/tmp/macmule Toolbar.safariextz -> /Users/jdoe/Library/Safari/Extensions/macmule Toolbar-2.safariextz
    /private/var/tmp/macmule Toolbar.safariextz -> /Users/jbloggs/Library/Safari/Extensions/macmule Toolbar.safariextz
    Extensions updated in 4 Home folders...

# The script
