---
layout: single
title: "Faffing About With csrutil"
date: 2015-09-21 22:39:27 
header:
  teaser: /assets/images/2015/09/el-cap-ship-date-demo-100613417-large970.idge_.png
categories:
  - "Musing"
tags:
  - "10.11"
  - "csrutil"
  - "NetBoot"
  - "sip"
---

![el-cap-ship-date-demo-100613417-large970.idge](/assets/images/2015/09/el-cap-ship-date-demo-100613417-large970.idge_.png)

At Apple's [recent event,](<http://www.apple.com/apple-events/september-2015/>) the release date for the next release of OS X (El Capitan) was "leaked" in the above shown email.

Not only is this release going to be the most magical since the last one, it's main focus seems to be on performance & security. The latter of which will affect us admins, especially System Integrity Protection (read: SIP).

This post will try to explain one way SIP may affect you, & possibly how to prepare.



<!--more-->

 

# System Integrity Protection

Apple has some documentation on SIP [here](<https://developer.apple.com/library/prerelease/mac/documentation/Security/Conceptual/System_Integrity_Protection_Guide/Introduction/Introduction.html#//apple_ref/doc/uid/TP40016462-CH1-DontLinkElementID_15>), the key concepts of which can be found below:

  * [System Locations Cannot Be Written To](<https://developer.apple.com/library/prerelease/mac/documentation/Security/Conceptual/System_Integrity_Protection_Guide/FileSystemProtections/FileSystemProtections.html#//apple_ref/doc/uid/TP40016462-CH2-SW1>)
  * [System Processes Cannot Be Attached To](<https://developer.apple.com/library/prerelease/mac/documentation/Security/Conceptual/System_Integrity_Protection_Guide/RuntimeProtections/RuntimeProtections.html#//apple_ref/doc/uid/TP40016462-CH3-SW1>)
  * [Kernel Extensions Must Be Signed](<https://developer.apple.com/library/prerelease/mac/documentation/Security/Conceptual/System_Integrity_Protection_Guide/KernelExtensions/KernelExtensions.html#//apple_ref/doc/uid/TP40016462-CH4-SW1>)
  * [System Integrity Protection Is Configured On Recovery OS](<https://developer.apple.com/library/prerelease/mac/documentation/Security/Conceptual/System_Integrity_Protection_Guide/ConfiguringSystemIntegrityProtection/ConfiguringSystemIntegrityProtection.html#//apple_ref/doc/uid/TP40016462-CH5-SW1>)



Rich Trouton has a great post on the first key concept, & that can be found [here](<https://derflounder.wordpress.com/2015/09/14/system-integrity-protection-and-the-end-of-xprotect-management-for-browser-plug-ins/>), it's the last concept that I'm going to go into more detail in this post.

# NetBooting and System Integrity Protection

As Rich Trouton (again) has [blogged & noted](<https://derflounder.wordpress.com/2015/09/05/netbooting-and-system-integrity-protection/>), Apple have taken the unusual & welcome step of releasing a KB article on the changes in 10.11 in the KB (despite some confusion on the KB): [Prepare for NetBoot, NetInstall, and NetRestore requirements in OS X El Capitan.](<https://support.apple.com/en-gb/HT205054>)

Rich has an awesome image to depict whether or not this will affect you:

![](https://derflounder.files.wordpress.com/2015/09/sip_psa-001.png?w=1024&h=768)

# Chicken & Egg

So, if you need to NetBoot your clients via the [bless](<https://developer.apple.com/library/mac/documentation/Darwin/Reference/ManPages/man8/bless.8.html>) command how &/or when can you add a trusted NetBoot server to the Macs whitelist & where is this record kept?

## How?

The below command can be run when booted from a 10.11 Recovery Partition & when booted into a 10.11 NetInstall & NetRestore, (a 10.11 NetBoot may well work too, but i've not tested yet).
    
    
    csrutil netboot add <address>

To get a list of the whitelisted address enter:
    
    
    csrutil netboot list

The issue comes in that if you need to use bless to NetBoot a Mac, then you'll need to first boot the Mac into the Recovery Partition & then add the netboot servers to the whitelist.

## Where?

The whitelist is then written to the booted Macs [NVRAM](<https://en.wikipedia.org/wiki/Non-volatile_random-access_memory>), which is Non-Volatile until you [reset it.](<https://support.apple.com/en-gb/HT204063>)

That's not a particularly uncommon troubleshooting technique, & will then undo the hard work you put into whitelisting your NetBoot servers.

# Less Faff More NetBooting

So rather than faffing around with csrutil, what other options are there? Well, there are two alternatives:

  1. Move your NetBoot Servers onto the same VLAN as your NetBooting clients
  2. Add IP Helpers.



The 1st option is probably the most drastic & could possibly be logistically unfeasible, & the latter is the one that seemingly makes network admins panic.

## IP Helpers

[IP Helper addresses](<https://msdn.microsoft.com/en-us/library/windows/desktop/aa365798\(v=vs.85\).aspx>) are used within environments for things such as DHCP, NetBoot & PXE.

The fact that the IP Helpers are used for DHCP is what seems to make network admins get all twitchy.

However, IP Helpers can be put in place for both DHCP & NetBoot. The below is somewhat the process involving those when NetBooting a Mac:

  * The NetBooting Mac makes both a DHCP & BSDP Discover ([BSDP stands for Boot Service Discovery Protocol).](<https://en.wikipedia.org/wiki/Boot_Service_Discovery_Protocol>)
  * The DHCP server responds with the clients DHCP Discover with an IP address (the Offer).
  * The Mac responds to DHCP server the Offer with a Request to be allocated the address Offered.
  * The DHCP server then Acknowledges the Request.
  * The NetBoot server responds to the BSDP Discover, Informing the client of the available images.
  * The Mac Acknowledges the Information from the NetBoot server &
  * The Mac then Selects a NetBoot image to boot from.



The above is "kind of" right, it's been cobbled together mostly from this [Mike Bombich article](<https://static.afp548.com/mactips/netboot.html>). But the important take aways are:

  1. NetBoot is not DHCP.
  2. DHCP & NetBoot can be run the on same network, they will both be sent the Discover requests but will only answer the requests for the service they are offering (DHCP will only answer to DHCP, NetBoot will only answer to NetBoot).



If you Network Admins prefer more diagrams, Parallels also have [this KB.](<http://kb.parallels.com/en/118518>)

## Less Faff, More NetBooting

With the IP Helpers in place, Mac clients will send their BSDP Discover requests via to the addresses defined in the IP Helpers without needing any whitelisting.

So, if resetting NVRAM is a thing you do regularly & you currently need to use the bless command to NetBoot.. IP Helpers can greatly simplify the process.

Also, as if you're using either [AutoCasperNBI](<https://macmule.com/projects/autocaspernbi/>) or [AutoImagrNBI](<https://macmule.com/projects/autoimagrnbi/>) neither of those will help a 10.11 client NetBoot to a server requiring whitelisting in the 1st instance. The solution? IP Helpers.
