---
layout: single
title: "Security Update 2015-002 & mach_kernel file visibility"
date: 2015-03-11 22:34:32 
header:
  teaser: /assets/images/2015/03/GenericDocumentIcon-1024x1024.png
categories:
  - "How to"
tags:
  - "10.8"
  - "10.9"
  - "JSS"
  - "smart groups"
---

[![](/assets/images/2015/03/GenericDocumentIcon-1024x1024.png)](</assets/images/2015/03/GenericDocumentIcon.png>)

As posted by [Tim Sutton](<http://macops.ca/security-updates-leaving-mach_kernel-visible/>), the installation of  "[Security Update 2015-002](<https://support.apple.com/en-us/HT204413>)" on a 10.8.5 or 10.9.5 Mac will leave the /mach_kernel file visible. That's fine, until someone deletes the file & then can't boot their Mac.

As ever, [Rich Trouton has blogged a method](<https://derflounder.wordpress.com/2015/03/11/fixing-mach_kernel-file-visibility-using-casper/>) to hide the file via Casper.

However, Rich does love an EA & I'm not so inclined therefore the following is an EA free method to achieve the same end.



<!--more-->

 

# **Build Version**

This Security Update changes the [Build Version](<https://support.apple.com/en-us/HT204319>) of the OS, as mentioned in [here](<https://jamfnation.jamfsoftware.com/discussion.html?id=13661#responseChild81673>) & as illustrated by Rich [here in the same thread.](<https://jamfnation.jamfsoftware.com/discussion.html?id=13661#responseChild81702>)

We can use that to create a Smart Group as shown below:

![Screen Shot 2015-03-11 at 22.26.00](/assets/images/2015/03/Screen-Shot-2015-03-11-at-22.26.00-1024x604.png)

So the criteria is;
    
    
    Operating System is 12F2501 or Operating System is 13F1066

# **The Policy**

As mentioned by Tim in his post, [Apple have a KB article](<https://support.apple.com/en-us/HT203829>) on how to re-hide the mach_kernel file.

We can now create a Policy that is scoped to the Smart Group we created above, with a trigger of "Recurring Check-in" & an "Execution Frequency" of "Once per computer"

[![Screen Shot 2015-03-11 at 22.26.28](/assets/images/2015/03/Screen-Shot-2015-03-11-at-22.26.28-1024x604.png)](</assets/images/2015/03/Screen-Shot-2015-03-11-at-22.26.28.png>)

We then add the below command take from the above linked Apple KB, in the "Execute Command" field under "Files andProcesses"
    
    
    chflags hidden /mach_kernel

![Screen Shot 2015-03-11 at 22.26.35](/assets/images/2015/03/Screen-Shot-2015-03-11-at-22.26.35-1024x604.png)

Click "Save" & we're done.
