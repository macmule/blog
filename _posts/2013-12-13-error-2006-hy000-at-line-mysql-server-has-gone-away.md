---
layout: single
title: "ERROR 2006 (HY000) at line: MySQL server has gone away."
date: 2013-12-13 22:54:02 
header:
  teaser: /assets/images/2018/09/mysql_PNG37.png
categories:
  - "Errors"
tags:
  - "jss database utility"
  - "mysql"
---

[![](/assets/images/2018/09/mysql_PNG37.png)](</assets/images/2018/09/mysql_PNG37.png>)

I've been trying to restore my JSS 8.73 to a test server in preparation to test upgrading to 9.2x, but during the restore i was getting the error "ERROR 2006 (HY000) at line 1692: MySQL server has gone away" as shown below.



<!--more-->

 

[![MYSQL ERROR](/assets/images/2013/12/MYSQL-ERROR.png)](</assets/images/2013/12/MYSQL-ERROR.png>)

A call with JAMF Support & a search of [JAMFNation](<https://jamfnation.jamfsoftware.com/discussion.html?id=4973>) revealed that i'd seen this before & had fixed it.. just hadn't blogged the fix.. well until a few minutes ago!!

The issue was that the MySQL max packet size was set to low for the database changing this to a value greater than the 16MB default from the my.cnf I use as per [this post](<http://macmule.com/2013/12/13/jss-database-utility-change-mysql-settings-greyed-out/> "JSS Database Utility: Change MySQL Settings greyed out"), resolved the issue for me & allowed the restore to complete.
