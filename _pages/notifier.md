---
layout: single
title: "Notifier"
permalink: /notifier/
toc: true
toc_sticky: true
header:
  teaser: https://github.com/Jamf-Concepts/Notifier/assets/2464974/d8d2cca1-250c-4601-a1d5-1fea2330ba14
---

![Notifier](https://github.com/Jamf-Concepts/Notifier/assets/2464974/d8d2cca1-250c-4601-a1d5-1fea2330ba14)

[Notifier](https://github.com/Jamf-Concepts/Notifier) is a Swift app for posting alert or banner notifications to logged-in users on macOS 12.0+. Notifications are delivered via Apple's [UserNotifications Framework](https://developer.apple.com/documentation/usernotifications) and support custom messages, buttons, and actions.

[Download Notifier {{ site.data.notifier_version | default: "4.0.1" }} →](https://github.com/Jamf-Concepts/Notifier/releases/latest){: .btn .btn--inverse}

## Usage

Notifications are posted via the command line, specifying either `alert` or `banner` style:

```bash
notifier --type alert --message "Your message here"
notifier --type banner --message "Your message here"
```

## Notification Types

**Alert** — persistent, stays on screen until dismissed by the user.

**Banner** — auto-dismisses after a few seconds.

## Buttons & Actions

Notifier supports custom buttons and actions triggered by user interaction:

```bash
# Single button with action
notifier --type alert --message "Update available" \
  --messagebutton "Install" --messagebuttonaction "/usr/local/bin/install.sh"

# Two buttons
notifier --type alert --message "Restart required" \
  --messagebutton "Restart" --messagebuttonaction "logout" \
  --messagebutton2 "Later"
```

Actions can be:
- A URL or file path (opened via `/usr/bin/open`)
- A binary path with arguments
- The special value `logout` to prompt the user to log out

## Rebranding

The notification icon can be replaced with a custom image:

```bash
notifier --rebrand /path/to/icon.png
```

## Source & Downloads

The source and latest release are available on [GitHub](https://github.com/Jamf-Concepts/Notifier).
