---
layout: single
title: "How To: Script Generating a Kerberos Ticket Granting Ticket (TGT) during an Active Directory user's initial login"
date: 2011-07-27 21:33:08 
header:
  teaser: /assets/images/2011/07/TicketViewer-300x300.png
categories:
  - "How to"
tags:
  - "10.6"
  - "OSX"
  - "Scripting"
---

[![](/assets/images/2011/07/TicketViewer-300x300.png)](</assets/images/2011/07/TicketViewer.png>)

I had this issue with a drive mapping app i create not mapping drives at initial login for AD accounts (this app will be discussed in another post shortly).

The [Apple KB](<http://support.apple.com/kb/HT4100>) with the same title as this post advises how to fix, but if you wish to script it do the following:
    
    
    W**ARNING:** TEST, TEST, TEST THIS. ADDING AN EXTRA CHARACTER CAN LEAD TO YOUR MAC BEING STUCK IN A LOGIN LOOP. THE BELOW SHOULD BE ENTERED ON 2 LINES
