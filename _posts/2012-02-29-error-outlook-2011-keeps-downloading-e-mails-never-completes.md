---
layout: single
title: "Error: Outlook 2011 keeps downloading e-mails &amp; never completes"
date: 2012-02-29 22:20:40 
header:
  teaser: /assets/images/2012/02/outlook-downloading.jpg
categories:
  - "Errors"
tags:
  - "hqx"
  - "lotus notes"
  - "Microsoft Office"
  - "Outlook 2011"
---

[![](/assets/images/2012/02/outlook-downloading.jpg)](</assets/images/2012/02/outlook-downloading.jpg>)

Last year we migrated our environment from Lotus Notes to Exchange 2010.

As such, we're using Outlook 2011 on our Mac clients.

Some users accounts would just keep downloading.. after much head scratching & hair tearing we found the issue. 



<!--more-->

 

# The issue

It appears that within the folders that were constantly trying to download contained e-mails with [BinHex](<http://www-01.ibm.com/support/docview.wss?uid=swg21097881> "BinHex") attachments, as per the linked document this would be the attachment format that a Mac Lotus client would in some situations send out.

# The solution

To resolve,

  1. Login to OWA as the affected user.
  2. Search across the whole mailbox for .hqx
  3. Download all the attachments if wanted.
  4. Delete the offending e-mails.
  5. Log out of OWA.
  6. Open Outlook 2011 & sync.



Others have verified the issue with me. Strangely when using OWA, Outlook on a PC over MAPI, Outlook on a PC HTTP over RPC or Mail using EWS this problem does not exist.
