---
layout: single
title: "How To: Turn off Wireless Card"
date: 2011-09-09 10:07:05 
header:
  teaser: /assets/images/2021/11/GenericBase-3D-croppedmac.png
categories:
  - "How to"
tags:
  - "10.4"
  - "10.5"
  - "10.6"
  - "10.7"
  - "Policy"
  - "Scripting"
---

[![](/assets/images/2021/11/GenericBase-3D-croppedmac.png)](</assets/images/2021/11/GenericBase-3D-croppedmac.png>)

We run the following on all macs with a wireless card as a offline policy via Casper at logout.

This script will:

  1. Enable the wireless service if it's not been enabled.
  2. Clear any set DNS servers & search domains (can be turned off for 10.4, reasoning is that 10.5+ can receive DNS from DHCP)
  3. Turns off the wireless card.



The script itself has been built from a few scripts contained within Caspers Resource Kit & then modified for 10.7+ by myself.
