---
layout: single
toc: true
toc_sticky: true
title: "AutoImagrNBI"
date: 2015-05-14 14:16:19 
header:
  teaser: /assets/images/2015/05/AutoImagrNBI_256.png
---

[![](/assets/images/2015/05/AutoImagrNBI_256.png)](</assets/images/2015/05/AutoImagrNBI_256.png>) AutoImagrNBI a variant of [AutoCasperNBI](<https://macmule.com/projects/AutoCasperNBI/>), & is an app that automates the creation of NetBoot Images (read: NBI's) for use with [Imagr](<https://github.com/grahamgilbert/imagr>). AutoImagrNBI differs from [AutoNBI](<https://bitbucket.org/bruienne/autonbi>) in that the end result is a [NetBoot Image & not a NetInstall Image.](<https://help.apple.com/advancedserveradmin/mac/4.0/#/apdCACEA65C-46BE-4DD2-AE2D-7CB14478C394>) A NetBoot Image is a full OS that can be made available for network booting, whereas NetInstall is a limited environment. AutoImagrNBI can also create a [DMG for restoring to external media](<https://macmule.com/projects/autoimagrnbi/#Create_a_Restorable_DMG>) such as USB sticks. AutoImagrNBI is designed to cut down on the [faff](<http://www.oxforddictionaries.com/definition/english/faff>) associated with creating NBI's, by not only by allowing you to create NBI's on a different OS version. But by also saving your settings for when you next run the tool. This page is the help guide for AutoImagrNBI. To download the latest version of the app & to view the source, click the button below.[![Download-button-small3](/assets/images/2014/10/Download-button-small3-300x189.jpg)](<https://github.com/macmule/AutoImagrNBI/releases/latest>)

# Prerequisites

AutoImagrNBI's goal is to automate the NBI creation process, this will do you little good if you do not have the following things in place; 

## NetBoot Server Connectivity

Your mac clients need to be able to see you NetBoot server & any NBI's hosted on it. These images can be seen via the Startup Disk pref pane: [![](/assets/images/2014/10/Screen-Shot-2015-04-27-at-18.40.13.png)](</assets/images/2014/10/Screen-Shot-2015-04-27-at-18.40.13.png>)Or via Boot Picker which is accessed by holding the Option key on startup.[![IMG_7128](/assets/images/2014/10/IMG_7128.jpg)](</assets/images/2014/10/IMG_7128.jpg>) This can be tested by creating a vanilla NetBoot Image via [System Image Utility](<http://en.wikipedia.org/wiki/System_Image_Utility>), once created upload it to your NetBoot server of choice. 

## OS.dmg

NBI's created with AutoImagrNBI really should be created from a clean never booted Operating System disk image (read: OS.dmg). With AutoImagrNBI the OS versions do not have to match. 10.10+ NBI's can be created on 10.9+ Macs running AutoImagrNBI. NOTE: 10.10 is the minimum OS Imagr will run on. 

## Troubleshooting the NetBoot Process

If you have any issues in setting this far, the following (despite it's age) is still the best resource to help you in "[Troubleshooting the NetBoot process](<http://static.afp548.com/mactips/netboot.html>)." Apple also has [some documentation](<https://www.apple.com/uk/support/osxserver/systemimaging/>) available. [Enabling verbose booting](<http://osxdaily.com/2007/03/25/always-boot-mac-os-x-in-verbose-mode/>) on a client can show where in the process things are failing. Other things to look out for are: 

  1. 3rd Party Thunderbolt or USB adaptors might not always support NetBooting.
  2. Some NetBoot Servers do not support the NetBoot shadow files, & so a modified rc.netboot is needed.



## Web Server

Imagr gets its workflows from a plist that is accessible over HTTP, therefore a web server is needed to host the Imagr Configuration Plist & associated PKG's & DMG's. 

# On Launch

![screenshot-2016-09-18-13-50-34](/assets/images/2015/05/Screenshot-2016-09-18-13.50.34-999x1024.png) On Launch, AutoImagrNBI's opens with some options are greyed out, this is by design. To activate the other options, some items need to be added to AutoImagrNBI 1st. 

# OS.dmg

On selecting either, an OS.dmg AutoImagrNBI will attempt to get the OS.dmg OS X version & build number. When selecting an OS.dmg for the 1st time, AutoImagrNBI may appear to "hang" This is as the OS.dmg is silently mounted using hdituil attach. The reason for this can be found in the [hdiutil man page: ](<https://developer.apple.com/library/mac/documentation/Darwin/Reference/ManPages/man1/hdiutil.1.html>)_"hdiutil attach attempts to intelligently verify images that contain checksums before attaching them. If hdiutil can write to an image it has verified, attach will store an attribute with the image so that it will not be verified again unless its timestamp changes."_

# Imagr.app

You can either add a copy of the Imagr.app by pressing the "Select" button or you can download the latest release by pressing the "Download" button. When pressing "Select" you are prompted to select an app to add to AutoImagrNBI, the version number of that is then reported back in AutoImagrNBI & if you have an internet connection that version will be checked against the latest release. If the app you upload is an older version than the latest release you'll be asked if you wish to download the latest release. ![Screenshot 2015-10-27 23.45.17](/assets/images/2015/05/Screenshot-2015-10-27-23.45.17-1024x577.png) Pressing "Release Info" will take you to the latest releases information on GitHub: <https://github.com/grahamgilbert/imagr/releases/latest> Pressing "No" closes the window. Pressing "Yes" will download the latest release of Imagr from <https://github.com/grahamgilbert/imagr/releases/latest> to a temp location & this version will be added to the NBI. ![Screenshot 2015-10-27 23.45.31](/assets/images/2015/05/Screenshot-2015-10-27-23.45.31-1024x279.png)

# Imagr Configuration Plist URL

Imagr gets its workflows from a plist that is accessible over HTTP, this URL needs to be set in Imagrs plist. 

## validateplist

AutoImagrNBI will now attempt to download the Imagr Configuration Plist & will check it via Imagr's [validateplist](<https://github.com/grahamgilbert/imagr/wiki/Workflow-Config#configuration-plist-validation>). The output of which will show under the entered Imagr Configuration Plist URL. ![screenshot-2016-09-10-22-04-56](/assets/images/2015/05/Screenshot-2016-09-10-22.04.56-999x1024.png) ![screenshot-2016-09-10-22-06-26](/assets/images/2015/05/Screenshot-2016-09-10-22.06.26-999x1024.png)![screenshot-2016-09-10-22-06-44](/assets/images/2015/05/Screenshot-2016-09-10-22.06.44-999x1024.png)Once the validation has run, AutoImagrNBI's other options will become available. 

# NetBoot Name

The NetBoot Name field will now auto populate, in the format of "<OS Version> AutoImagrNBI", the "NetBoot Image Index" will be set to a random number & the "Serve Image over" options will be shown. If you now click "Build", & AutoImagrNBI will start the NBI creation process. NOTE: The Imagr URL is written to AutoImagrNBI's plist for when you next run AutoImagrNBI. 

# NetBoot Required Settings

## ![](/assets/images/2015/05/Screenshot-2015-10-28-08.50.34-copy.png)NetBoot Name:

AutoImagrNBI will set this field to "<OS version> AutoImagrNBI," this name is the name of the folder AutoImagrNBI will create for the NBI, as well as the name of the NBI that is shown to clients (except when running NetSUS as this shows as "Faux NetBoot") If uploading to NetSUS or BSDPy, this name cannot contain a space & by enabling "Will be served from a NetSUS appliance" should remove any spaces you have. In AutoImagrNBI this option is ticked by default. 

## NetBoot Image Index:

A NetBoot Images Index (alongside it's name) is used to identify the NBI to clients & server. If this NBI is to be hosted on only one server, then the image index will need to be a value between 1-4095. But, if you're load-balancing the NBI by hosting it on more than one server you'll need to set a value between 4096-65535. The value of the index is randomly determined by AutoImagrNBI & is dependent on whether the "Will be served from more than one server" checkbox is enabling. 

## Serve Image Over:

Depending on your environment, one option may work better than the other. You can select which option to set in the NBI here. _NOTE: The selections made to "Will be served from a NetSUS appliance", "Will be served from more than one server" & "Serve Image over" are written to AutoImagrNBI's plist._

# Options

Technically, you could just hit the build button & be on your way. But AutoImagrNBI can do much more & does several things in creating an NBI. Pressing the Options button will open a new tabbed window, each of the Tabs & the options within are discussed in detail below. Each option also has a Tool Tip which explain their function. 

## Options - Always Set

#### ![](/assets/images/2015/05/Screenshot-2015-10-27-23.46.50-765x1024.png)

## Suppresses Apple/iCloud & Diagnostics Setup Assistants:

Ideally the NBI will boot straight into the root user with Imagr running, therefore the [Apple](<http://www.theinstructional.com/guides/how-to-re-run-the-os-x-setup-assistant>), [iCloud & Diagnostics](<http://derflounder.wordpress.com/2014/10/16/disabling-the-icloud-and-diagnostics-pop-up-windows-in-yosemite/>) setup assistants are suppressed. 

## Creates & Auto logs in as Root:

AutoImagrNBI will always enable the root user & will auto login as root. The root users password is set to: netboot. Imagr requires running as root & was originally planned to be running in a NetInstall where root is the only user. 

## Disable Screen Saver for Root account:

As the screen saver being activated can pause some processes, the screensaver is disabled for the root account. 

## Deletes com.apple.dockfixup.plist:

This plist can add "unwanted" items to the dock, so it's removed. 

## Creates A Minimal Dock for Root Account:

The root accounts dock is set to the below.[ ](</assets/images/2014/10/Screen-Shot-2015-04-29-at-16.42.17.png>) [![](/assets/images/2015/05/AutoImagrNBI-Dock.png)](</assets/images/2015/05/AutoImagrNBI-Dock.png>)

## Copies Imagr to the NBI's Applications Folder:

The Imagr.app selected earlier is copied into the /Applications folder of the NBI. 

## Launches Imagr At Login:

A Launch Agent is installed which launches Imagr once logged into the NBI. This Launch Agent can be found at: /Library/LaunchAgents/com.AutoImagrNBI.Imagr.plist 

## Removes Imagr's Quarantine Flag:

If the version of Imagr selected is one that has just been download from GitHub, it may still have the [Quarantine Flag](<https://support.apple.com/en-gb/HT201940>). AutoImagrNBI removes the flag if present. 

## Disables App Nap:

Similar to the screen saver, [App Nap](<http://www.sweetwater.com/sweetcare/articles/what-is-app-nap-and-how-do-i-turn-it-off-in-mac-os-x-10-9-mavericks/>) is disabled in case an app is napped. 

## Disables Software Update:

Software Update is disabled as not needed on an NBI. 

## Disables Spotlight:

Spotlight indexing can stop a volume from being unmounted, & so Spotlight is disabled. 

## Disables TimeMachine prompts:

OSX, by default, will ask if you wish to use new disks for TimeMachine backups. This can get boring pretty fast when imaging macs, as you can see the prompt several times. So AutoImagrNBI disables the prompts. 

## Disables Gatekeeper:

Gatekeeper is "disabled" by setting it to "Allow apps downloaded from anywhere." This again stops any prompts from interfering with the imaging process. 

## Enables Disk Utilities Debug Menu:

[Disk Utilities Debug](<http://macs.about.com/od/usingyourmac/qt/Enable-Disk-Utilitys-Debug-Menu.htm>) menu is enabled, giving access to some more detailed information which can be handy when troubleshooting. 

## Enables Diskless NetBoot:

NBI's used for Imagr are required to be diskless, so that the booted Macs HD can be erased or partitioned as needed. 

## Expands NetBoot Image to 64GB:

The NBI is set to expand up to 64GB, this is to allow for more disk space to be created if needed by applications running on the NBI without expanding on the size used by the NBI. 

## Compacts NetBoot Image:

To save on disk space used by the NBI itself, the NBI is compacted at the end of the process, so this is after installing any extra Packages etc. 

## Renames Sparseimage to DMG for hosting on NetSUS:

Currently, NetSUS can only host NBI's that end .dmg. As such, if the option "Will be served from a NetSUS appliance" is ticked then the NBI's DMG is renamed. 

# Options - App Config

![screenshot-2016-09-18-14-00-23](/assets/images/2015/05/Screenshot-2016-09-18-14.00.23-764x1024.png) _NOTE: Anything set in this panel is written to AutoImagrNBI's plist._ Imagr allows you to send report information to either a HTTP server via POST, or a Syslog server. For more information, please see the [Imagr Wiki](<https://github.com/grahamgilbert/imagr/wiki/Reporting>)

# Options - Standard

#### 

## ![screenshot-2016-09-18-14-00-40](/assets/images/2015/05/Screenshot-2016-09-18-14.00.40-764x1024.png)

## Set NetBoot Description:

If selected, AutoImagrNBI will generate a description for the NBI that contains the OS.dmg's OS & build versions, Imagr's version, the Imagr URL (if supplied), the name of the user that created the NBI & the date of creation. 

## Reduce Image Size:

Reducing the NBI's size is not needed, really it's not. NetBoot clients will only pull the data required to boot the OS, so starting with a clean OS.dmg will lower what the clients request. However, AutoImagrNBI can be used to reduce the size of the NBI by checking this box. The resulting DMG size will vary, but for 10.7-10.9 NBI's it falls under 8GB, for 10.10 it's around 8.7GB. This dmg will be named NetBoot.reduced.dmg & will be in the NBI folder. There is a long list of items that AutoImagrNBI removes, & whilst i've not listed them anywhere other than the code, below are the apps & utilities that are left on the NBI post reduction: 
    
    
    /Applications/Imagr.app
    /Applications/Launchpad.app
    /Applications/Safari.app
    /Applications/System Preferences.app
    /Applications/TextEdit.app
    /Applications/Utilities/Activity Monitor.app
    /Applications/Utilities/Console.app
    /Applications/Utilities/Disk Utility.app
    /Applications/Utilities/Grab.app
    /Applications/Utilities/Keychain Access.app
    /Applications/Utilities/System Information.app
    /Applications/Utilities/Terminal.app

Also, some Preference Panes are removed leaving only the following: 
    
    
    /System/Library/PreferencePanes/DateAndTime.prefPane
    /System/Library/PreferencePanes/Network.prefPane
    /System/Library/PreferencePanes/SharingPref.prefPane
    /System/Library/PreferencePanes/StartupDisk.prefPane

One last point to mention is that the default desktop is also removed when reducing the NBI, this results in a background like the following (note the below has had a custom dock deployed). [![](/assets/images/2015/05/Screen-Shot-2015-05-13-at-11.33.19.png)](</assets/images/2015/05/Screen-Shot-2015-05-13-at-11.33.19.png>)

## Screen Sharing:

One of the benefits of imaging via a NetBoot instead of a NetInstall is that you can remotely connect via screen sharing. This allows you to image macs that are either 1 desk, or 1,000 miles away & review the progress. Another benefit of NetBoot, is that you can perform some diagnostics when NetBooted, things like repairing permissions etc are possible as you're not booted to the same volume you're running the repair on. If you check "Enable ARD" the username & password you enter are written in plain text to AutoImagrNBI's plist, but on the NBI itself they are encoded. When the NBI is started up, AutoImagrNBI's launch daemon runs a script that will create a user with the username & password given & then enables ARD. When "Enable VNC", is checked the VNC password is written to the NBI in the following file, /Library/Preferences/com.apple.VNCSettings.txt this password is obfuscated via a perl command. This password is again written to AutoImagrNBI's plist. 

## Desktop Picture:

Checking this option will replace the default desktop located: /System/Library/CoreServices/DefaultDesktop.jpg with the image you supply. Nothing is done in regards to resizing etc, so bare that in mind with the image you set. The path to this image is written to AutoImagrNBI's plist. On build AutoImagrNBI will check that the image exists, alerting if it cannot be found. 

# Options - Advanced

![screenshot-2016-09-18-14-00-43](/assets/images/2015/05/Screenshot-2016-09-18-14.00.43-764x1024.png) _NOTE: Anything set in this panel is written to AutoImagrNBI's plist._

## Time Server:

Here you can set the NTP for the NBI to use as well as the timezone. The "Time Zone" pop up includes the main locations for setting timezones on OSX, it's not the complete list, but it's the primary ones. You should be able to find a location appropriate for the timezone you wish to set. 

## Localisation:

From the "NetBoot Language" pop up includes a list of OSX's "tier 1 languages" (to quote Apple), the "Input Language" pop up includes all of OSX's supported input languages. 

## Create a Restorable DMG:

When this option is checked, AutoImagrNBI will create a second ASR'd read-only DMG in the root of the folder AutoImagrNBI creates. This read-only DMG can then be restored to external media, such as a USB stick. This gives you a portable OS from which you can image. 

## rc.netboot:

This option is ticked by default in AutoImagrNBI, & creates a 2GB RAM Disk instead of the NetBoot image using AFP Shadow files. Which some 3rd party NetBoot server do not offer. With OSX Servers NetInstall service, after the 10th or so client has booted the using AFP Shadow Files there are often issues booting more. For several years people have used the following guidance from the [University of Utah](<http://www.macos.utah.edu/documentation/administration/setup_netboot_service_on_mac_os_x_10.6.x_client.x_client/setup_netboot_service_on_mac_os_x_10.6.x_client-diskless_netboot.html>) to modify the rc.netboot file to allow more than 10 clients to boot. Checking this option replaces the NBI's standard rc.netboot file with a modified version of the above linked example & was supplied by [foigus](<https://jamfnation.jamfsoftware.com/viewProfile.html?userID=16695>). 

## Enable Simple Finder:

Simple Finder is a stripped down, simplified version of the Finder. Checking this enables Simple Finder, which results in the Finder behaving such as what's mentioned [here.](<http://support.apple.com/kb/PH13869>)

# Options - Additionals

![screenshot-2016-09-18-14-00-45](/assets/images/2015/05/Screenshot-2016-09-18-14.00.45-764x1024.png) _NOTE: Anything set in this panel is written to AutoImagrNBI's plist._

## Certificates:

Certificates added here are copied to the following location on the NBI: /Library/Application Support/AutoImagrNBI/Certificates/ When the NBI is started up, AutoImagrNBI's launch daemon runs a script that trust as root any certificates found in this location. 

## Install Additional Packages:

Packages added here, are installed onto the NBI after any items are deleting off the NBI (if reducing), but before the final NetBoot.dmg is created. ![](/assets/images/2015/05/Screenshot-2015-10-27-23.50.30-765x1024.png) On launch & pre-build AutoImagrNBI checks that the selected certificates &/or packages exist. If any certificates &/or packages cannot be found when the build button is pressed, you'll receive an alert & the build will stop. Any that are missing are shown in red under the "Additionals" tab. If they are missing as you've not connect some removable media they were on, reconnect the media & then click the refresh button. AutoImagrNBI will again check that the items exist & in finding them, will change the text to black. 

# Administrative Privileges

# ![](/assets/images/2015/05/Screenshot-2015-10-27-23.51.18.png)

Administrative privileges are required by AutoImagrNBI in order to build the NBI without prompting for permissions every 5 minutes as per sudoers 5 minute timeout. AutoImagrNBI caches the entered username & password to variables within AutoImagrNBI & they are not written anywhere. 

# NBI Folder Location

![screenshot-2016-09-11-21-52-24](/assets/images/2015/05/Screenshot-2016-09-11-21.52.24-1024x528.png) On clicking "Build" AutoImagrNBI will ask for the location to create the NBI's enclosing folder. This folder will be named the the same as what you set the NBI name to, & within there will be the .nbi folder for uploading to a NetBoot Server. Also, the .restorable.dmg, will be located in this folder at the same level as the .nbi folder. 

# Space Needed

![](/assets/images/2015/05/Screen-Shot-2015-10-29-at-14.22.46.png) With a location selected, AutoImagrNBI checks to make sure there is enough space available to create the NBI. AutoImagrNBI reads the used space on the OS.dmg, rounds up the used space & then checks the destination to see if we have enough space, erroring if not. 

# Building The NBI

![Screenshot 2015-10-27 23.45.17](/assets/images/2015/05/Screenshot-2015-10-27-23.45.17-1024x577.png) Once "Build" has been pressed, AutoImagrNBI will again check the version of the Imagr.app you have selected against the latest release & offer to download the latest release if you've selected an older one. ![](/assets/images/2015/05/Screenshot-2015-10-27-23.53.56-1024x279.png) When all other checks have passed, AutoImagrNBI will close it's windows & show the progress bar shown above. This gives visible feedback as to the builds progress. The contents of OS.dmg are copied to a new DMG within the NBI folder. (Well a sparse image which is then renamed dmg). You may see AutoImagrNBI show as "not responding" during the NBI creation, this is normal & a side affect of writing an app in AppleScript as it's not able to multiple thread. During these "hangs" the cogs animation will continue, just leave AutoImagrNBI to do it's thing. The NBI creation can take upto 20 minutes on a Mac with an SSD, to 90 minutes if running on a spinning disk. Once the NBI has been created a few things happen: 

  * The main window should reappear.
  * OSX's complete notification will sound.
  * The progress window will look like the below.

![screenshot-2016-09-18-13-32-22](/assets/images/2015/05/Screenshot-2016-09-18-13.32.22.png)  

# Read-Only DMG

Whilst AutoImagrNBI is creates a Read-Write sparseimage, this is renamed from NetBoot.sparseimage to NetBoot.dmg to make sure the resultant NBI is compatible with not only OS X's NetInstall service, but also BSDPy & NetSUS. If you wish to make the NBI Read-Write again, rename to NetBoot.sparseimage. Make your changes then rename back to NetBoot.dmg. 

# Logging

![](/assets/images/2015/05/Screenshot-2015-10-28-00.01.15-1024x850.png) AutoImagrNBI writes it's logs to ~/Library/Logs/AutoImagrNBI/. These can be quite verbose, but are handy if you need to troubleshoot why AutoImagrNBI is failing to create the NBI or if you just wish to have a nose at what it's doing. If you do have any issues, please log them [here.](<https://github.com/macmule/AutoImagrNBI/issues>) You are taken to the same page when you select Help > Log An Issue from the menu bar. The log can also be accessed when the build has completed or failed by clicking the "Open Log" button. 

# Updating

![](/assets/images/2015/05/Screenshot-2015-10-29-22.43.48.png) AutoImagrNBI checks for updates once a day, if an update is found you'll will be asked to update. You can also manually check for updates by clicking AutoImagrNBI > Check For Updates.. from the menubar. 

# Issues

With any software, there is bound to be some issues. For known issues please see AutoImagrNBI's [read me](<https://github.com/macmule/AutoImagrNBI/blob/master/README.md>), to log an issue please [visit this page.](<https://github.com/macmule/AutoImagrNBI/issues>) AutoImagrNBI will generally error out with a message like the below that has a button that links to the log: ![](/assets/images/2015/05/Screen-Shot-2015-10-29-at-14.22.46.png)

# Secret Sauce

AutoImagrNBI & [Casper NetInstall Creator](<https://jamfnation.jamfsoftware.com/viewProduct.html?id=13&view=info>) leverage the same methods to create NetBoot & NetInstall images as System Image Utility. These scripts can be found at the following location on 10.9: _/System/Library/CoreServices/System Image Utility.app/Contents/Frameworks/SIUFoundation.framework/Versions/A/XPCServices/com.apple.SIUAgent.xpc/Contents/_ Whereas on 10.10 it's: _/System/Library/CoreServices/Applications/System Image Utility.app/Contents/Frameworks/SIUFoundation.framework/Versions/A/XPCServices/com.apple.SIUAgent.xpc/Contents/Resources/_ They are highlighted below. [![Screen Shot 2014-09-15 at 23.57.33](/assets/images/2014/10/Screen-Shot-2014-09-15-at-23.57.33.png)](</assets/images/2014/10/Screen-Shot-2014-09-15-at-23.57.33.png>)
