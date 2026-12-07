---
layout: single
title: "Submit User Information From AD Into The JSS At Login"
date: 2012-05-16 22:39:49 
header:
  teaser: /assets/images/2012/05/jss-btoms.png
categories:
  - "How to"
tags:
  - "Active Directory"
  - "JSS"
  - "Scripting"
---

**UPDATE:** Since 8.61+ User information can be submitted following the method outlined [here.](<http://macmule.com/2014/05/04/submit-user-information-from-ad-into-the-jss-at-login-v2/>)

[![](/assets/images/2012/05/jss-btoms.png)](</assets/images/2012/05/jss-btoms.png>)

For couple of years now i've ran various flavours of the below script via a login policy on my Mac clients.

The purpose of this script is to first check if the user is a network user, & if so then perform a lookup of their account against AD grabbing information that can then be submitted to the JSS in the relevant fields as per the above.

See below for the script:



<!--more-->

 
    
    
    **NOTE:** This script needs to be customised for YOUR environment for it to work, some fields of data may well be the same.. but it depends on dumb luck & your AD being relatively "standard."
