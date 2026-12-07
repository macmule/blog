---
layout: single
title: "Managing Apple Software Update Server Across Multiple Servers 10.5/10.6/10.7"
date: 2011-08-23 17:10:20 
header:
  teaser: /assets/images/2015/11/SoftwareUpdate.png
categories:
  - "How to"
tags:
  - "10.5"
  - "10.6"
  - "10.7"
  - "OSX Server"
  - "Software Update"
---

U**PDATE:** For 10.8+ see: [Managing Apple Software Update Server Across Multiple Servers 10.8+.](<https://macmule.com/2013/12/16/managing-apple-software-update-server-across-multiple-servers-10-8/>)

[![](/assets/images/2015/11/SoftwareUpdate.png)](</assets/images/2015/11/SoftwareUpdate.png>)

An internal Apple Software Update Server (ASUS) allows administrators to control what software updates client computers download etc.. more information about this service can be found [here.](<http://images.apple.com/server/macosx/docs/L355781B_SoftwrUdt_TB.pdf>)

This all works great, but the initial setup requires you to manually tick each update to enable it to be downloaded.

This can be a bit of a pain especially when managing mulitple servers.

The following post advises on how to setup a Master ASUS with other servers Replicating the enabled updates. Saving the Admin time when setting up new servers & allowing central management.



<!--more-->

 

# Documentation

Apple has a support document on this [here](<http://support.apple.com/kb/HT3765>) & there is also a post from Apple discussions that advises how to setup a 10.5 ASUS to serve 10.6 updates [here.](<http://discussions.apple.com/thread.jspa?threadID=2169042&tstart=1>)

# Setting up Master Apple Software Server

  1. Enable ASUS on the server you wish to use as your Master Apple Software Server & configure as required.
  2. Enable any updates you wish to clients to be able to download.
  3. Test on a client computer.



Easy peasy so far.. nothing out of the norm.

# Cascading your Master Apple Software Update Server

  1. Remote onto an OSX Server you with to use as an ASUS replica.
  2. Stop the Software Update Service.
  3. In Terminal, run the following commands. Replace swupdate.example.com with the URL of the server you want to be the Master Software Update Server.


    
    
    # Backup the original swupd.plist
    sudo cp /etc/swupd/swupd.plist /etc/swupd/swupd.plist.bak
    
    # Change the MetaIndexURL to point to your own SUS (replace swupdate.example.com with your SUS's FQDN).
    sudo /usr/libexec/PlistBuddy -c 'set metaIndexURL http://swupdate.example.com:8088/catalogs.sucatalog' /etc/swupd/swupd.plist

4\. If this server has ran ASUS before, do the following to reset:
    
    
    sudo rm -rf /private/etc/swupd/com.apple.server.swupdate.plist
    sudo rm -rf /private/etc/swupd/com.apple.server.swupdate.plist.previous
    sudo rm -rf /private/var/db/swupd/html/content/downloads/*

5\. Launch Server Admin & connect to the Replica ASUS, select the Software Update service.  
6\. Click on the Setting icon then do the following:  
7\. Tick: “Copy ALL updates from Apple”  
8\. Tick: “Automatically enable copied updates”  
9\. Untick: “Delete outdated software updates”  
10\. Start Software Update Service.  
11\. All updates enabled on the Master ASUS will now be enabled on all Replica ASUS too.

# Replicating 10.6 updates with a 10.5 server

  1. Stop ASUS on the 10.5 replica.
  2. Download <http://swscan.apple.com/content/meta/mirror-config-1.plist> and copy it to /usr/share/swupd/html/content/meta/mirror-config-1.plist
  3. Change it to look like this: (Replace  _swupdate.example.com_ with the URL of the Master Software Update Server).



4\. Open Terminal & run the following command:
    
    
    sudo /usr/libexec/PlistBuddy -c 'set metaIndexURL http://swupdate.example.com:8088/content/meta/mirror-config-1.plist' /etc/swupd/swupd.plist

5\. Start ASUS on the replica & wait for it to download the catalog files in /private/var/db/swupd/html.

6\. Once the catalog files have appeared, create some symbolic links by doing the following:
    
    
    ln -s /usr/share/swupd/html/content/catalogs/index.sucatalog
    ln -s /usr/share/swupd/html/content/catalogs/others/index-leopard.merged-1.sucatalog
    ln -s /usr/share/swupd/html/content/catalogs/others/index-leopard-snowleopard.merged-1.sucatalog

7\. 10.6 updates should now start being downloaded.
