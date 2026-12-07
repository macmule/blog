---
layout: single
title: "iDevice Mail Error: \"Cannot Get Mail. The connection to the server failed\" / \"The operation couldn’t be completed. (DAErrorDomain error 111.)\""
date: 2012-11-09 00:10:34 
header:
  teaser: /assets/images/2021/11/toppng.com-mail-icon-ios-7-512x512-1-300x300.png
categories:
  - "Errors"
tags:
  - "Active Directory"
  - "Exchange 2010"
  - "iDevice"
  - "iPad"
  - "iPhone"
---

[![](/assets/images/2021/11/toppng.com-mail-icon-ios-7-512x512-1-300x300.png)](</assets/images/2021/11/toppng.com-mail-icon-ios-7-512x512-1.png>)

Infrequently we've been seeing the  below error on some iDevices after enrolling into our MDM solution.

> _"Cannot Get Mail. The connection to the server failed"_

Plugging those devices into a computer running iPhone Configuration Utility would reveal the following errors in the logs._  
_

> _"The operation couldn’t be completed. (DAErrorDomain error 111.)"_

Realising we had maybe a more Exchange side issue, we looked at the logs on the Exchange Server we were connecting to.. these logs contained the following errors:



<!--more-->

 

> _"Log Name:       Application_
> 
>  _Source:         MSExchange ActiveSync_
> 
>  _Date:           08/11/2012 17:32:57_
> 
>  _Event ID:       1053_
> 
>  _Task Category: Configuration_
> 
>  _Level:          Error_
> 
>  _Keywords:       Classic_
> 
>  _User:           N/A_
> 
>  _Computer:       exchangerserver.fqdn_
> 
>  _Description:_
> 
> _Exchange ActiveSync doesn't have sufficient permissions to create the "CN=Users Account ,OU=Users Accounts Container,DC=domain,DC=com" container under Active Directory user "Active Directory operation failed on dc.macmule.com. This error is not retriable. Additional information: Access is denied._
> 
> _Active directory response: 00000005: SecErr: DSID-031521D0, problem 4003 (INSUFF_ACCESS_RIGHTS), data 0_
> 
>  _"._
> 
> _Make sure the user has inherited permission granted to domain\Exchange Servers to allow List, Create child, Delete child of object type "msExchangeActiveSyncDevices" and doesn't have any deny permissions that block such operations."_

So this pointed to an issue with the permissions on the Users account within AD. With AD Users & Computers open, we found the account with the issue the double clicked it. Next we select**Security > Advanced.**

We were then presented with the below screen which does not have the option _"Allow inheritable permissions from the parent to propagate to this object and all child objects. Include these with entries explicitly defined here."_ (as circled).

[![](/assets/images/2012/11/ad-inherit.png)](</assets/images/2012/11/ad-inherit.png>)

Ticking this option, then clicking apply to allowed the affected user to receive email on their iDevice after re-enroling. (re-enroling may not be needed, it may just work.. but better to do it clean!).
