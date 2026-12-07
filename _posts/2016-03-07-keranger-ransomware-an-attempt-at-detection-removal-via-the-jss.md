---
layout: single
title: "KeRanger ransomware, an attempt at detection & removal via the JSS"
date: 2016-03-07 16:32:37 
header:
  teaser: /assets/images/2016/03/Screenshot-2016-03-07-14.31.40.png
categories:
  - "Extension Attribute"
tags:
  - "JSS"
  - "Python"
---

![Screenshot 2016-03-07 14.31.40](/assets/images/2016/03/Screenshot-2016-03-07-14.31.40.png)

[Transmission](<https://www.transmissionbt.com>) is a popular BitTorrent client for Mac, over the weekend it emerged that a version of their app available from the projects website had been swapped with another version.

This version contained the KeRanger [ransomware](<https://en.wikipedia.org/wiki/Ransomware>), this seems to be the first functioning example of [ransomware](<https://en.wikipedia.org/wiki/Ransomware>) affecting OS X.

Below is more information, as well as a script that should alert or clean up affected Macs.



<!--more-->

 

# What Happened?

The story of what happened is written up [here](<http://researchcenter.paloaltonetworks.com/2016/03/new-os-x-ransomware-keranger-infected-transmission-bittorrent-client-installer/>), (amongst numerous other sources).

I'll not recap that here, but please read that post as i'll reference it throughout this one.

Once I digested the above, I was on the hunt for an affected copy of the app to run on a VM to see if how I could detect & maybe remove the malware.

Luckily, I had a VM that had been powered off for a while & as such did not have the most up to date XProtect data to block the app.

Before we proceed, another post you should read is Tim Sutton's post [here.](<https://macops.ca/os-x-admins-your-clients-are-not-getting-background-security-updates>)

TL:DR, If you're disabling SoftwareUpdate's schedule, you might be putting your Macs at risk of things such as KeRanger etc.

# Some Things To Mention

Below are several points that I feel are worth mentioning as they help explain the method to the madness that is the script in the following section.

## Detection

At this point you might just think detection via the JSS is simply a matter of a Smart Group looking for Transmission.app 2.90, RONG.

By default the JSS gathers inventory for apps in the below locations:

![Screenshot 2016-03-06 21.43.48](/assets/images/2016/03/Screenshot-2016-03-06-21.43.48.png)

So if the app your looking for is anywhere else, you JSS will not pick it up unless you have added additional paths under the above.

The above can be located at the following in the JSS: Computer Management > Computer Inventory Collection > Software.

## GateKeeper & XProtect will protect us!

Again, RONG.

If a copy of the infected app was ran before [XProtect](<https://support.apple.com/en-gb/HT201940>) was updated, the app will still be able to run as it's quarantine flags have been removed & so it will not come under their scrutiny again.

However, if the Mac has the latest [XProtect](<https://support.apple.com/en-gb/HT201940>) definitions & then attempts to run the app then the app will be blocked by [XProtect](<https://support.apple.com/en-gb/HT201940>):

![Screen Shot 2016-03-07 at 02.04.51](/assets/images/2016/03/Screen-Shot-2016-03-07-at-02.04.51.png)

## But, Apple pulled the dev cert!

Yes they did, but again with the quarantine flags removed the app will not come under the scrutiny of [GateKeeper](<https://support.apple.com/en-gb/HT202491>) or [XProtect](<https://support.apple.com/en-gb/HT201940>) & so can still run.

The below is the output of [spctl](<https://developer.apple.com/library/mac/documentation/Darwin/Reference/ManPages/man8/spctl.8.html>) on the VM, which the assessment failed the app would still run due to the quarantine flags having been removed:

![Screenshot 2016-03-07 00.37.34](/assets/images/2016/03/Screenshot-2016-03-07-00.37.34.png)

## Closing The Stable Door After The Horse Has Bolted

Essentially that above heading is what [GateKeeper](<https://support.apple.com/en-gb/HT202491>) & [XProtect](<https://support.apple.com/en-gb/HT201940>) protection amount to once the app has been run or the Mac infected.

## AutoPKG

It's worth a note about AutoPKG recipes & this situation.

If a recipe is for a signed app, then [CodeSignatureVerifier](<https://github.com/autopkg/autopkg/wiki/Using-CodeSignatureVerification#how-application-bundle-app-verification-works>) should be added to the recipe.

With those fields set, AutoPKG will then verify the code signature of the app against what's in the recipe & fail if it finds a difference.

So, if downloading Transmission via an AutoPKG recipe please verify that it uses [CodeSignatureVerifier](<https://github.com/autopkg/autopkg/wiki/Using-CodeSignatureVerification#how-application-bundle-app-verification-works>) & if it doesn't log an issue with the author.

## Restricted Software

One last thing we could do as JSS Admins is to add the kernel_service under "Restricted Software" as this seems to be the service that KeRanger runs under, but this will still not cure the patient & so I've not gone down that route.

## Well, none of my Users are admins.. So we're OK.

RONG.

The below is taken from the [Palo Alto article](<http://researchcenter.paloaltonetworks.com/2016/03/new-os-x-ransomware-keranger-infected-transmission-bittorrent-client-installer/>), linked at the top of this post:
    
    
    After connecting to the C2 server and retrieving an encryption key, the executable will traverse the “/Users” and “/Volumes” directories, encrypt all files under “/Users”, and encrypt all files under “/Volumes” which have certain file extensions.
    
    There are 300 different extensions specified by the malware, including:
    
    Documents:
        .doc, .docx, .docm, .dot, .dotm, .ppt, .pptx, .pptm, .pot, .potx, .potm, .pps, .ppsm, .ppsx, .xls, .xlsx, .xlsm, .xlt, .xltm, .xltx, .txt, .csv, .rtf, .tex</li><li>Images: .jpg, .jpeg
    
    Audio and video:
        .mp3, .mp4, .avi, .mpg, .wav, .flac</li><li>Archives: .zip, .rar., .tar, .gzip</li><li>Source code: .cpp, .asp, .csh, .class, .java, .lua</li><li>Database: .db, .sql
    
    Email: .eml
    
    Certificate: .pem
    
    
    **NOTE:**  "the executable will traverse the “/Users” and “/Volumes” directories, encrypt all files under “/Users”, and encrypt all files under “/Volumes” which have certain file extensions."

Typically the encryption starts after 3 days of being infected, but there may be more aggressive variants out there.

Due to [the above](<https://macmule.com/2016/03/07/keranger-ransomware-an-attempt-at-detection-removal-via-the-jss/#Detection>), detecting the app in only /Applications/ is not enough.

## Won't FileVault2 help?

Nope.

[FileVault2](<https://support.apple.com/en-gb/HT204837>) is full volume encryption & the volumes are unlocked when a user logs in, which means that the files are still vulnerable to this.

[FileVault2](<https://support.apple.com/en-gb/HT204837>) is not an anti-malware tool.

# The Method

So the below is a breakdown of the script I wrote to try & detect & remove KeRanger.

## Active EA

This is a script to be run as an EA, it's an ['Active-EA'](<https://macmule.com/2015/11/06/ad-users-losing-admin-rights-when-off-the-domain/#Active_EA>) & will have a value when something has been found or done.

I took this approach to then be able to setup a [Smart Group](<http://docs.jamfsoftware.com/9.82/casper-suite/administrator-guide/Smart_Computer_Groups.html>) with the JSS notifying of any changes to group & keeping things self contained.

## Smart Group

Below is an example of the [Smart Group's](<http://docs.jamfsoftware.com/9.82/casper-suite/administrator-guide/Smart_Computer_Groups.html>) scope:

[![Screenshot 2016-03-07 15.32.21](/assets/images/2016/03/Screenshot-2016-03-07-15.32.21.png)](</assets/images/2016/03/Screenshot-2016-03-07-15.32.21.png>)

## Logging

The script logs it's actions to /Library/Logs/KeRanger-Remove.log, these are timestamped with the logs contents being read into the EA as per:

![Screenshot 2016-03-07 15.36.01](/assets/images/2016/03/Screenshot-2016-03-07-15.36.01.png)

# Gimme some main

I'll now run through the scripts main block, step by step to advise what it's doing & why.

## RUN_TIME

This returns the time that the EA was run, this is used for some date comparisons later on.

## LOG_FILE_PATH

The path of the log file mentioned above.

## logging.basicConfig

This configures the logging for the EA.

## os.system('killall -9 kernel_service')

The script kills the 'kernel_service' process, no fancy checks to see if it's running.

![Screen Shot 2016-03-06 at 23.59.17 2](/assets/images/2016/03/Screen-Shot-2016-03-06-at-23.59.17-2.png)

## first_run()

This function checks to see if the log file for the EA exists, if it does not it enables Automatic Checking in SoftwareUpdate.plist & then tries to update XProtect via:

`softwareupdate --background-critical`

The log file check is so that the EA only enables the automatic check once in case it's wanted to be removed later, but you really [shouldn't disable it.](<https://macops.ca/os-x-admins-your-clients-are-not-getting-background-security-updates>)

Enabling this does bring the software update nags though but is the only way to [update XProtect:](<https://macops.ca/os-x-admins-your-clients-are-not-getting-background-security-updates>)

![Screen Shot 2016-03-07 at 00.15.22](/assets/images/2016/03/Screen-Shot-2016-03-07-at-00.15.22.png)

## user_kernel_time()

This will check each account in for /Users/*/Library/.kernel_time, if found gets encryption time from within the file & calculates 3 days from that.

The compare the date in 3 days from the time in the file against the value of RUN_TIME & will log if the EA thinks that the User might have had some files encrypted.

This is a bit of guess work though.

Lastly, it deletes the /Users/*/Library/.kernel_time files.

## user_kernel_pid()

Check for /Users/*/Library/.kernel_pid, if found gets the pid & kills the process & deletes the file.

![Screen Shot 2016-03-07 at 00.05.00](/assets/images/2016/03/Screen-Shot-2016-03-07-at-00.05.00.png)

The above is a Composer snapshot taken after infecting my VM.

## get_transmission_apps()

Checks for all Transmission apps, gets version & if 2.90 checks for General.rtf file within the app bundle. If found deletes app bundle.

Only some copies of 2.90 were affected & there are some perfectly safe copies of 2.90 out there so no need to delete them.

## get_transmission_dmgs()

Checks for DMGs named 'Transmission*.dmg' & re-quarantines, this coupled with this means that previously opened versions of the app that are infected will be blocked by XProtect (as long as clients can get the [needed config-data](<https://macops.ca/os-x-admins-your-clients-are-not-getting-background-security-updates>)).

![Screen Shot 2016-03-07 at 02.04.51](/assets/images/2016/03/Screen-Shot-2016-03-07-at-02.04.511.png)

The above is what you'll see when trying to launch an affected app from a DMG that has been re-quarantined.

Yep the dates a bit back to the future past, but it works.

## MOD_DATE

This is the date that the log file was modified.

## if date.today() == MOD_DATE.date()

If the log file was modified today, it's contents are read into the EA.

# The Script

The script should display below, but can be found [here](<https://github.com/macmule/JSS-Extension-Attributes/blob/master/KeRanger-Remove.py>).

# Acknowledgements

Thanks to the team at [Palo Alto](<http://researchcenter.paloaltonetworks.com/2016/03/new-os-x-ransomware-keranger-infected-transmission-bittorrent-client-installer/>) for their great post & many folks in the [MacAdmins.org Slack](<http://macadmins.org>) for the pointers.

# Next Steps

Really, we should have clients regularly [pulling config-data](<https://macops.ca/os-x-admins-your-clients-are-not-getting-background-security-updates>) for things from Apple. Despite the [recent issue ](<https://macmule.com/2016/02/28/ethernet-connection-on-some-macs-stops-working-after-a-recent-update/>)with a bad update from Apple.

![Screen Shot 2016-03-07 at 00.14.34](/assets/images/2016/03/Screen-Shot-2016-03-07-at-00.14.34.png)

# Transmission.app

![Screen Shot 2016-03-06 at 23.57.49 2](/assets/images/2016/03/Screen-Shot-2016-03-06-at-23.57.49-2.png)

If you deploy Transmission to your Macs, update them to 2.92 ASAP, being mindful of the [AutoPKG recipe](<https://macmule.com/2016/03/07/keranger-ransomware-an-attempt-at-detection-removal-via-the-jss/#AutoPKG>) you may use.

# Removal From Smart Group

To remove a client from the Smart Group, remove from the Mac any Transmission DMG's & then empty the contents of the log file, then run recon.

They will only be re-added to the smart group if something triggers one of [the above actions](<https://macmule.com/2016/03/07/keranger-ransomware-an-attempt-at-detection-removal-via-the-jss/#Gimme_some_main>) which are then logged.
