---
layout: single
title: "iMovie, and the iMovie_27_Sep provisioning profile"
date: 2021-03-05 19:46:53 
header:
  teaser: /assets/images/2021/03/Screenshot-2021-03-05-at-18.56.00-1-1024x729.png
categories:
  - "Info"
tags:
  - "iMovie"
  - "Provisioning Profile"
---

![](/assets/images/2021/03/Screenshot-2021-03-05-at-18.56.00-1-1024x729.png)

With the recent release of [iMovie 10.2.3](<https://apps.apple.com/us/app/imovie/id408981434?mt=12>), an additional surprise item is installed, [a provisioning profile](<https://developer.apple.com/support/developer-id/>).

See below for more information on this [provisioning profile](<https://developer.apple.com/support/developer-id/>), and impact.



<!--more-->

 

# What is a Provisioning profile?

![](/assets/images/2021/03/Screenshot-2021-03-05-at-19.15.16-1-1024x305.png)<https://help.apple.com/xcode/mac/current/#/deva899b4fe5>

As per the above, "a provisioning profile is a type of system profile used to launch one or more apps on devices and use certain services."

![](/assets/images/2021/03/Screenshot-2021-03-05-at-19.18.32-1024x168.png)<https://developer.apple.com/support/developer-id/>

So, the provisioning profile is itself a legit item and if you look within many App bundles you'll likely find one, see Google Chrome below, as an example:

![](/assets/images/2021/03/Screenshot-2021-03-05-at-19.20.21-1024x647.png)

So, whilst the installation of the [provisioning profile](<https://developer.apple.com/support/developer-id/>) is a little bit odd, [provisioning profile](<https://developer.apple.com/support/developer-id/>)'s themselves are very common.

# So, what happened?

Simply, someone done goofed.

# Can we remove the profile?

It appears that the profile is safe to delete, but the point of this post is that you shouldn't necessarily worry.

However, the following will return a value if the profile is installed:
    
    
    /usr/bin/profiles list -type provisioning | /usr/bin/grep c9434bc1-de69-4727-85f7-4868f80feed6

And the below, can remove it:
    
    
    /usr/bin/profiles remove -type provisioning -uuid c9434bc1-de69-4727-85f7-4868f80feed6

Together, something like the below could be used to remove the profile if wanted:

And, it's worth mentioning that the above will work on Big Sur too.

# Will Apple fix this?

Who knows?

If the installation of the profile bothers you, then something like the above will work.

If not, I would expect Apple to resolve this somehow.. just not sure when nor 100% sure how.
