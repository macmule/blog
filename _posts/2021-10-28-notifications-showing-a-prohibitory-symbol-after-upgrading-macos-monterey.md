---
layout: single
title: "Notifications showing a prohibitory symbol after upgrading to macOS Monterey"
date: 2021-10-28 19:02:12
header:
  teaser: /assets/images/2021/10/Screenshot-2021-10-28-at-10.46.02.png
categories:
  - "Errors"
tags:
  - "monterey"
  - "notifier"
---

![](/assets/images/2021/10/Screenshot-2021-10-28-at-10.46.02.png)

After upgrading to macOS Monterey, you might see notifications like the above.

If so, the simple solution is to logout and then back in (or restart) or alternatively to restart the Notification Center via:

`/usr/bin/killall NotificationCenter`

This seems to correct things, without any deeper delving into the issue.

Many thanks for [@nstrauss](https://macadmins.enterprise.slack.com/team/U0L3ZMU8L) and [@Tyler](https://macadmins.enterprise.slack.com/team/U0G3EG831) Sparr for mentioning this on the [macadmins slack](<https://macadmins.slack.com/archives/C016TM14R7A/p1635200198002200>), and raising an issue for [Notifier too.](<https://github.com/Jamf-Concepts/Notifier/issues/16>)
