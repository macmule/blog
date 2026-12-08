---
layout: single
title: "jamJAR"
date: 2017-04-16 21:45:57
header:
  teaser: /assets/images/2017/04/jamJAR.png
---

![jamjar](/assets/images/2017/04/jamJAR.png)

[jamJAR](https://github.com/dataJAR/jamJAR) is a macOS patch management solution combining [AutoPKG](https://github.com/autopkg/autopkg), [Munki](https://github.com/munki/munki) and Jamf Pro. Written at [dataJAR](https://www.datajar.co.uk) for jamf\|MSP customers, it applies lean methodologies to streamline software deployment and patch management. It works in the following way:

* [AutoPKG](https://github.com/autopkg/autopkg) populates a [Munki repo](https://github.com/munki/munki) with PKGs.
* Jamf updates clients [local-only manifest](https://osxdominion.wordpress.com/2017/01/09/local-only-manifests-in-munki/) via [jamJAR policy script](https://github.com/dataJAR/jamJAR/blob/master/script/jamJAR.py) & Jamf's policy mechanism.
* When amending a client's local-only manifest the [jamJAR policy script](https://github.com/dataJAR/jamJAR/blob/master/script/jamJAR.py) will run [Munki](https://github.com/munki/munki).
* Depending on [various criteria being met](https://github.com/dataJAR/jamJAR/wiki/jamJAR-Preferences), notifications can be displayed to the client via [jamJAR's postflight](https://github.com/dataJAR/jamJAR/blob/master/postflight/postflight), with text manageable via [jamJAR's preferences](https://github.com/dataJAR/jamJAR/wiki/jamJAR-Preferences).

Examples of the default notifications can be seen below. For more information see the project [wiki](https://github.com/dataJAR/jamJAR/wiki).

![jamjar-installed](/assets/images/2017/04/jamJAR-installed.png)

![jamjar-latest](/assets/images/2017/04/jamJAR-latest.png)

![jamjar-pending](/assets/images/2017/04/jamJAR-pending.png)

![jamjar-noupdates](/assets/images/2017/04/jamJAR-noupdates.png)
