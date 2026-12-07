---
layout: single
title: "The \"Local Items\" Keychain In Mavericks"
date: 2014-03-30 02:49:09 
header:
  teaser: /assets/images/2014/03/Screen-Shot-2014-03-29-at-11.21.15-PM.png
categories:
  - "Musing"
tags:
  - "10.9"
  - "Active Directory"
  - "ADPassMon"
  - "Keychain"
---

**UPDATE:** My fork of ADPassMon has now been merged with main & many changes have been made, for more information follow this [link.](<https://macmule.com/projects/adpassmon/>)

![Screen Shot 2014-03-29 at 11.21.15 PM](/assets/images/2014/03/Screen-Shot-2014-03-29-at-11.21.15-PM.png)

The "Local Items" keychain is something that you may have the misfortune of running into when changing passwords via an external directory service due to password expiry or a using forgetting their passwords in Mavericks.

I spent some time tackling it when [forking ADPassMon ](<https://macmule.com/projects/adpassmon/>)to not only update Users passwords not via the pref pane, just through ADPassMon, & then also updating the users keychain password.

Below are my observations on the new keychain.



<!--more-->

 

# "Local Items" Keychain? Never heard of it.

Probably not, but I'm sure you've heard of [iCloud Keychain](<https://www.apple.com/uk/support/icloud/keychain/>), this new "Local Items" keychain appears to be where password items that can be synced via the iCloud Keychain are kept (alongside them residing in the Login Keychain if created on the Mac).

# So this "Local Items" keychain is just like the login keychain?

Not exactly.

On a Mac running 10.9, open Keychain Access. Below the login keychain you should see the "Local Items" Keychain.

[![Keychain Access](/assets/images/2014/03/Keychain-Access.png)](</assets/images/2014/03/Keychain-Access.png>)

If you click the  "Local Items" keychain you may see it populated with various password items, if using iCloud Keychain this will also include passwords saved on other devices connected to your iCloud account.

[![Untitled 2](/assets/images/2014/03/Untitled-2.png)](</assets/images/2014/03/Untitled-2.png>)

If you navigate to ~/Library/Keychains/ you'll notice there is a sub folder which is named like: "_A8F5E7B8-CEC1-4479-A7DF-F23CB076C8B8"_

This is actually the Macs UUID, which you can get via the below:
    
    
    system_profiler SPHardwareDataType | grep 'Hardware UUID' | awk '{print $3}

[![Screen Shot 2014-03-30 at 12.05.54 AM](/assets/images/2014/03/Screen-Shot-2014-03-30-at-12.05.54-AM.png)](</assets/images/2014/03/Screen-Shot-2014-03-30-at-12.05.54-AM.png>)

Within this folder you'll see keychain-2.db, this is the actual "Local Items" keychain itself. It's an SQLLite DB with contents that are obfuscated via some method.

# So it just updates with the login keychain?

Again, not exactly.

When a users password changes, if they know their old password then things will be fine. They can update both the login & the "Local Items" keychain passwords either when updating their password via the "Users & Groups" pref pane or if using a network login, they can update via the login window.

# Great if a user remembers their old password. But if I had a £ for every Keychain call...

I think anyone supporting Macs in an environment with expiring/changing passwords would say the same. This is where the "Local Items" keychain becomes a pain.

When prompted to update a keychains password, the user may click "Update Keychain Password"

![Remote Desktop Picture 29 March 2014 22.48.27 GMT](/assets/images/2014/03/Remote-Desktop-Picture-29-March-2014-22.48.27-GMT-1024x819.png)

This should then give a prompt to unlock the "login" keychain.

[![Remote Desktop Picture 29 March 2014 22.53.18 GMT](/assets/images/2014/03/Remote-Desktop-Picture-29-March-2014-22.53.18-GMT-1024x819.png)](</assets/images/2014/03/Remote-Desktop-Picture-29-March-2014-22.53.18-GMT.png>)

If the user has forgotten the keychain password, they will then receive prompts to unlock the login keychain.

[![Screen Shot 2014-03-29 at 10.57.24 PM](/assets/images/2014/03/Screen-Shot-2014-03-29-at-10.57.24-PM.png)](</assets/images/2014/03/Screen-Shot-2014-03-29-at-10.57.24-PM.png>)

Familiar enough. We use Keychain Minder to then prompt the users to assist with the users updating, unlocking or creating a new login keychain.

[Keychain Minder](<http://derflounder.wordpress.com/2012/07/06/keychain-minder/>) has been a great aide with this familiar issue over the years, & still works if the user knows their old keychain password.

But when trying to create a new keychain, you'll again be asked for the "Local Items" keychains password:

[![Screen Shot 2014-03-29 at 11.08.27 PM](/assets/images/2014/03/Screen-Shot-2014-03-29-at-11.08.27-PM.png)](</assets/images/2014/03/Screen-Shot-2014-03-29-at-11.08.27-PM.png>)

If the password is not known, (& by now it is likely the user doesn't now their "Local Items" keychains password), then Keychain Minder will error:

[![Screen Shot 2014-03-29 at 11.08.48 PM](/assets/images/2014/03/Screen-Shot-2014-03-29-at-11.08.48-PM.png)](</assets/images/2014/03/Screen-Shot-2014-03-29-at-11.08.48-PM.png>)

But the pain doesn't stop there. If you the go back into Keychain Access you'll notice that there is no longer a login keychain, just the locked "Local Items" keychain.

[![Screen Shot 2014-03-29 at 10.12.03 PM](/assets/images/2014/03/Screen-Shot-2014-03-29-at-10.12.03-PM.png)](</assets/images/2014/03/Screen-Shot-2014-03-29-at-10.12.03-PM.png>)

If the user then tries to save a password in an app like Safari, they'll be advised that no keychain can be found & asked to create a new one:

[![Screen Shot 2014-03-29 at 11.20.45 PM](/assets/images/2014/03/Screen-Shot-2014-03-29-at-11.20.45-PM.png)](</assets/images/2014/03/Screen-Shot-2014-03-29-at-11.20.45-PM.png>)

The user will then be prompted to create a new keychain:

[![Screen Shot 2014-03-29 at 11.21.06 PM](/assets/images/2014/03/Screen-Shot-2014-03-29-at-11.21.06-PM.png)](</assets/images/2014/03/Screen-Shot-2014-03-29-at-11.21.06-PM.png>)

One more alert will appear advising that this will delete all their saved passwords:

[![Screen Shot 2014-03-29 at 11.20.58 PM](/assets/images/2014/03/Screen-Shot-2014-03-29-at-11.20.58-PM.png)](</assets/images/2014/03/Screen-Shot-2014-03-29-at-11.20.58-PM.png>)

But, almost immediately after which they'll be asked to unlock the "Local Items" keychain again:

[![Screen Shot 2014-03-29 at 11.21.15 PM](/assets/images/2014/03/Screen-Shot-2014-03-29-at-11.21.15-PM1.png)](</assets/images/2014/03/Screen-Shot-2014-03-29-at-11.21.15-PM1.png>)

If the user then tries to update their password via the Users & Groups pref pane, this seems to complete but no login keychain is created & the "Local Items" keychain is still locked.

Worse still, if the user the logs out or restarts, they are presenting with the prompt to unlock the "Local Items" keychain upon login:

[![Remote Desktop Picture 29 March 2014 23.22.26 GMT](/assets/images/2014/03/Remote-Desktop-Picture-29-March-2014-23.22.26-GMT-1024x819.png)](</assets/images/2014/03/Remote-Desktop-Picture-29-March-2014-23.22.26-GMT.png>)

# So what's the solution?

Sadly, when using the security create-keychain command in on it's own to create a new keychain the issue persists. (This is probably the same method employed by Keychain Minder to create new keychains).

In attempting to tackle this issue, I came to the conclusion that some daemon (identityservicesd or securityd) was somehow caching the "Local Items" keychain. Unloading & reloading those daemons was not an option as not all companies will allow their users to be Administrators, & felt too much like a hack for me to proceed with. But I did find an [Apple kb article](<http://support.apple.com/kb/TS5362>), that details how to stop the "Local Items" keychain prompts.

The above helped me to come to a solution in my [forked ADPassMon](<https://macmule.com/projects/adpassmon/>), when launched it can check to see if the login.keychain is locked:

[![Screen Shot 2014-03-30 at 02.13.56](/assets/images/2014/03/Screen-Shot-2014-03-30-at-02.13.56.png)](</assets/images/2014/03/Screen-Shot-2014-03-30-at-02.13.56.png>)

If the users selects "Create New Keychain" they are then prompted to restart:

[![Screen Shot 2014-03-30 at 02.27.25](/assets/images/2014/03/Screen-Shot-2014-03-30-at-02.27.25.png)](</assets/images/2014/03/Screen-Shot-2014-03-30-at-02.27.25.png>)

The below code snippet of from ADPassMon, in order to resolve this issue I am doing the following:

  1. Getting the Macs UUID
  2. Emptying the folder containing the "Local Items" keychain.
  3. Deleting the login.keychain
  4. Restarting so the daemon processes can do what they need at the next login to create new login & local items keychains.



I hope this has been helpful, & please check out [ADPassMon.](<https://macmule.com/projects/adpassmon/>)
