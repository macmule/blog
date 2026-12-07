---
layout: single
title: "10.11.2: Cannot Enable ARD or VNC if /Library/Application Support/Apple/Remote Desktop is missing"
date: 2015-12-18 13:57:05 
header:
  teaser: /assets/images/2015/12/No-ScreenSharing.png
categories:
  - "Errors"
tags:
  - "10.11.2"
  - "ARD"
  - "AutoCasperNBI"
  - "AutoImagrNBI"
  - "VNC"
---

![No-ScreenSharing](/assets/images/2015/12/No-ScreenSharing.png) A [issue was opened recently for AutoCasperNBI](<https://github.com/macmule/AutoCasperNBI/issues/75>), where 10.11.2 NBI's generated for not accessible over ARD or VNC. Some digging revealed this this only affected NBI's with the ["Reduce Image Size"](<https://macmule.com/projects/autocaspernbi/#Reduce_Image_Size>) option selected. NBI's for 10.7.x - 10.11.1 work fine over ARD or VNC with that option selected, so some investigation was needed. Below is the investigative work, but you can also skip straight to [the resolution.](<https://macmule.com/2015/12/18/10-11-2-cannot-enable-ard-or-vnc-if-libraryapplication-supportappleremote-desktop-is-missing/#The_Resolution>)

# Boot.sh

Both [AutoCasperNBI](<https://macmule.com/projects/autocaspernbi/>) & [AutoImagrNBI](<https://macmule.com/projects/autoimagrnbi/>) run a script on boot which is triggered by a LaunchDaemon. These can be found at `/Library/Application Support/AutoCasperNBI/Scripts/boot.sh` `/Library/Application Support/AutoImagrNBI/Scripts/boot.sh` These scripts do the following: 

  1. Set the NBI's Time using a specified time server & zone (if wanted)
  2. Create the ARD user (if wanted)
  3. Enable Screen Sharing (if wanted, this can be either/or ARD & VNC)
  4. AutoCasperNBI: Install the JSS SCEP Certificate into the System.keychain (for trusting JDS connections)
  5. Disable Gatekeeper
  6. Sets the Energy Saver settings.

AutoCasperNBI's one can be found, [here.](<https://github.com/macmule/AutoCasperNBI/blob/master/AutoCasperNBI/Boot.sh>) After creating a 10.11.2 NBI with the ["Reduce Image Size"](<https://macmule.com/projects/autocaspernbi/#Reduce_Image_Size>) option selected, I manually ran the Boot.sh script & this gave the below error: ![Screen Shot 2015-12-17 at 2.52.05 AM](/assets/images/2015/12/Screen-Shot-2015-12-17-at-2.52.05-AM.png) Whereas on a 10.11.2 NBI without the ["Reduce Image Size"](<https://macmule.com/projects/autocaspernbi/#Reduce_Image_Size>) option selected, the script ran without error. 

# So what does the "Reduce Image Size" option do?

Well it reduces the overall NBI size by deleting items, this is for people whom want a smaller NBI to send to multiple servers & if using a USB etc.. people might want a restorable NBI that's less than 8GB. The list of items & actions performed when the ["Reduce Image Size"](<https://macmule.com/projects/autocaspernbi/#Reduce_Image_Size>) option is selected & an NBI is created are show below: 

  1. Deletes all items from /Applications/ except LaunchPad.app, Safari.app, System Preferences.app, TextEdit.app & the Utilities folder.
  2. Deletes all items from /Applications/Utilities/ except Activity Monitor.app, Console.app, Disk Utility.app, Grab.app, Keychain Access.app, System Information.app & Terminal.app.
  3. Deletes all items in /System/Library/PreferencesPanes/ except DateAndTime.prefpane, Displays.prefpane, Network.prefpane & StartupDisk.prefpane.
  4. Empties /Library/Application Support/
  5. Empties /Library/Audio/
  6. Empties /Library/Caches/
  7. Empties /Library/Desktop Pictures/
  8. Empties /Library/Dictionaries/
  9. Empties /Library/Fonts/
  10. Empties /Library/Logs/
  11. Empties /Library/Modem Scripts/
  12. Empties /Library/Printers/
  13. Empties /Library/Screen Savers/
  14. Empties /Library/User Pictures/
  15. Empties /Library/WebServer/
  16. Empties /System/Library/Address Book Plug-Ins/
  17. Empties /System/Library/Automator/
  18. Empties /System/Library/Caches/
  19. Empties /System/Library/Compositions/
  20. Deletes /System/Library/CoreServices/DefaultDesktop.jpg
  21. Empties /System/Library/LinguisticData/
  22. Empties /System/Library/Printers/
  23. Empties /System/Library/Screen Savers/
  24. Empties /System/Library/Speech/

This takes a 10.11 NBI from a little under 11GB to around 6.5GB, but it's this reduction that caused the issue. 

# Tracking It Down

It was a relatively simple process, with the above list I guessed that item 4 was the issue & lo & behold, it was! I took a working 10.11.2 NBI built without the ["Reduce Image Size"](<https://macmule.com/projects/autocaspernbi/#Reduce_Image_Size>) option selected, renamed the NetBoot.dmg to NetBoot.sparseimage (as per [this](<https://macmule.com/projects/autocaspernbi/#Read-Only_DMG>)) & emptied the /Library/Application Support/ folder. Then renamed the NetBoot.sparseimage to NetBoot.dmg. Once done I netbooted a client, & the client was not accessible over ARD & VNC. Also, running the Boot.sh resulted in the same error as shown above. 

## SIP?

I know that some people might jump to this being a SIP issue, it's not because: 

  1. SIP does not come into play with NBI creation. SIP protects bootable 10.11.x disks, a DMG mounted within a user session will not fall under SIP.
  2. The directory /Library/Application Support/ is not a SIP protected directory as per the SIP definitions in /System/Library/Sandbox/rootless.conf. As shown [here.](<https://derflounder.wordpress.com/2015/10/01/system-integrity-protection-adding-another-layer-to-apples-security-model/>)



# The Resolution

10.11.2 seems to require some directories within /Library/Application Support/ for ARD & VNC to be enabled. Where as 10.7.x through to 10.11.1 would recreate if missing. The directory structure needed is: `/Library/Application Support/Apple/Remote Desktop/` After creating which, the Boot.sh no longer errors & ARD &/or VNC can be enabled via the Boot.sh or System Preferences. AutoCasperNBI will have a 1.3.3 release later today, & AutoImagrNBI is a few releases behind, but I'll update when able. I've also opened a bug for this, & that can be found [here.](<https://openradar.appspot.com/radar?id=5056951704616960>)
