---
layout: single
title: "jamJAR: Three years on"
date: 2021-01-31 16:27:49 
header:
  teaser: /assets/images/2021/01/jnuc-2020-landing-page-hero-virtual-1-1024x378.jpg
categories:
  - "Talks"
tags:
  - "jamjar"
  - "JNUC"
  - "JNUC2020"
---

![](/assets/images/2021/01/jnuc-2020-landing-page-hero-virtual-1-1024x378.jpg)

During [JNUC 2020](<https://www.jamf.com/events/jamf-nation-user-conference/2020/>), [dataJAR](<https://datajar.co.uk>) gave [a couple of talks.](<https://datajar.co.uk/jamf-nation-user-conference-2020/>)

My talk was titled "jamJAR: Three years on", which detailed the evolution of [jamJAR](<https://macmule.com/projects/jamjar/>) and some changes made with the then soon to be released [version 2.0.](<https://macmule.com/2020/10/31/project-updates-october-2020/>)

Below you'll find a link to the talks video and all other JNUC 2020 videos, a link to the talks GitHub repo and, why this blog post was been delayed.

## The Video

{% include youtube.html id="JGU48-S-unE" %}

## JNUC 2020 Playlist

{% include youtube.html id="videoseries?list=PLlxHm_Px-Ie13bQuJvx8nOPjq8nfn8eDW" %}

## GitHub repo

<https://github.com/macmule/talks/tree/main/jnuc2020>

## Why the delay?

Well, the major functionality change with [jamJAR 2.0](<https://github.com/Jamf-Concepts/jamJAR/wiki/jamJAR-Preferences#notifier_msg_osupdatespending>), was support for [Munki 5's manual Apple Updates.](<https://github.com/munki/munki/wiki/manual-apple-updates-in-Munki-5>)

You can see an example below:

![](https://github.com/Jamf-Concepts/jamJAR/raw/master/images/jamJAR-macosupdates.gif)

However, with Apple silicon has come changes with the [softwareupdate binary as detailed previously.](<https://macmule.com/2020/12/15/apple-silicon-the-softwareupdate-binary-and-password-prompts/>)

This will impact this functionality within Munki (and other tools), which will then impact jamJAR. 

So this functionality might need to be removed, and looking into an alternative (as well as hoping this new behaviour will change), is why the delay in posting this blog post.
