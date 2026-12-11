---
layout: single
title: "Some Mac App Store Apps \"Damaged\" Prompting For \"Redownload\""
date: 2015-11-12 22:40:50
header:
  teaser: /assets/images/2015/11/AppStore-300x300.png
categories:
  - "Errors"
tags:
  - "certificates"
  - "Mac App Store"
---

![AppStore](/assets/images/2015/11/AppStore-300x300.png)

Early today people launching some Mac App Store purchased apps where greeted with errors upon launching them.

This has been pretty [widely reported](<http://www.macrumors.com/2015/11/12/mac-app-store-apps-damaged-expired-receipts-issue/>), & after reading a few other articles I started to panic. After which I wanted to try see how this would affect us Mac admins & if I could help detect affected apps.



<!--more-->



# Finding Affected Apps

The below tweet brought the issue to many people's attention & gave me something I could use to try & detect affected apps:

![Screenshot 2015-11-12 21.45.56](/assets/images/2015/11/Screenshot-2015-11-12-21.45.56.png)

From which I've written the below Extension Attribute that will look for .apps within /Applications/, check to see if they have a Mac App Store receipt & then report back the expiration date of the App Store certificate (which is the first certificate returned from the command above):

This will report back something like this:


    <result>/Applications/AppIcon.app : Nov 11 21:58:01 2015 GMT
     /Applications/Clear.app : Nov 11 21:58:01 2015 GMT
     /Applications/Dash.app : Nov 11 21:58:01 2015 GMT
     /Applications/GarageBand.app : Nov 11 21:58:01 2015 GMT
     /Applications/Keynote.app : Nov 11 21:58:01 2015 GMT
     /Applications/Mactracker.app : Nov 11 21:58:01 2015 GMT
     /Applications/Slack.app : Nov 11 21:58:01 2015 GMT
     /Applications/TextWrangler.app : Nov 11 21:58:01 2015 GMT
     /Applications/Twitter.app : Nov 11 21:58:01 2015 GMT
     /Applications/Xcode.app : Nov 11 21:58:01 2015 GMT
     /Applications/iMovie.app : Nov 11 21:58:01 2015 GMT
    </result>

# The Issue

The issue is that the "App Store Certificate" within some applications expired at:


    Nov 11 21:58:01 2015 GMT

The image below shows the three certificates included within each Mac App Store delivered app's bundle:

![InAppReceipts_2x copy](/assets/images/2015/11/InAppReceipts_2x-copy.png)

Having an expired certificate causes issues with applications that make use of ["Receipt Validation"](<https://developer.apple.com/library/ios/releasenotes/General/ValidateAppStoreReceipt/Introduction.html>).

Not all Mac App Store apps do, but those that are showing error messages like the below on launch post their "App Store Certificate" expiring do:

![Screen Shot 2015-11-12 at 11.59.18 AM](/assets/images/2015/11/Screen-Shot-2015-11-12-at-11.59.18-AM-1024x520.png)

![Screenshot 2015-11-12 18.58.39](/assets/images/2015/11/Screenshot-2015-11-12-18.58.39.png)

It's interesting to note that of the Apple apps I've found to have an expired cert **NONE** have displayed errors like shown above, & so one can assume that in this instance Apple's all about the "do as we say, not as we do".

# Fixing Affected Apps

## One by one

Affected apps can be fixed as advised in the error messages shown above.

Once the above errors are dismissed you'll then should be to login to the App Store:

![Screenshot 2015-11-12 22.08.34](/assets/images/2015/11/Screenshot-2015-11-12-22.08.34.png)

This may download a newer version of the app or download an updated receipt.

After either, re-run the EA & the apps should report a new expiration date:


    Oct 23 19:09:31 2017 GMT

Some people have advise that running the below command has worked for them, then launching the affected apps without having to sign in. I've personally not had much luck.


    killall -KILL storeaccountd

## Turn it off & on again

It seems like another fix people are advising is restarting.

Again, as per the above. This did not work for me with the apps I had that were affected.

I'm guessing that as per the earlier linked article: ["Receipt Validation"](<https://developer.apple.com/library/ios/releasenotes/General/ValidateAppStoreReceipt/Introduction.html>), there are two methods of validation: Local & Network.

Those that are working post restart I'm presuming are using Network based validation. With the act of restarting or performing the above command enough for that action to be performed & the new receipt is then validated.

Any apps that require re-download are probably using Local receipts & therefore requires re-downloading the app to get the new receipt.

## Institutional Apple ID's

If you've used an "Institutional Apple ID" due to reasons such as those that I posted [here](<https://macmule.com/2014/01/23/vpp-2-0-a-question-of-morality/>), & if a restart doesn't resolve this sake then you'll need to get newer versions of the apps & redeploy.

If newer versions are not available, then you will need to launch as above to get the new receipt & repackage the app (the receipt alone might work, but I'd urge caution with that approach).

Otherwise, your users will be prompted to sign in to the Mac App Store as your "Institutional Apple ID". Not good.

[AutoPKGr](<https://github.com/lindegroup/autopkgr>) & the App Store recipes from [Nick McSpadden](<https://github.com/autopkg/nmcspadden-recipes/blob/master/AppStoreApp/AppStoreApp.pkg.recipe>) can greatly speed up the process of packaging the newer version(s) of those Apps & then uploading to your JSS to deploy.

## Uninstalling

One other option, which might be applicable if the apps are not required anymore or you have moved to other deployment methods & can communicate affectively to those affected, that is a bit drastic is to uninstall the App Store apps as per [this guide.](<https://derflounder.wordpress.com/2014/08/17/uninstalling-app-store-apps-from-the-command-line/>)

Any re-installation via the Mac App Store would then have a valid receipt.

## Programatically?

Sadly, I've not found a method to programatically update the receipts.

# Thanks

Thanks to [@bmike](https://macadmins.enterprise.slack.com/team/U04RJLCCK), [@bruienne](https://macadmins.enterprise.slack.com/team/U06A19QQ4), [@ctdawe](https://macadmins.enterprise.slack.com/team/U0533G1MC), [@frogor](https://macadmins.enterprise.slack.com/team/U04QZ64HC) & @mario on the [macadmins.org Slack](<http://macadmins.org>) for helping test & figure the above.
