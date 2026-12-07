---
layout: single
title: "Correct AD Users Home Mobile Home Folder Permissions"
date: 2013-02-18 23:21:46 
header:
  teaser: /assets/images/2013/02/Home.png
categories:
  - "How to"
tags:
  - "Active Directory"
  - "permissions"
  - "Scripting"
---

[![Home](/assets/images/2013/02/Home.png)](</assets/images/2013/02/Home.png>)

We image our Macs with a partition for the System data & another for the User data.

That, in turn, allows us to image the Macs preserving the user data.

Except the permissions will be incorrect on the home folders, for our solution to this, see below.



<!--more-->

 

# Solution

The solution is the below linked script.

It will loop through /Users/ & attempts to get the UniqueID (locally then from the domain) for each user account it finds, if a User Account is found then the home folders permissions are propagated correctly. Else the permissions are set to read write for all.

# Script
