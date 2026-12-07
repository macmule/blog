---
layout: single
title: "Getting Java 6 working on a Mac that has only had Java 7 installed"
date: 2013-02-19 00:00:28 
header:
  teaser: /assets/images/2021/11/AppleJava6.png
categories:
  - "How to"
tags:
  - "Java6"
  - "Java7"
  - "OSX"
  - "Scripting"
---

[![](/assets/images/2021/11/AppleJava6.png)](</assets/images/2021/11/AppleJava6.png>)

We're in the midst of rolling out a new image to our macs on 10.8.2. Historically Java has not been needed but we added the latest Java 7 update as a matter of course, but post-rollout people now require Java 6 (how often does that happen?).

This new requirement came in just after Apple disabled Java 6 on 10.7+ Macs (as detailed a little here: [http://managingosx.wordpress.com/2013/01/31/disabled-java-plugins-xprotect-updater/ ](<http://managingosx.wordpress.com/2013/01/31/disabled-java-plugins-xprotect-updater/>)).

[Greg Neagle](<http://managingosx.wordpress.com>) & [Rich Trouton](<http://derflounder.wordpress.com>) have several solutions in re-enabling the various parts needed to get Java 6 working (however they required an order which I was not following Java 6 had never been installed as part of my image.



<!--more-->

 

[Greg Neagle](<http://managingosx.wordpress.com>) & [Rich Trouton](<http://derflounder.wordpress.com>) have both kindly allowed me to link their respective solutions & amalgamate them into the script linked below, the pre-reqs are to have a mac with Java 7 then install [Java 6](<http://support.apple.com/kb/DL1572>).

Once done, running the below should end up with Java 6 being re-enabled (once all browsers have been relaunched).

Thanks to [Greg Neagle](<http://managingosx.wordpress.com>) & [Rich Trouton](<http://derflounder.wordpress.com>) again for allowing me to use their work!
