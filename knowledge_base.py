KNOWLEDGE_BASE = [
    # --- Network / VPN ---
    {"id": 1, "issue": "VPN authentication failure", "resolution": "Reset VPN credentials in the identity portal, then reconnect using the updated config profile. If error persists, clear cached VPN certificates and reinstall the VPN client."},
    {"id": 2, "issue": "VPN disconnects intermittently", "resolution": "Check for unstable Wi-Fi signal or switch to a wired connection. Update VPN client to latest version — known bug in versions before 4.2 causes drops on idle."},
    {"id": 3, "issue": "Cannot connect to VPN at all", "resolution": "Verify internet connectivity outside VPN first. Check firewall isn't blocking VPN ports (UDP 500/4500). Restart VPN client service."},
    {"id": 4, "issue": "Slow internet speed on office Wi-Fi", "resolution": "Check number of connected devices on the AP, run a speed test on wired connection to isolate Wi-Fi vs ISP issue, restart the wireless adapter."},
    {"id": 5, "issue": "Cannot access shared network drive", "resolution": "Verify VPN is connected, check user has correct AD group permissions, try re-mapping the drive using the correct UNC path."},
    {"id": 6, "issue": "DNS resolution errors on company network", "resolution": "Flush local DNS cache (ipconfig /flushdns), verify DNS server settings point to internal resolver, check with network team for outages."},
    {"id": 7, "issue": "Remote desktop connection timing out", "resolution": "Confirm target machine is powered on and connected to network, check RDP port 3389 isn't blocked, verify VPN tunnel is active."},
    {"id": 8, "issue": "Wi-Fi keeps dropping in conference rooms", "resolution": "Known issue with AP overload during meetings — connect to the guest network as workaround, ticket escalated to facilities for AP upgrade."},

    # --- Hardware ---
    {"id": 9, "issue": "Printer not responding", "resolution": "Restart the print spooler service. If unresolved, check printer is on the correct network VLAN and has a valid IP lease."},
    {"id": 10, "issue": "Printer paper jam", "resolution": "Open printer tray, remove jammed paper carefully in the direction of paper feed, check for torn scraps left inside rollers."},
    {"id": 11, "issue": "Laptop running very slow", "resolution": "Check for pending Windows updates, run disk cleanup, verify no runaway processes in Task Manager, check available RAM/disk space."},
    {"id": 12, "issue": "Laptop battery draining quickly", "resolution": "Check battery health report (powercfg /batteryreport), reduce background app activity, recalibrate battery if health below 80%."},
    {"id": 13, "issue": "External monitor not detected", "resolution": "Check cable connection and port (HDMI/DisplayPort), update graphics driver, try Windows+P to cycle display modes."},
    {"id": 14, "issue": "Laptop won't turn on", "resolution": "Verify charger and outlet are working, hold power button 15s for hard reset, check for any diagnostic LED codes on the chassis."},
    {"id": 15, "issue": "Keyboard some keys not working", "resolution": "Check for debris under keys, test keyboard on another machine if external, update or reinstall keyboard driver."},
    {"id": 16, "issue": "Webcam not working in meetings", "resolution": "Check camera privacy permissions in OS settings, ensure no other app is using the camera, update webcam driver."},
    {"id": 17, "issue": "Docking station not charging laptop", "resolution": "Verify dock firmware is up to date, try a different USB-C/Thunderbolt cable, test with a different dock to isolate hardware fault."},
    {"id": 18, "issue": "Headset microphone not being picked up", "resolution": "Check default recording device in sound settings, verify app-level mic permissions, test with a different USB port."},

    # --- Software ---
    {"id": 19, "issue": "Cannot install software - permission denied", "resolution": "User needs local admin rights or software must be pushed via the company software center (Company Portal app). Submit a software request ticket for approval."},
    {"id": 20, "issue": "Outlook crashes on opening attachments", "resolution": "Clear Outlook cache, disable third-party add-ins, repair Office installation via Control Panel > Programs."},
    {"id": 21, "issue": "Excel freezing on large spreadsheets", "resolution": "Disable auto-calculate and switch to manual calc mode, check for excessive conditional formatting rules, increase available RAM allocation if possible."},
    {"id": 22, "issue": "Software license expired notification", "resolution": "Check license renewal status in the license management portal, submit renewal request to procurement if expired."},
    {"id": 23, "issue": "Application won't launch after update", "resolution": "Clear application cache/temp files, reinstall the application, check compatibility with current OS version."},
    {"id": 24, "issue": "Teams notifications not showing", "resolution": "Check OS-level notification permissions for Teams, verify Teams notification settings aren't set to 'Off', restart the Teams client."},
    {"id": 25, "issue": "Browser extremely slow or crashing", "resolution": "Clear browser cache and cookies, disable recently added extensions, check for excessive open tabs consuming memory."},
    {"id": 26, "issue": "PDF files won't open", "resolution": "Verify a PDF reader is installed and set as default app, repair or reinstall Adobe Acrobat/Reader, check file isn't corrupted."},
    {"id": 27, "issue": "Need Photoshop installed on laptop", "resolution": "Submit software request via Company Portal for approval, requires manager sign-off for licensed design tools."},
    {"id": 28, "issue": "Antivirus blocking legitimate application", "resolution": "Submit exception request to security team with app hash/path, avoid manually disabling antivirus."},

    # --- Access / Security ---
    {"id": 29, "issue": "Locked out of account after failed logins", "resolution": "Verify identity via registered email/phone, then reset password through self-service portal. If self-service fails, escalate to Security team for manual unlock."},
    {"id": 30, "issue": "Forgot password", "resolution": "Use the 'Forgot Password' link on the login page to receive a reset link via registered email."},
    {"id": 31, "issue": "MFA (multi-factor auth) code not arriving", "resolution": "Check registered phone number is correct in identity portal, try backup authentication method, resync authenticator app time settings."},
    {"id": 32, "issue": "Need access to a shared SharePoint site", "resolution": "Submit access request through the SharePoint site owner or via the access management portal, requires approval workflow."},
    {"id": 33, "issue": "Account showing as compromised - suspicious login alert", "resolution": "Immediately reset password, review recent sign-in activity in security portal, escalate to Security team for investigation."},
    {"id": 34, "issue": "New employee needs system access provisioned", "resolution": "HR onboarding ticket triggers automated account creation; manually verify group memberships match role template within 24 hours."},
    {"id": 35, "issue": "Cannot access admin panel - insufficient permissions", "resolution": "Verify correct role assignment in IAM console, request elevated access via manager approval workflow if role is missing."},
    {"id": 36, "issue": "Badge/access card not working at building entrance", "resolution": "Verify badge is active in facilities system, check for demagnetization, issue temporary badge from front desk while replacement is processed."},

    # --- Email / Communication ---
    {"id": 37, "issue": "Not receiving external emails", "resolution": "Check spam/junk folder first, verify sender isn't blocked in mail security gateway, check mailbox storage isn't full."},
    {"id": 38, "issue": "Mailbox storage full", "resolution": "Archive old emails to local PST or cloud archive, empty deleted items folder, request quota increase if role requires it."},
    {"id": 39, "issue": "Email signature not updating across devices", "resolution": "Signatures are often device-specific in Outlook; verify centrally managed signature policy is applied via admin center, manually sync if needed."},
    {"id": 40, "issue": "Calendar invites not syncing", "resolution": "Check calendar permissions and sharing settings, verify correct time zone settings, force sync via Outlook > Send/Receive."},
    {"id": 41, "issue": "Distribution list emails not being received", "resolution": "Verify user is an active member of the distribution list, check for mail flow rules blocking the list, confirm list isn't restricted to internal senders only."},

    # --- Misc / App Support ---
    {"id": 42, "issue": "CRM application showing error 500", "resolution": "Check application server status dashboard, clear browser cache, escalate to application support team if error persists across users."},
    {"id": 43, "issue": "Data not syncing between mobile app and desktop", "resolution": "Force manual sync in mobile app settings, verify both devices are on same account, check for pending app updates."},
    {"id": 44, "issue": "Report generation timing out in internal dashboard", "resolution": "Reduce date range/filter scope of the report, check for backend service degradation, retry during off-peak hours."},
    {"id": 45, "issue": "Two-factor authentication app lost after phone replacement", "resolution": "Use backup recovery codes if saved, otherwise escalate to Security team for identity-verified manual MFA reset."},
    {"id": 46, "issue": "Cannot upload files - file size limit exceeded", "resolution": "Compress the file or split into parts, check platform's max upload size policy, use approved large-file transfer tool for bigger files."},
    {"id": 47, "issue": "Ticketing system not sending notification emails", "resolution": "Check notification preferences in user profile settings, verify email isn't being filtered by spam gateway, check system-wide notification service status."},
    {"id": 48, "issue": "Video call audio cutting out intermittently", "resolution": "Check network bandwidth usage, switch from Wi-Fi to wired connection, update conferencing app to latest version."},
    {"id": 49, "issue": "Software update stuck at same percentage", "resolution": "Cancel and restart the update process, check disk space availability, run update outside business hours if network congestion is the cause."},
    {"id": 50, "issue": "Shared calendar showing wrong availability", "resolution": "Force calendar resync, verify no conflicting local cached copy, check time zone mismatch between organizer and attendee calendars."},
]