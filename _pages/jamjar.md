---
layout: single
title: "jamJAR"
date: 2017-04-16 21:45:57 
header:
  teaser: /assets/images/2017/04/jamJAR.png
---

![jamjar](/assets/images/2017/04/jamJAR.png) [jamJAR](<https://github.com/dataJAR/jamJAR>) is a solution that applies out of the box thinking & lean methodologies to macOS "patch management". It was written for by us at [dataJAR](<https://www.datajar.co.uk>) for our jamf|MSP customers on our [datajar.mobi platform](<https://www.datajar.co.uk/what-we-do/datajar-mobi/>). In short, [jamJAR](<https://github.com/dataJAR/jamJAR>) works in the following way: 

  * [AutoPKG](<https://github.com/autopkg/autopkg>) populates a [Munki repo](<https://github.com/munki/munki>) with PKGs.
  * Jamf updates clients [local-only manifest](<https://www.google.co.uk/url?sa=t&rct=j&q=&esrc=s&source=web&cd=1&cad=rja&uact=8&ved=0ahUKEwixsPeL6qnTAhVIIMAKHYP4Bc0QFggkMAA&url=https%3A%2F%2Fosxdominion.wordpress.com%2F2017%2F01%2F09%2Flocal-only-manifests-in-munki%2F&usg=AFQjCNFy9yKC8FZbkSX_UM3yHU9oXpuA8w>) via [jamJAR policy script](<https://github.com/dataJAR/jamJAR/blob/master/script/jamJAR.py>) & Jamfs policy mechanism.
  * When amending a clients [local-only manifest](<https://www.google.co.uk/url?sa=t&rct=j&q=&esrc=s&source=web&cd=1&cad=rja&uact=8&ved=0ahUKEwixsPeL6qnTAhVIIMAKHYP4Bc0QFggkMAA&url=https%3A%2F%2Fosxdominion.wordpress.com%2F2017%2F01%2F09%2Flocal-only-manifests-in-munki%2F&usg=AFQjCNFy9yKC8FZbkSX_UM3yHU9oXpuA8w>) the [jamJAR policy script](<https://github.com/dataJAR/jamJAR/blob/master/script/jamJAR.py>) will run [Munki](<https://github.com/munki/munki>).
  * Depending on [various criteria being met](<https://github.com/dataJAR/jamJAR/wiki/jamJAR-Preferences>), notifications can then be displayed to the client & these are from [jamJAR's postflight](<https://github.com/dataJAR/jamJAR/blob/master/postflight/postflight>) & the text is manageable via [jamJAR's preferences.](<https://github.com/dataJAR/jamJAR/wiki/jamJAR-Preferences>)

Examples of the default notifications can be seen below, & for more information please see the projects [wiki.](<https://github.com/dataJAR/jamJAR/wiki>) ![jamjar-installed](/assets/images/2017/04/jamJAR-installed.png) ![jamjar-latest](/assets/images/2017/04/jamJAR-latest.png) ![jamjar-pending](/assets/images/2017/04/jamJAR-pending.png)![jamjar-noupdates](/assets/images/2017/04/jamJAR-noupdates.png)
