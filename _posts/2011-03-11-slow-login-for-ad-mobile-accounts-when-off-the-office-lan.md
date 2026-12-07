---
layout: single
title: "Slow Login For AD Mobile Accounts when off the Office LAN"
date: 2011-03-11 14:05:54 
header:
  teaser: /assets/images/2011/09/DirectoryUtility-300x300.png
categories:
  - "Errors"
tags:
  - "10.4"
  - "10.5"
  - "10.6"
  - "JSS"
  - "OSX"
  - "Scripting"
---

[![](/assets/images/2011/09/DirectoryUtility-300x300.png)](</assets/images/2011/09/DirectoryUtility.png>)

This is an oldie but a goodie..

I've found in various environments that if you've got AD Mobile Accounts setup on a mac that has an Airport Card as is not connected to the Office LAN logins can take upto 10 minutes.

In all of these environments, the AD Domain was not resolvable outside the LAN.

There are three solutions for this:



<!--more-->

 

  1. Allow one of your domain controllers & DNS servers to be accessible across from the cloud.
  2. Have an External DNS entry created for the AD Domain Name.
  3. Turn off the Airport card at logout.



The 2nd option only really works with Domain Names like mycompany.com, as you'll have a website with a DNS name of http://mycompany.com. (Also, if you have this already in place you'll not have the issue). But it's not possible in all circumstances.

The 3rd option is the easiest to test & is the only real option in any environment with strict compliance polices.

We perform the 2nd option by running the below at via the JSS as a policy that's triggered at "logout," is also ran offline & is scoped to all Macs with an Wireless card, steps for creating an extension attribute for this can be found [here.](<http://macmule.com/2011/09/08/need-to-find-out-if-a-mac-has-an-airport-card/> "Need to find out if a Mac has an Airport Card?")

Within Casper we have a Policy that has [all macs that have an wireless card](<http://macmule.com/2011/09/08/need-to-find-out-if-a-mac-has-an-airport-card/> "Need to find out if a Mac has an Airport Card?") & then [this script](<http://macmule.com/2011/09/09/how-to-turn-off-wireless-card/> "How To: Turn off Wireless Card") is ran at logout & is set to be run offline.
