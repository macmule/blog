---
layout: single
title: "Apple Business Manager Terms Update"
date: 2020-06-16 19:01:59 
header:
  teaser: /assets/images/2020/06/Screenshot-2020-06-16-18.48.02-997x1024.png
categories:
  - "Tips"
tags:
  - "ABM"
  - "ASM"
  - "AxM"
  - "Terms"
---

![](/assets/images/2020/06/Screenshot-2020-06-16-18.48.02-997x1024.png)

As forewarned in the above email sent to Apple Business Manager administrator accounts on June 2nd, Apple has started to roll out the updated the Terms for Apple Business Manager.

An Administrator account will be prompted to agree these updated Terms when next logging into Apple Business Manager, & until then your MDM will not sync any devices purchased after the Terms were updated.

If you have Jamf Pro, you'll need to look for the below in you logs this time:
    
    
    [ntInstanceSyncCommService] - DeviceEnrollmentProgramException[responseCode=403, responseBody='T_C_NOT_SIGNED', message='An error occurred during oauth token refresh']

The above log message has also been added to [dataJAR's JAMFSoftwareServer.log Messages repo,](<https://github.com/dataJAR/JAMFSoftwareServer.log-Messages/blob/master/README.md>) & we're scraping Jamf Pro logs to alert customers.

But you should also receive a notification too:

![](/assets/images/2020/06/Screenshot-2020-06-16-19.19.01-1-1024x377.png)

For more details on these Terms updates & your MDM, please see [my previous post on this.](<https://macmule.com/2019/09/20/dep-errors-after-updated-software-license-agreements/>)
