---
layout: single
title: "Jamf Pro 10.28.0 and Apple APNs changes"
date: 2021-03-17 22:43:25 
header:
  teaser: /assets/images/2021/03/notifications-128x128_2x.png
categories:
  - "Info"
tags:
  - "APNs"
  - "Apple"
  - "Jamf Pro"
---

![](/assets/images/2021/03/notifications-128x128_2x.png)

As forewarned by [Apple](<https://developer.apple.com/news/?id=c88acm2b>), [Richard Purves](<https://www.richard-purves.com/2018/06/26/2018-apns-changes/>) and recently one of my [dataJAR colleagues Richard Mallion](<https://datajar.co.uk/upcoming-changes-to-apple-push-notification-service-apns-protocol/>), Apple is making a change to APNs on March 31, 2021.

As detailed within the [dataJAR blog post](<https://datajar.co.uk/upcoming-changes-to-apple-push-notification-service-apns-protocol/>), this change is between MDM servers and Apple and not managed devices.

Since [Jamf Pro 10.23.0](<https://docs.jamf.com/10.23.0/jamf-pro/release-notes/What's_New.html>), there has been a toggle to enable this change to HTTP/2 for APNs communication. 

However with [Jamf Pro 10.28.0](<https://docs.jamf.com/10.28.0/jamf-pro/release-notes/What's_New.html>) release earlier this week, Jamf Pro will default to HTTP/2 and if you're self hosting Jamf Pro this release will flip over the APNs communication to use HTTP/2.

If you're Jamf Cloud, then this change has already been made for you.

So, this short post is just to bring attention to this change for those that need it.

And if you'd like to know more, for more info see the aforementioned [blog post on the dataJAR blog](<https://datajar.co.uk/upcoming-changes-to-apple-push-notification-service-apns-protocol/>).
