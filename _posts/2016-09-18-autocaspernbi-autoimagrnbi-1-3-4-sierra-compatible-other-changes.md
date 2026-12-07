---
layout: single
title: "AutoCasperNBI & AutoImagrNBI 1.3.4, Sierra compatible & other changes"
date: 2016-09-18 14:48:55 
header:
  teaser: /assets/images/2016/09/Auto-Sierra-NBI.png
categories:
  - "Project"
tags:
  - "10.12"
  - "AutoCasperNBI"
  - "AutoImagrNBI"
---

![auto-sierra-nbi](/assets/images/2016/09/Auto-Sierra-NBI.png) Earlier today, I released AutoCasperNBI & AutoImagrNBI 1.3.4. Both of these are now Sierra compatible as well as signed. For more information about the changes to these apps, see below. 

# Common Updates

As both AutoCasperNBI & AutoImagrNBI share the same code base, the below are common to both apps: 

  * Run Full Finder in El Cap - Sierra resolves... ¯\\_(ツ)_/¯ AutoCasperNBI [#67](<https://github.com/macmule/AutoCasperNBI/issues/67>) AutoImagrNBI [#36](<https://github.com/macmule/AutoImagrNBI/issues/36>)
  * Disable persistence to stop potential doubling running on removable media - AutoCasperNBI [#76](<https://github.com/macmule/AutoCasperNBI/issues/76>) AutoImagrNBI [#33](<https://github.com/macmule/AutoImagrNBI/issues/33>)
  * Update Sparkle to 1.14 - AutoCasperNBI [#80](<https://github.com/macmule/AutoCasperNBI/issues/80>) AutoImagrNBI [#30](<https://github.com/macmule/AutoImagrNBI/issues/30>)
  * Prevent the use of root as an ARD username - AutoCasperNBI [#81](<https://github.com/macmule/AutoCasperNBI/issues/81>) AutoImagrNBI [#27](<https://github.com/macmule/AutoImagrNBI/issues/27>)
  * Sign app - AutoCasperNBI [#85](<https://github.com/macmule/AutoCasperNBI/issues/85>) AutoImagrNBI [#25](<https://github.com/macmule/AutoImagrNBI/issues/25>) (AutoPKG recipe authors advised).
  * Sierra Compatibility - AutoCasperNBI [#86](<https://github.com/macmule/AutoCasperNBI/issues/86>) AutoImagrNBI [#26](<https://github.com/macmule/AutoImagrNBI/issues/26>)
  * Put NBI in subfolder, with restorable DMG in the root of that folder - AutoCasperNBI [#87](<https://github.com/macmule/AutoCasperNBI/issues/87>) AutoImagrNBI [#31](<https://github.com/macmule/AutoImagrNBI/issues/31>)
  * Add Danish keyboard layout - AutoCasperNBI [#89](<https://github.com/macmule/AutoCasperNBI/issues/89>) AutoImagrNBI [#24](<https://github.com/macmule/AutoImagrNBI/issues/24>)



## Put NBI in subfolder, with restorable DMG in the root of that folder - AutoCasperNBI & AutoImagrNBI

This issue is one of the bigger changes, & is documented within each projects [help document.](<https://macmule.com/projects/>) But worth covering off below: [![screenshot-2016-09-11-21-52-24](/assets/images/2015/05/Screenshot-2016-09-11-21.52.24-1024x528.png)](</assets/images/2015/05/Screenshot-2016-09-11-21.52.24.png>)On clicking “Build” AutoCasperNBI/AutoImagrNBI will ask for the location to create the NBI’s enclosing folder. This folder will be named the the same as what you set the NBI name to, & within there will be the .nbi folder for uploading to a NetBoot Server. Also, the .restorable.dmg, will be located in this folder at the same level as the .nbi folder. 

# AutoCasperNBI Only Updates

  * Cannot get JSS version on Limited JSS - [#82](<https://github.com/macmule/AutoCasperNBI/issues/82>)
  * Mac auto-restarting using 10.11.6, Casper Imaging 9.93, JSS 9.93 on AutoCasperNBI 1.3.3 created NetBoot - [#83](<https://github.com/macmule/AutoCasperNBI/issues/83>) & Image does not appear as an option in Mac Server NetInstall - [#91](<https://github.com/macmule/AutoCasperNBI/issues/91>).(fixed by "Put NBI in subfolder, with restorable DMG in the root of that folder - AutoCasperNBI [#87](<https://github.com/macmule/AutoCasperNBI/issues/87>) AutoImagrNBI [#31](<https://github.com/macmule/AutoImagrNBI/issues/31>)")
  * Casper Imaging 9.96 Version (not found) - [#90](<https://github.com/macmule/AutoCasperNBI/issues/90>) & AutoCasperNBI and Casper Imaging 9.96 - [#84](<https://github.com/macmule/AutoCasperNBI/issues/84>) (same issue, same fix included in 1.3.4)

As you can see, a few reported issues that ended up being the same resolution. Notably around Casper Imaging 9.96 & the issues that resulted in the new folder structure explained above. 

# AutoImagrNBI Only Updates

  * Add reporturl option to App config file - [#21](<https://github.com/macmule/AutoImagrNBI/issues/21>)
  * Allow continuance when cannot get Imagr config_plist - [#28](<https://github.com/macmule/AutoImagrNBI/issues/28>)
  * Check config_plist via validateplist - [#29](<https://github.com/macmule/AutoImagrNBI/issues/29>)
  * AutoImagrNBI crashes when Imagr URL is blank bug - [#32](<https://github.com/macmule/AutoImagrNBI/issues/32>)
  * Require an imagr_config url to be passed - [#34](<https://github.com/macmule/AutoImagrNBI/issues/34>)



## Reporting

![screenshot-2016-09-18-14-00-23](/assets/images/2015/05/Screenshot-2016-09-18-14.00.23-764x1024.png) AutoImagrNBI can now set Imagr.app to send report information to either a HTTP server via POST, or a Syslog server. For more information, please see the [Imagr Wiki](<https://github.com/grahamgilbert/imagr/wiki/Reporting>)

## validateplist

AutoImagrNBI will now attempt to download the Imagr Configuration Plist & will check it via Imagr’s [validateplist](<https://github.com/grahamgilbert/imagr/wiki/Workflow-Config#configuration-plist-validation>). The output of which will show under the entered Imagr Configuration Plist URL. ![screenshot-2016-09-10-22-04-56](/assets/images/2015/05/Screenshot-2016-09-10-22.04.56-999x1024.png) ![screenshot-2016-09-10-22-06-26](/assets/images/2015/05/Screenshot-2016-09-10-22.06.26-999x1024.png) ![screenshot-2016-09-10-22-06-44](/assets/images/2015/05/Screenshot-2016-09-10-22.06.44-999x1024.png)
