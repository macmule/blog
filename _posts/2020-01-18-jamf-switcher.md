---
layout: single
title: "Jamf Switcher"
date: 2020-01-18 22:19:07 
header:
  teaser: /assets/images/2020/01/Jamf-Switcher-256x256-1.png
categories:
  - "Project"
tags:
  - "Jamf Switcher"
  - "JNUC2019"
---

![](/assets/images/2020/01/Jamf-Switcher-256x256-1.png)

During our [JNUC 2019](<https://macmule.com/2020/01/05/datajar-mobi-a-story-of-jamf-and/>) talk, another item [James](<https://www.linkedin.com/in/jamesridsdale>) & I detailed was how we at [dataJAR](<https://datajar.co.uk>) easily switch between the 100+ Jamf Pro instances we host.

Enter [Jamf Switcher](<https://marketplace.jamf.com/details/jamf-switcher/>), the app to bring the word faff to the Jamf Marketplace!

For details on how this came to be, see below.



<!--more-->

 

## Evolution

As with the best ideas, this has evolved over time & through the hands of different folks.

In the beginning, [James](<https://www.linkedin.com/in/jamesridsdale>) created [Self Service Bookmarks](<https://docs.jamf.com/jamf-pro/administrator-guide/Jamf_Self_Service_for_macOS_Bookmarks.html>) for each Jamf Pro instance. Which we'd select to launch an internet browser to the Jamf Pro URL.

Soon after joining [dataJAR](<https://datajar.co.uk>) , I built the 1st iteration of [Jamf Switcher](<https://marketplace.jamf.com/details/jamf-switcher/>). 

This was an AppleScript app which iterated over the [Self Service Bookmarks](<https://docs.jamf.com/jamf-pro/administrator-guide/Jamf_Self_Service_for_macOS_Bookmarks.html>) & then presented their data in a list. 

With a URL clicked on, a Finder window launched allowing you to open the required Jamf Pro application, which would then have the needed Jamf Pro instances URL defined. 

However, you'd need to use the [Self Service Bookmarks](<https://docs.jamf.com/jamf-pro/administrator-guide/Jamf_Self_Service_for_macOS_Bookmarks.html>) to launch the URL's in a browser.

Not long after [Richard](<https://www.linkedin.com/in/richardmallion/>) joined [dataJAR](<https://datajar.co.uk>), he revised this again & rewrote [Jamf Switcher](<https://marketplace.jamf.com/details/jamf-switcher/>) as a Swift app which would iterate over the the same Self Service Bookmarks but in a tenth of the time of what my [Jamf Switcher](<https://marketplace.jamf.com/details/jamf-switcher/>) AppleScript app took. 

This version also brought a search function, as well as an option to either open the URL in your internet browser or launch a Jamf Pro application.

[Self Service Bookmarks](<https://docs.jamf.com/jamf-pro/administrator-guide/Jamf_Self_Service_for_macOS_Bookmarks.html>) are still used to configure the app, the core great idea is there. It's just been built upon some.

## Github

[https://github.com/jamf/Jamf-Switcher](<https://github.com/jamf/Jamf-Switcher/>)

## Alternatives

Other folks have created their own apps which reach the same end goal:

  * [JamfProSwitcher](<https://github.com/ninxsoft/JamfProSwitcher>)
  * [JSS Switcher](<https://github.com/PhantomPhixer/Phixits/tree/master/JSS%20Switcher>)
  * [Switch JSS](<https://github.com/jason-tratta/SwitchJSS>)
