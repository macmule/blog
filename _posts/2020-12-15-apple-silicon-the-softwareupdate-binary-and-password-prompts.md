---
layout: single
title: "Apple Silicon, the softwareupdate binary and password prompts"
date: 2020-12-15 22:24:08 
header:
  teaser: /assets/images/2020/12/Screen-Shot-2020-12-15-at-11.10.09-1024x488.png
categories:
  - "Info"
tags:
  - "Silicon"
  - "Software Update"
---

![](/assets/images/2020/12/Screen-Shot-2020-12-15-at-11.10.09-1024x488.png)

With Apple recently releasing [macOS 11.0.1](<https://support.apple.com/en-us/HT211982>), many Mac Admins over at the [MacAdmins.org Slack](<https://www.macadmins.org>) started to see password prompts like the above.

Some digging has revealed that this password prompt is shown when the softwareupdate binary is called, and only on Apple Silicon devices.  
  
Calling the softwareupdate binary is something which we Mac Admins have done for years, and it's likely folks have workflows in place calling the softwareupdate binary which is then triggering this prompt.  
  
So, what's the fix? Short term, don't call the softwareupdate binary on Apple Silicon devices and raise this issue with [Apple.](<http://feedbackassistant.apple.com/>)

Longer term? Unsure. There is still documentation around Apple Silicon devices to be posted by Apple, and until we have documentation we can but guess.
