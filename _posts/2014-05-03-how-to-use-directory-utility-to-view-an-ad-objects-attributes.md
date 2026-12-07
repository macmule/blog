---
layout: single
title: "Using Directory Utility To View An AD Objects Attributes"
date: 2014-05-03 23:58:14 
header:
  teaser: /assets/images/2011/09/DirectoryUtility-300x300.png
categories:
  - "How to"
tags:
  - "AD"
  - "dscl"
---

[![](/assets/images/2011/09/DirectoryUtility-300x300.png)](</assets/images/2011/09/DirectoryUtility.png>)

A number of my scripts leverage attributes found within an objects Active Directory record. I used to reach to either [decl](<https://developer.apple.com/library/Mac/documentation/Darwin/Reference/ManPages/man1/dscl.1.html>) or [Apache Directory Studio as per this article on JAMFNation](<https://jamfnation.jamfsoftware.com/article.html?id=224>) in order to view this information when investigating my scripts.

However, since 10.7 (I think), I have more often found myself using [Directory Utility](<http://en.wikipedia.org/wiki/Directory_Utility>) to perform this task. the below is a quick run through on how to use it for this task.



<!--more-->

 

You'll need to run the below on a Mac bound to an AD Domain. Directory Access needs the then be launched either via the Accounts prefpane in System Preferences or the app bundle in /System/Library/CoreServices/.

Once opened, click "Directory Editor"

[![Screen Shot 2014-05-03 at 21.48.08](/assets/images/2014/05/Screen-Shot-2014-05-03-at-21.48.08-1024x810.png)](</assets/images/2014/05/Screen-Shot-2014-05-03-at-21.48.08.png>)

Once opened, change the node drop down to your AD Domain.

[![](/assets/images/2014/05/Screen-Shot-2014-05-03-at-21.48.491-1024x992.png)](</assets/images/2014/05/Screen-Shot-2014-05-03-at-21.48.491.png>)

In the search field, you will be able to enter an objects details & then search for it on the domain. Once you find the object you have been searching for select it. You will now be able to see the objects attributes.

[![Screen Shot 2014-05-03 at 21.50.07](/assets/images/2014/05/Screen-Shot-2014-05-03-at-21.50.07-1024x992.png)](</assets/images/2014/05/Screen-Shot-2014-05-03-at-21.50.07.png>)

Once you've found the attribute you are looking for, selecting it will show it's value in the lower pane.

[![Screen Shot 2014-05-03 at 21.55.25](/assets/images/2014/05/Screen-Shot-2014-05-03-at-21.55.251-1024x992.png)](</assets/images/2014/05/Screen-Shot-2014-05-03-at-21.55.251.png>)

Above I have selected the UniqueID attribute of an AD User object, to get this attribute via dscl you can try something like that below.

Replace "Domain Node Name" with the node name in the node drop down, & username with the username of the user you would like to test with.
    
    
    dscl '<Domain Node Name>' -read /Users/<username> | grep "UniqueID:"
