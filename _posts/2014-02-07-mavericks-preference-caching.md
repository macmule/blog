---
layout: single
title: "Mavericks & Preference Caching"
date: 2014-02-07 23:34:45 
header:
  teaser: /assets/images/2014/02/OS_X_Mavericks_Desktop.png
categories:
  - "Musing"
tags:
  - "10.8"
  - "10.9"
  - "Python"
  - "Scripting"
---

[![](/assets/images/2014/02/OS_X_Mavericks_Desktop.png)](</assets/images/2014/02/OS_X_Mavericks_Desktop.png>)

Preference Caching is something that has been within OSX for some time, in Mountain Lion it was quite prominent with plists such as the Dock plist.

When [Dockutil 1.1.4](<https://github.com/kcrawford/dockutil>) was released it's major change as noted in the release notes was to restart  this preference caching service called: [cfprefsd](<https://developer.apple.com/library/mac/documentation/Darwin/Reference/Manpages/man8/cfprefsd.8.html>), without which the settings written to the com.apple.dock.plist would later be overwritten.

So why am I mumbling along about this?

Well, recently i've been involved in discussions on this & wanted to post something to give others the heads up in case anyone else struggles with it.



<!--more-->

 

# **Writing To plists**

For example, with the more recent releases of Safari, Apple added a Managed Plugin Policy. This would manifest itself when accessing a site which requires loading of a non-sandboxed Safari plugin, such as shown below for the SharePoint Plugin;

![](/assets/images/2021/11/ManagedPlugin.png)

This update happened just before we launched a SharePoint based intranet portal.

The trust settings for plugins are held within the ~/Library/Preferences/com.apple.Safari.plist in a array titled "ManagedPluginPolicies." The contents of which look something like the below for each plugin;

![](/assets/images/2021/11/Screen-Shot-2014-02-07-at-22.13.25.png)

I wanted to stop the prompt & manage this plist, so reaching for my old friend PlistBuddy I knocked up the below:

This populated the array correctly, but the GUI wouldn't show the Plug-in as being allowed & shortly afterwards the plist would seemingly reset itself removing the changes I made to the array.

Around the same time, on the MacEnterprise Mailing List [there was a thread detailing this same issue.](<https://groups.google.com/forum/#!topic/macenterprise/YgJnfqpyKNs>) (You can see my confused posts in that thread too).

As the other contributors advised, PlistBuddy is still valid for direct plist manipulation IF the plist isn't cached (such as on a non-booted volume), but as it's not CFPreferences aware.. any cached plists it writes to will be overwritten with the cached version.

I hope this is starting to make some sense.

So in order to make the changes above, you could employ a Python script like the below;

As the above Python script is leveraging CFPreferences, the plist is updated correctly.. (including the cached copy).

With Mavericks, it appears more & more plists are being cached. Steve Wood [mentioned me on Twitter](<https://twitter.com/stevewood_tx/status/431810450779422720>) asking if i'd seen Microsoft Remote Desktop 8 "remember" connections (as he has been using the script [here](<http://macmule.com/2013/10/22/how-to-create-a-microsoft-remote-desktop-8-connection/> "How To: Create a Microsoft Remote Desktop 8 Connection") to create the bookmarks).

# **Managed Preferences**

In this [JAMFNation](<https://jamfnation.jamfsoftware.com/discussion.html?id=8978>) thread, the question was asked how to delete "_what is under /Library/Managed Preferences/ for our admin account also doesn't do anything to temporally reset settings for support staff to troubleshoot things we "manage" for end users."_

Prior to Mavericks you could delete an MCX plist in /Library/Managed Preferences/ (such as the System Preferences plist), & then relaunch the app that the MCX applied to & the app would work without it's MCX settings.

Again, in Mavericks it appears the these MCX settings can also be cached & therefore another step is needed, once a MCX plist is deleted run the below & THEN relaunch the app that the MCX applied to.
    
    
    killall cfprefsd

# **So err.. what to use now?**

I hope you can appreciate this post, as  really this caching mechanism is kind of a big deal. TBH, we've been on borrowed time with PlistBuddy & "live" plists as it's never really been an Apple approved method to edit those.

So what to use & when?

## **defaults**

The [defaults](<https://developer.apple.com/library/mac/documentation/Darwin/Reference/ManPages/man1/defaults.1.html>) command is still as valid as ever, it's CFPreferences savvy.. but still fails when it comes to writing to nested keys & arrays (it can write an array, it can add to one, but not easily edit an existing one). But for single line changes such as the below, it should still function as per pre-Mavericks;
    
    
    defaults write com.apple.Safari ExtensionsEnabled -bool YES

## **PlistBuddy**

PlistBuddy's usage is still valid when writing to plists on a non-booted volume, when writing to user templates & when creating plists to pre-configure non-Apple applications before their initial launch (such as in my  [Microsoft Remote Desktop 8 post](<http://macmule.com/2013/10/22/how-to-create-a-microsoft-remote-desktop-8-connection/> "How To: Create a Microsoft Remote Desktop 8 Connection")).

## **Python**

The Python methods outlined above I'd employ when you need to edit a plist beyond the constraints of the defaults command (as per the Safari Managed Plugin Polices example above).

I am far from comfortable with Python, but am hoping to write a tutorial like post on using Python for plist manipulation. (Giving examples of the "old" PlistBuddy method & then the "new" Python method).

# **Conclusion**

I hope this has been somewhat helpful, insightful & correct! I may well amend this post overtime to clarify & correct.

**ACKNOWLEDGEMENTS:** Other than those people mentioned in this post or whom contributed to the threads i've linked, there is one other person whom tried to advise me on this: [Andrew Seago](<https://www.vizify.com/andrew-seago>).

The day after [JNUC2013](<http://www.jamfsoftware.com/news/jamf-nation-user-conference-2013-keynote/>) Andrew & his wife Stephanie took me under their wing & took me around the [Mall Of America](<http://www.mallofamerica.com>). After being bewildered by a shop with an accessory line dedicated to [sugar coated marshmallows](<https://www.marshmallowpeeps.com>),  we have a few beers before my flight back to good ol' blighty.

During which Andrew mentioned preference caching to me, but having not seen it.. I thought little of it, I should've listened more! Thanks again Andrew & Stephanie.
