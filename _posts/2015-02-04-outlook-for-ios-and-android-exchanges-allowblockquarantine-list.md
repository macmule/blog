---
layout: single
title: "Outlook for iOS and Android & Exchanges Allow/Block/Quarantine List"
date: 2015-02-04 23:39:57 
header:
  teaser: /assets/images/2015/02/Screen-Shot-2015-02-04-at-22.00.08-300x276.png
categories:
  - "How to"
tags:
  - "Airwatch"
  - "Android"
  - "Exhange"
  - "ios"
  - "Outlook"
  - "PowerShell"
---

[![Screen Shot 2015-02-04 at 22.00.08](/assets/images/2015/02/Screen-Shot-2015-02-04-at-22.00.08-300x276.png)](</assets/images/2015/02/Screen-Shot-2015-02-04-at-22.00.08.png>)

On January 29th, Microsoft released [Outlook for iOS](<https://itunes.apple.com/gb/app/microsoft-outlook/id951937596?mt=8>) and [Android](<https://play.google.com/store/apps/details?id=com.microsoft.office.outlook&hl=en>).

This release has caused somewhat of a stir due to some reported security issues with the app which existed before it's [rebranding](<http://www.theverge.com/2014/4/24/5645684/accompli-is-a-powerhouse-email-app-for-iphone-for-outlook-users>) from "Accompli"

I'll be honest, I found a number of the posts on this app to be somewhat alarmist, but a post with the somewhat alarmist title: [Warning – Microsofts Outlook app for iOS breaks your company security](<http://blog.winkelmeyer.com/2015/01/warning-microsofts-outlook-app-for-ios-breaks-your-company-security/>) raised a point that caused me some concern.

This point was: "Shared Exchange ActiveSync ID and device type"

This post will explain why the concern, my findings & how to block "Outlook for iOS and Android" via [Exchanges Allow/Block/Quarantine List](<http://blogs.technet.com/b/exchange/archive/2010/11/15/3411539.aspx>).



<!--more-->

 

# Exchanges Allow/Block/Quarantine List

Since Exchange 2010 (& into O365), Exchange has supported an Allow/Block/Quarantine list (READ: ABQ), this allows you to choose what devices connect to your exchange as you can by default block all devices & manually allow.

We automate this process via PowerShell commands which are triggered when a device is enrolled in our MDM ([Airwatch](<http://www.air-watch.com>)) & our MDM advises that the device is compliant. That for us means:

  * The device is enrolled on our MDM,
  * The device is not jailbroken or rooted
  * The device has a device passcode enforced.



Once a device passes the above, our MDM will run a command like the below on all of our Exchange endpoints to allow the device:
    
    
    Set-CASMailbox -Identity: "EmailAlias" -ActiveSyncAllowedDeviceIDs: "<DeviceID_1>"

If a device becomes non-compliant, is unenrolled or a user account is disabled in AD the following is run to block the device:
    
    
    Set-CASMailbox -Identity: "EmailAlias" -ActiveSyncBlockedDeviceIDs: "<DeviceID_1>"

What I really like about the ABQ is that it's user specific, so a device that is allowed for a user in your environment is not then allowed for all. If another user wishes to access their email on the device, they need to enrol the device as themselves. This then blocks the device on the user it was enrolled under before.

For an example of this, look at the AD attributes msExchMobileAllowedDeviceIDs & msExchMobileBlockedDeviceIDs on a user account with an ABQ. Below is an example showing my account with the multitude of allowed & blocked devices.

[![deviceIDs](/assets/images/2015/02/deviceIDs-1024x470.png)](</assets/images/2015/02/deviceIDs.png>)

# Quarantined Devices

If someone enters our Exchange details on a ActiveSync client that is not enrolled into our MDM, the device is automatically put onto the  list, & on the device they will receive an email like the below:

[![Unknown](/assets/images/2015/02/Unknown-576x1024.png)](</assets/images/2015/02/Unknown.png>)

If you login to you [Exchange Control Panel](<http://www.exchangeinbox.com/article.aspx?i=145>), (READ: ECP), & navigate to "Phone" you should see a list of any Quarantined devices.

You can manually allow devices in ECP to grant access, the end result is the same as the allow PowerShell command given above, the device is now allowed for the user that requested access to their email.

# [![ECP](/assets/images/2015/02/ECP-1024x728.png)](</assets/images/2015/02/ECP.png>)

# The Device ID

The Device ID is the value that is written to the users msExchMobileAllowedDeviceIDs & msExchMobileBlockedDeviceIDs AD attributes & is used to identify devices by Exchange. As such, this ID should be different per client that connects to your Exchange via ActiveSync.

Via iOS it is, & below is an example of that from the quarantine email shown above:

[![device ID](/assets/images/2015/02/device-ID-300x143.png)](</assets/images/2015/02/device-ID.png>)

Below are the quarantine emails from a 5c (1st) & 6Plus (2nd) connected to the same Exchange account:

Both devices are running "Outlook for iOS" & both have returned the same Device ID.

[![5c](/assets/images/2015/02/5c-577x1024.png)](</assets/images/2015/02/5c.png>)

[![6+](/assets/images/2015/02/6--576x1024.png)](</assets/images/2015/02/6-.png>)

Ideally as 2 devices are quarantined, we should see 2 devices the ECP's quarantined devices list. However, as mentioned before, Exchange uses the Device ID with the ABQ to reference the device & as such the device is only shown once:

[![Screen Shot 2015-02-03 at 11.52.43](/assets/images/2015/02/Screen-Shot-2015-02-03-at-11.52.43-1024x510.png)](</assets/images/2015/02/Screen-Shot-2015-02-03-at-11.52.43.png>)

Allowing that device will allow both to connect via ActiveSync even if one of them was not enrolled onto our MDM & found to be compliant.

# Blocking "Outlook for iOS and Android"

Blocking "Outlook for iOS and Android" can be achieved by adding a [Device Access Rule via ECP](<http://blogs.technet.com/b/exchange/archive/2010/11/15/3411539.aspx>) (search for Device Access Rule), or if you have an MDM that supports Exchange ABQ Powershell then that method should work. Lastly, manually allowing devices may also be an option.

# More Information

The following is on Exchanges Allow/Block/Quarantine list & how it works with Exchange: <http://blogs.technet.com/b/exchange/archive/2010/11/15/3411539.aspx>

As mentioned, we can trigger this via Powershell commands & more. Detail is here: <http://technet.microsoft.com/en-us/library/aa998933(v=exchg.141).aspx>

• To allow devices see: <http://technet.microsoft.com/en-us/library/bb266947(v=exchg.141).aspx>

• To allow devices see: <http://technet.microsoft.com/en-us/library/bb266947(v=exchg.141).aspx>

• To block: <http://technet.microsoft.com/en-us/library/bb232080(v=exchg.141).aspx>
