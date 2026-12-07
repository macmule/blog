---
layout: single
title: "Change Screenshot Location From Self Service With GUI Prompt"
date: 2013-07-13 23:03:04 
header:
  teaser: /assets/images/2013/07/Self-Service.png
categories:
  - "How to"
tags:
  - "Applescript"
  - "Scripting"
  - "Self Service"
---

[![](/assets/images/2013/07/Self-Service.png)](</assets/images/2013/07/Self-Service.png>)

A part of some of our users workflows includes them taking multiple screenshots. They take said screenshots via the keyboard commands & as they do this largely in bulk on a project by project basis they asked for a way to change the folder that screenshots go to from ~/Desktop to a location of their choice.

Below is my solution to this request.



<!--more-->

 

# Solution

The solution is the below script, which when run via Self Service should prompt the logged in user for the new location to save the screenshots too:

[![SCREENSHOT PROMPT](/assets/images/2013/07/screenshot-prompt.png)](</assets/images/2013/07/screenshot-prompt.png>)

# Script
