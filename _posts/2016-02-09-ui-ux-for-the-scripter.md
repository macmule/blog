---
layout: single
title: "UI & UX for the scripter"
date: 2016-02-09 10:00:52 
header:
  teaser: /assets/images/2016/02/Screenshot-2016-02-08-13.43.08.png
categories:
  - "Talks"
---

![Screenshot 2016-02-08 13.43.08](/assets/images/2016/02/Screenshot-2016-02-08-13.43.08.png)

This post is for my [macad.uk](<http://www.macad.uk>) talk: [UI & UX for the scripter](<https://macadmindeveloperconference2016.sched.org/event/3y4n/ui-ux-for-the-scripter>). It contains various links to things I discussed & (when available), I will update with the sessions video.



<!--more-->

 

# OSX Human Interface Guidelines

[OSX Human Interface Guidelines](<https://developer.apple.com/library/mac/documentation/UserExperience/Conceptual/OSXHIGuidelines/>), there's a lot of good stuff in there. But the sections discussed are as in the following:

  * [Interaction and Input](<https://developer.apple.com/library/mac/documentation/UserExperience/Conceptual/OSXHIGuidelines/InteractivityInput.html#//apple_ref/doc/uid/20000957-CH10-SW1>)
  * [Terminology and Wording](<https://developer.apple.com/library/mac/documentation/UserExperience/Conceptual/OSXHIGuidelines/TerminologyWording.html#//apple_ref/doc/uid/20000957-CH15-SW1>)
  * [Integrating with OS X](<https://developer.apple.com/library/mac/documentation/UserExperience/Conceptual/OSXHIGuidelines/Integration.html#//apple_ref/doc/uid/20000957-CH16-SW1>)



# osascript

![Screenshot 2016-02-07 08.49.03](/assets/images/2016/02/Screenshot-2016-02-07-08.49.03.png)

![Screenshot 2016-02-07 08.49.35](/assets/images/2016/02/Screenshot-2016-02-07-08.49.35.png)

[osascript](<https://developer.apple.com/library/mac/documentation/Darwin/Reference/ManPages/man1/osascript.1.html>), this is also available within it's man page.

# AppleScript UI elements

Below is each of the AppleScript UI elements shown, with links to their documentation. These are mostly from [this reference.](<https://developer.apple.com/library/mac/documentation/AppleScript/Conceptual/AppleScriptLangGuide/reference/ASLR_cmds.html>)

## Display Dialog

![Screenshot 2016-02-07 08.15.44](/assets/images/2016/02/Screenshot-2016-02-07-08.15.44.png)

![Screenshot 2016-02-06 22.41.04](/assets/images/2016/02/Screenshot-2016-02-06-22.41.04.png)

Documentation available [here.](<https://developer.apple.com/library/mac/documentation/AppleScript/Conceptual/AppleScriptLangGuide/reference/ASLR_cmds.html#//apple_ref/doc/uid/TP40000983-CH216-SW12>)

## Display Alert

![Screenshot 2016-02-07 15.40.08](/assets/images/2016/02/Screenshot-2016-02-07-15.40.08.png)

![Screenshot 2016-02-08 12.20.44](/assets/images/2016/02/Screenshot-2016-02-08-12.20.44.png)

Documentation available [here.](<https://developer.apple.com/library/mac/documentation/AppleScript/Conceptual/AppleScriptLangGuide/reference/ASLR_cmds.html#//apple_ref/doc/uid/TP40000983-CH216-SW11>)

## Answer & Hidden Answer

![Screenshot 2016-02-06 23.22.30](/assets/images/2016/02/Screenshot-2016-02-06-23.22.30.png)

![Screenshot 2016-02-06 23.22.55](/assets/images/2016/02/Screenshot-2016-02-06-23.22.55.png)

These are both using display dialog, with documentation available [here.](<https://developer.apple.com/library/mac/documentation/AppleScript/Conceptual/AppleScriptLangGuide/reference/ASLR_cmds.html#//apple_ref/doc/uid/TP40000983-CH216-SW12>)

## Choose From List

![Screenshot 2016-02-06 23.49.05](/assets/images/2016/02/Screenshot-2016-02-06-23.49.05.png)

Documentation available [here.](<https://developer.apple.com/library/mac/documentation/AppleScript/Conceptual/AppleScriptLangGuide/reference/ASLR_cmds.html#//apple_ref/doc/uid/TP40000983-CH216-SW7>)

## Choose URL

![Screenshot 2016-02-07 15.22.04](/assets/images/2016/02/Screenshot-2016-02-07-15.22.04.png)

Documentation available [here.](<https://developer.apple.com/library/mac/documentation/AppleScript/Conceptual/AppleScriptLangGuide/reference/ASLR_cmds.html#//apple_ref/doc/uid/TP40000983-CH216-SW9>)

## Choose Folder

![Screenshot 2016-02-07 00.03.50](/assets/images/2016/02/Screenshot-2016-02-07-00.03.50.png)

Documentation available [here.](<https://developer.apple.com/library/mac/documentation/AppleScript/Conceptual/AppleScriptLangGuide/reference/ASLR_cmds.html#//apple_ref/doc/uid/TP40000983-CH216-SW6>)

## Choose File

![Screenshot 2016-02-07 00.06.05](/assets/images/2016/02/Screenshot-2016-02-07-00.06.05.png)

Documentation available [here.](<https://developer.apple.com/library/mac/documentation/AppleScript/Conceptual/AppleScriptLangGuide/reference/ASLR_cmds.html#//apple_ref/doc/uid/TP40000983-CH216-SW4>)

## Display Notification

![Screenshot 2016-02-08 12.30.25](/assets/images/2016/02/Screenshot-2016-02-08-12.30.25.png)

Documentation available [here.](<https://developer.apple.com/library/mac/documentation/AppleScript/Conceptual/AppleScriptLangGuide/reference/ASLR_cmds.html#//apple_ref/doc/uid/TP40000983-CH216-SW224>)

## Progress Reporting

Documentation available [here.](<https://developer.apple.com/library/mac/releasenotes/AppleScript/RN-AppleScript/RN-10_10/RN-10_10.html>)

# Other Links

## yo

<https://github.com/sheagcraig/yo> A swift app for notifications.

## CocoaDialog****

<https://github.com/cocoadialog/cocoadialog> Link to the main project. If but advised to use that for documentation & the below for running on 10.9+

## Loceee’s fork of CocaDialog

<https://github.com/loceee/cocoadialog>

## Pashua

** **<https://www.bluem.net/en/mac/pashua/> GUI app for creating custom UI

## JAMFHelper

If you're a JAMF customer, then JAMFHelper can also be employed. Below command is how to get the documentation for JAMFHelper.
    
    
    /Library/Application\ Support/JAMF/bin/jamfHelper.app/Contents/MacOS/jamfHelper -help

# Examples

Below are some examples I showed with links to those that exist here currently, with the rest coming:

  * [Drive & Printer Mapping.app](<https://macmule.com/2011/09/08/how-to-map-drives-printers-based-on-ad-group-membership-on-osx/>)
  * Lync Launcher (to come)
  * Open URL In A Specific Browser (to come)
  * [Set Screenshot Location](<https://macmule.com/2013/07/13/change-screenshot-location-from-self-service-with-gui-prompt/>)
  * Update Framework (to come)



# Video

{% include youtube.html id="x421EJO_5AI" %}
