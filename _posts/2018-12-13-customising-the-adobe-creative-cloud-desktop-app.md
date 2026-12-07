---
layout: single
title: "Customising the Adobe Creative Cloud Desktop App"
date: 2018-12-13 22:13:59 
header:
  teaser: /assets/images/2018/12/CCDA-1.png
categories:
  - "Tips"
tags:
  - "Adobe Creative Cloud Desktop App"
---

![](/assets/images/2018/12/CCDA-1.png)

For a while now, [Adobe has had a documented method](<https://helpx.adobe.com/uk/enterprise/package/help/customize-creative-cloud-app.html>) to manage some of the options with the Adobe Creative Cloud Desktop App.

At [dataJAR](<https://datajar.co.uk>), we have used this successfully for some time. I've just forgotten to post it here. 

Until now! See below.



<!--more-->

 

## What customisations?

In the [Adobe article](<https://helpx.adobe.com/uk/enterprise/package/help/customize-creative-cloud-app.html>), these settings can be managed when creating PKG's in either the Admin Console or Creative Cloud Packager ([RIP](<https://macmule.com/2018/10/15/adobe-creative-cloud-2019-the-death-of-creative-cloud-packager-device-licensing/>)).

The settings shown within that [article](<https://helpx.adobe.com/uk/enterprise/package/help/customize-creative-cloud-app.html>) are also settable post deployment.

So, if you wish to change the settings with the Adobe Creative Cloud Desktop App already installed, we can just change the contents of the below file & then restart the Adobe Creative Cloud Desktop App.
    
    
    /Library/Application Support/Adobe/OOBE/Configs/ServiceConfig.xml

Below are the details around these two options.

### AppsPanel

![](/assets/images/2018/12/ccp-tron-side-by-side-apps-panel.png)

This setting enables/disables the Apps Panel, with the Apps Panel disabled the Adobe Creative Cloud Desktop App looks like the following:

![](https://i2.wp.com/macmule.com/wp-content/uploads/2018/12/Screenshot-2018-12-11-21.39.02.png?fit=633%2C1024&ssl=1)

If you edit the ServiceConfig.xml:
    
    
    /Library/Application Support/Adobe/OOBE/Configs/ServiceConfig.xml

By setting the <visible> element of Apps Panel to true to show, & relaunching the Adobe Creative Cloud Desktop App you should now see the Apps panel as the 1st tab.

![](https://i2.wp.com/macmule.com/wp-content/uploads/2018/12/Screenshot-2018-12-11-21.40.53.png?fit=633%2C1024&ssl=1)

And, if you wish to hide the Apps Panel just set the key to false.

### SelfServeInstalls

![](/assets/images/2018/12/ccp-tron-side-by-side-elevated-privileges.png)

This options allows for non-admin users to be able to install Applications from within the Adobe Creative Cloud Desktop App with no administrative prompts.

To enable SelfServiceInstalls find the <enabled> element of SelfServeInstalls to true & relaunch the Adobe Creative Cloud Desktop App.

You'll also want to show the AppsPanel (as shown above), else this is not going to do much.

## Deployment

Sometimes things do not need to be complicated.

As mentioned, the file we're looking to change is located at:
    
    
    /Library/Application Support/Adobe/OOBE/Configs/ServiceConfig.xml

The content of the file itself looks like the below (but on a single line):

So, just make the changes to the file & deploy with your management tool of choice.

## Redeployment

Annoyingly, some Adobe Creative Cloud Desktop App updates seemingly overwrite the ServiceConfig.xml file.

And with the Adobe Creative Cloud Desktop App updating itself, you might want to redeploy the ServiceConfig.xml file periodically.
