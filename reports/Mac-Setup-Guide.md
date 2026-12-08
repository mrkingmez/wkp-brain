# Mac Setup Guide: Get the Mac Working on WKP

Do Steps 1 to 10 in order. You can stop after any step and nothing is broken. Nothing here deletes anything. Everything here is free on top of the Claude plan you already have.

**Do this on the Mac.** Open this same guide there so you can copy the gray boxes with one click: in Safari go to `github.com/mrkingmez/wkp-brain`, sign in, click the **reports** folder, then click **Mac-Setup-Guide.md**. Each gray box has a copy button in its top-right corner.

**How to run a gray box:** open Terminal (**Command + Space**, type `Terminal`, press **Return**). Click in the window, press **Command + V** to paste, press **Return**. Run one box at a time. When a password is asked for, nothing shows while you type. That is normal.

Keep the **same Terminal window** open from Step 3 through Step 8.

---

## Step 1: Check the Mac (2 minutes)
- [ ] 1. Click the **Apple logo** (top-left), then **About This Mac**.
- [ ] 2. Write down:
  - Chip (Apple M-something, or Intel): ______________
  - Memory: ______________
  - macOS version: ______________
  - Laptop or desktop: ______________
- [ ] 3. The version must be **13 or higher**, or Claude Code will not run. If it is lower, click **Apple logo, System Settings, General, Software Update** and update first.
- [ ] 4. Free space: **Apple logo, System Settings, General, Storage**. Have at least **10 GB** free.

## Step 2: Make sure Git is there (up to 20 minutes)
Git is the program that talks to GitHub.
- [ ] 1. In Terminal run:
```
git --version
```
- [ ] 2. A version number means you are done with this step.
- [ ] 3. If a box pops up about **command line developer tools**, click **Install**, then **Agree**, wait for it to finish, and run the box again.

## Step 3: Find what you already downloaded
- [ ] 1. Run this. It can take a few minutes. If the Mac asks to let Terminal see Desktop, Documents or Downloads, click **Allow**.
```
find ~ -name LOCAL-PATHS.md -not -path "*/Library/*" 2>/dev/null
```
- [ ] 2. Each line printed is one copy of the repo. Write the lines down: ______________
- [ ] 3. **Nothing printed?** You have no copy to worry about. Skip to Step 6.
- [ ] 4. Tell the Terminal which copy to check. Type `OLD="` then paste the line **without** the `/LOCAL-PATHS.md` on the end, then type a closing `"` and press **Return**. It looks like this example:
```
OLD="/Users/yourname/Documents/GitHub/wkp-brain"
```
- [ ] 5. More than one copy? Do Steps 3 (part 4) through 5 and Step 8 once for each.

## Step 4: Check for saved changes that never reached GitHub
- [ ] 1. Run these three, one at a time:
```
git -C "$OLD" status --short
```
```
git -C "$OLD" --no-pager log --oneline HEAD --branches --not --remotes
```
```
git -C "$OLD" --no-pager stash list
```
- [ ] 2. Read the result:
  - **All three print nothing:** this copy has no unsaved Git work. Go to Step 5.
  - **Any of them prints lines:** there may be work only on this Mac. That is fine, Step 5 keeps all of it. Take a photo of the screen so Claude can look in Step 10.
  - **"not a git repository":** you downloaded a ZIP file, not a real clone. That is fine. Go to Step 5. Step 8 checks it.

## Step 5: Move the old copy out of the way (do not delete it)
- [ ] 1. Quit Claude, GitHub Desktop and any editor that has the old folder open.
- [ ] 2. Run:
```
mv "$OLD" ~/WKP-old-2026-12-07
```
- [ ] 3. Then run:
```
OLD=~/WKP-old-2026-12-07
```
- [ ] 4. For a second copy use the name `WKP-old-2026-12-07-b` in both boxes.

## Step 6: Sign in to GitHub
The repo is private, so the Mac has to prove it is you. This uses two free tools: **Homebrew** (installs Mac tools) and **gh** (GitHub's sign-in tool).
- [ ] 1. Install Homebrew. This is the line from its official page, `brew.sh`:
```
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```
- [ ] 2. Type your Mac password when asked. Press **Return** when it says to continue. Wait until it finishes.
- [ ] 3. Near the end it prints **Next steps** with a few commands. Copy each of those, paste it, press **Return**. Do not skip this.
- [ ] 4. Close Terminal, open it again, and run:
```
brew install gh
```
- [ ] 5. Run:
```
gh auth login
```
- [ ] 6. Answer with the arrow keys and **Return**: **GitHub.com**, then **HTTPS**, then **Yes** (authenticate Git), then **Login with a web browser**.
- [ ] 7. Copy the 8-character code it shows, press **Return**, paste the code in the browser, click **Authorize**.
- [ ] 8. Tell Git who you are. Change the words inside the quotes to your name and your GitHub email, then run each:
```
git config --global user.name "Zac"
```
```
git config --global user.email "your-github-email-here"
```
```
git config --global pull.rebase false
```
**If Homebrew refuses or fails** (it officially wants macOS 15 or newer on an Apple chip): stop, write down your Step 1 answers and the message, and tell Claude on the Windows PC. There is another route using the free GitHub Desktop app.

## Step 7: Get a fresh copy
- [ ] 1. Run:
```
git clone https://github.com/mrkingmez/wkp-brain.git ~/WKP
```
- [ ] 2. Wait for it to finish. Then run:
```
ls ~/WKP
```
- [ ] 3. You should see `CLAUDE.md`, `ME.md`, `TASKS.md` and more.
- [ ] 4. If it says the folder **already exists and is not empty**, an old copy is still at that spot. Go back to Step 3 and move it.

Keep the folder right there in your home folder. Do not move it into Documents, Desktop, iCloud or Google Drive, and never copy the repo over from the Windows PC.

## Step 8: Check the old copy for files GitHub has never seen
Skip this if you had no old copy. This works for a real clone and for a ZIP download.
- [ ] 1. If you closed Terminal since Step 5, run this again first:
```
OLD=~/WKP-old-2026-12-07
```
- [ ] 2. Run:
```
cd ~/WKP
```
- [ ] 3. Run this whole box. It can take several minutes:
```
find "$OLD" -type f -not -path "*/.git/*" -not -path "*/node_modules/*" -not -path "*/__pycache__/*" -not -name .DS_Store | while IFS= read -r f; do git cat-file -e "$(git hash-object --no-filters "$f")" 2>/dev/null || echo "$f"; done
```
- [ ] 4. **Nothing printed:** every file in the old copy is already on GitHub.
- [ ] 5. **Files printed:** those exist only on this Mac. Leave them where they are. Claude reviews them in Step 10.
- [ ] 6. Keep the old folder. Throwing it out is your call, later, after the new one has worked for a couple of weeks.

## Step 9: Install Claude Code and sign in
- [ ] 1. Run (Anthropic's official installer). It shows no progress while it downloads, so wait:
```
curl -fsSL https://claude.ai/install.sh | bash
```
- [ ] 2. Close Terminal, open a new one, and run:
```
claude --version
```
- [ ] 3. A version number means it worked. If it says **command not found**, run these two boxes, then try again:
```
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
```
```
source ~/.zshrc
```
- [ ] 4. Start Claude inside the repo:
```
cd ~/WKP && claude
```
- [ ] 5. A browser opens. Sign in with the **same Claude account** you use on the PC. If the browser does not open, press **c** to copy the link and paste it into Safari. If the browser shows a code, paste it into Terminal.
- [ ] 6. If Claude asks whether you trust this folder, say **yes**.

## Step 10: Have Claude set up the Mac
- [ ] 1. In the Claude window, paste this one sentence and press **Return**:
```
Add a MACHINE: MAC section to LOCAL-PATHS.md built only from what you actually find on this Mac (macOS version, chip, free disk, and where git, gh, claude, python3 and ffmpeg are, writing "not installed" where true), leave the Windows section untouched, set autoMemoryDirectory to ~/WKP/memory in my ~/.claude/settings.json on this Mac, install nothing and run no scheduled jobs, watchers or trading scripts, then show me the change and commit and push it after I say yes.
```
- [ ] 2. Claude asks permission before changing things. Read each one, then approve.
- [ ] 3. If Step 4 or Step 8 showed anything, paste this next:
```
Compare ~/WKP-old-2026-12-07 with this repo, tell me in plain words what work exists only in the old folder (uncommitted files, unpushed commits, stashes), and copy nothing until I say yes.
```
- [ ] 4. Type `/mcp` and press **Return** to see which connectors (Gmail, Calendar, Composio and so on) came across with your account.

---

## What will NOT work on the Mac
The repo carries the instructions. It does not carry the PC.

- **Drive letters.** The CLAUDE.md files and agent files are full of `D:\`, `C:\`, `L:\` and `P:\` paths. Those do not exist on a Mac. Claude should use the MAC section of LOCAL-PATHS.md and `~/WKP`.
- **Your reports folder** (`D:\WKP Reports`) is outside the repo. Past .docx files are not on the Mac.
- **Raw video, audio and the P: asset library** stay on the PC. So do the book folders outside the repo.
- **The helpers that run by themselves on the PC** (the live session log, the digest after a restart, the duplicate-file blocker, the status line). They live in `C:\Users\kingz\.claude` and did not come over.
- **Memory** only lands in the repo after Step 10 points it there.
- **Windows scheduled tasks** (Saturday wrap, Monday brief and the rest) do not exist on the Mac. Leave them on the PC so nothing runs twice.
- **Voiceprints** are on the PC only, on purpose. FrostCast transcription stays on the PC.
- **Other local-only items** that Git skips: the scratch folder, keys and passwords, animation training files, Teacher data, the friend's DFS projections, cached data.
- **Keys** (Opus, Hugging Face, trading and so on) are not on the Mac. Never type them into a file.
- **PC-only tools:** the Windows .bat files, the NVIDIA graphics work, the D:\Tools programs, the Blender and Unreal setup.
- **Trading watchers:** do not run them on the Mac. Two machines would write the same paper-trade logs.

Good first jobs for the Mac: research, drafts, writing and QA work inside the repo.

---

## Keeping the two machines in step
The rule: **pull before you start, push before you stop.** On both machines.

- [ ] 1. Starting work, tell Claude: `Pull the latest from GitHub before we start.`
- [ ] 2. Finishing, tell Claude: `Commit and push our work.`
- [ ] 3. Do not work the same job on both machines at once.
- [ ] 4. Leaving the PC for the Mac? Have the PC commit and push first, or the Mac will not see it.
- [ ] 5. If Claude reports a **merge conflict**, tell it: `Fix the conflict, keep both sides' work, and show me before you push.`
- [ ] 6. Never use `reset --hard` or delete a folder to make an error go away. Ask first.

---

# Later, if you want it: reach the Mac from the PC
Tailscale is already installed on the Mac. None of this is needed for Steps 1 to 10.

## Part A: Confirm the Mac and the Windows PC see each other

### 1A. Find the Mac's Tailscale name and number
- [ ] 1. On the Mac, look at the **top-right of the screen** (the menu bar, near the clock). Click the **Tailscale icon** (a small dotted pattern of dots).
- [ ] 2. At the top of the menu you see the Mac's name and a number starting with `100.`. Write both down.
  - Mac name: ______________
  - Mac 100. number: ______________
- [ ] 3. If you cannot find the icon, open the Tailscale admin page instead: on any computer go to `login.tailscale.com/admin/machines`, sign in with Google, and read the Mac's row.

### 1B. Find the Windows PC's name and number
- [ ] 1. On the Windows PC, look in the bottom-right, near the clock. Click the small **up arrow** if you do not see the Tailscale icon.
- [ ] 2. Right-click the Tailscale icon. The top of the menu shows this PC's name and a `100.` number. Write them down.
  - PC name: ______________
  - PC 100. number: ______________

### 1C. Check both are on the SAME account
- [ ] 1. Go to `login.tailscale.com/admin/machines`.
- [ ] 2. You should see **both** machines in one list with green dots. If the Mac is there but the PC is not, you signed in with different accounts. Fix by logging out of the wrong one and signing in with the same Google account on both.

### 1D. Ping from the Windows PC to the Mac
- [ ] 1. On the Windows PC click **Start**, type `cmd`, press **Enter**.
- [ ] 2. Type `ping ` (with a space), then the Mac's `100.` number, press **Enter**.
  - Example: `ping 100.101.102.103`
- [ ] 3. Four lines starting with **Reply from** means it works.
- [ ] 4. **Request timed out** means not yet. Most common cause: the Mac is asleep. Wake it by pressing a key, wait 10 seconds, try again. Part B fixes the sleeping for good.
- [ ] 5. Try the name too: `ping ` followed by the Mac's Tailscale name. If the number works but the name does not, the name feature (MagicDNS) is off or you mistyped. Use the number. It is fine.

### 1E. Ping from the Mac to the Windows PC
- [ ] 1. On the Mac press **Command + Space** (the Spotlight search box opens).
- [ ] 2. Type `Terminal` and press **Return**. A window with text opens.
- [ ] 3. Type `ping -c 4 ` (with a space), then the PC's `100.` number, press **Return**.
  - The `-c 4` makes it stop after four tries. Without it the Mac pings forever (press **Control + C** to stop).
- [ ] 4. Lines that say **64 bytes from** mean it works.
- [ ] 5. If this one fails but 1D worked, the Windows firewall is blocking pings. Fix, on the PC: click **Start**, type `Windows Defender Firewall`, press Enter, click **Allow an app or feature through Windows Defender Firewall**, make sure **Tailscale** is checked, click **OK**, try again.

**Part A is done when both pings work.** Write today's date here: ____________

---

## Part B: Stop the Mac from sleeping and from auto-locking

### What you want, in plain words
- The Mac stays awake all day and all night so you can reach it from the PC over Tailscale.
- It does NOT lock itself. **You** lock it by hand when you walk away.
- The screen itself can still go dark to save power. A dark screen is fine. A sleeping Mac is not.

### The honest security tradeoff, read this before you change anything
1. **A Mac that never auto-locks stays open to anyone who walks up to it.** If your wife, a guest or a repair person touches the keyboard, they are in your account, with your files and your logged-in sessions. You said you will lock it yourself. That is a real plan, but it only works if you actually do it. Lock with **Control + Command + Q** (hold all three, it locks instantly).
2. **Remote access and the lock screen are separate.** You can still reach a locked Mac over Tailscale with the SSH method in Part C. A locked Mac is still awake and still on the network.
3. **FileVault is the disk encryption.** Check it: **System Settings > Privacy & Security > FileVault**. If it is ON (and it should be on a laptop), then after any restart the Mac sits at a login screen waiting for your password BEFORE Tailscale or anything else starts. That means after a power cut or an update restart, **you cannot reach the Mac until someone types the password at the keyboard.** Do not turn FileVault off to fix this. Turning it off means anyone who steals the Mac can read the drive. Accept that after a restart, someone has to log in once.
4. **Auto-login** (the Mac logs itself in at power on) cannot be used while FileVault is on. Another reason to leave FileVault on and accept the one manual login after a restart.
5. Tailscale on the Mac only runs while you are logged in to your account on that Mac. Assume it does not connect at the login screen.

**My recommendation:** leave FileVault on, set the Mac to stay awake, set the lock delay to the longest your macOS offers, and lock by hand with Control + Command + Q.

### 2A. First, is it a laptop or a desktop?
- Laptop (MacBook): use the **Battery** items below.
- Desktop (Mac mini, iMac, Mac Studio): use the **Energy** items below.

### 2B. Keep it awake: the main switch (pick your macOS version)
Open **System Settings**: click the **Apple logo**, then **System Settings**.

**macOS Tahoe 26 and Sequoia 15 (desktop Mac):**
- [ ] 1. In the left list click **Energy**.
- [ ] 2. Turn ON **Prevent automatic sleeping when the display is off**.
- [ ] 3. Turn ON **Wake for network access** if you see it.
- [ ] 4. Turn ON **Start up automatically after a power failure** if you see it. (After a power cut the Mac turns itself back on. With FileVault on it still waits at the login screen.)

**macOS Tahoe 26 and Sequoia 15 (laptop):**
- [ ] 1. In the left list click **Battery**. Click **Options** (bottom right, may be a small button).
- [ ] 2. Turn ON **Prevent automatic sleeping on power adapter when the display is off**. If you do not see it, see 2E below.
- [ ] 3. Turn ON **Wake for network access** if you see it.
- Keep the Mac **plugged in** the whole time. A laptop on battery will still sleep to protect the battery.

**macOS Sonoma 14 (laptop):**
- [ ] 1. Click **Battery**, then **Options**. Turn ON **Prevent automatic sleeping on power adapter when the display is off**.
- [ ] 2. If the choice is not there, click **Displays**, scroll down, click **Advanced...**, and look for the same wording.

**macOS Sonoma 14 (desktop) and Ventura 13 (desktop):**
- [ ] 1. Click **Energy Saver**. Turn ON **Prevent automatic sleeping when the display is off**. Turn ON **Wake for network access**.

**macOS Ventura 13 (laptop):**
- [ ] 1. Click **Displays**, scroll down, click **Advanced...**, turn ON **Prevent automatic sleeping on power adapter when the display is off**. (Ventura keeps this one here, not under Battery.)

### 2C. Set the screen to go dark but NOT lock, then stop the screen saver (all versions)
- [ ] 1. In System Settings click **Lock Screen** in the left list.
- [ ] 2. **Start Screen Saver when inactive:** set to **Never**. (Ventura calls the page Lock Screen too. Older wording was Desktop and Screen Saver.)
- [ ] 3. **Turn display off on power adapter when inactive** (Tahoe/Sequoia/Sonoma wording, may say "on battery" for the battery line): set to **10 minutes** or longer. A dark screen is OK. If you want it never to go dark at all, pick **Never**, but a screen that is always on wears out sooner.
- [ ] 4. **Require password after screen saver begins or display is turned off:** this is the auto-lock. Click the menu and pick the **longest** time, or **Never** if the menu offers it. Newer macOS versions top out at hours, not never. Pick the biggest one shown.
- [ ] 5. If you pick anything other than Immediately, a window may pop up warning about your login. Click **Turn Off Lock** or **OK**. It is asking whether you understand the security tradeoff above. You do.

### 2D. Lock it by hand (practice now)
- [ ] 1. Hold **Control + Command + Q**. The screen locks right away.
- [ ] 2. Type your password to get back in.
- You can also click the **Apple logo** then **Lock Screen**.

### 2E. Lid closed and always on: the Terminal way (only if you need it)
Skip this if the Mac is a desktop, or if you only leave the lid open.

A MacBook sleeps when you close the lid, even plugged in, unless an external screen, keyboard and mouse are attached (that is "clamshell mode"). If you want the lid closed with nothing attached and still reachable, you need Terminal. These are normal Apple commands, but they change power settings, so write them down so you can undo them.

Open Terminal: **Command + Space**, type `Terminal`, press **Return**.

**Look at the current settings first (changes nothing):**
```
pmset -g
```
Write down the numbers next to `sleep`, `displaysleep` and `disablesleep` so you can restore them.

**Never sleep while plugged in, screen can still go dark after 10 minutes, wake for network:**
```
sudo pmset -c sleep 0
sudo pmset -c displaysleep 10
sudo pmset -c womp 1
```
It asks for your Mac password (the cursor does not move while you type, that is normal) then press Return.
- `-c` means "only while on the charger". Battery settings are left alone, which is the safe way.

**Lid closed and still awake (laptops only):**
```
sudo pmset -a disablesleep 1
```
- This is a known setting that keeps a laptop awake with the lid shut. Test it: close the lid, wait 2 minutes, ping the Mac from the PC.
- **Heat warning:** a closed MacBook has less airflow. Never leave it closed in a bag, on a bed or on a couch cushion. Put it on a hard surface with space around it.

**Undo (put it back):**
```
sudo pmset -a disablesleep 0
```
and rerun the `sleep` and `displaysleep` lines with the numbers you wrote down.

### 2F. caffeinate: the temporary version, no settings changed
`caffeinate` keeps the Mac awake only while a command runs. When you close it, everything goes back to normal. Good for a test or one long job.
- [ ] 1. In Terminal type: `caffeinate -dims` and press **Return**.
- [ ] 2. The cursor sits there doing nothing. That means it is working. The Mac will not sleep until you press **Control + C** or close that Terminal window.
- Flags in plain words: `d` keeps the display on, `i` stops idle sleep, `m` keeps the disk on, `s` stops sleep on power adapter.
- To keep the Mac awake only while one job runs: `caffeinate -i python3 myscript.py`. It ends when the script ends.

### 2G. Test that it worked
- [ ] 1. Leave the Mac alone for **30 minutes** with the screen dark.
- [ ] 2. From the Windows PC, ping the Mac's `100.` number (Part A, 1D). Replies mean sleep is fixed.
- [ ] 3. If it times out, repeat 2B and check that the Mac is plugged in.

---

## Part C: Remote Login (SSH) and Screen Sharing, only over Tailscale

### What these two are
- **Remote Login (SSH)** lets you type commands on the Mac from the PC. Best choice for running Claude Code on the Mac from your desk. The PC already has it built in.
- **Screen Sharing** lets you see and click the Mac's screen from the PC.

### The honest limit on "only over Tailscale"
The Mac has no setting that says "SSH only on the Tailscale network." Remote Login listens on the Mac's home network too, so another device at home could reach it. What keeps it away from the open internet:
1. **Never forward a port on your router.** If you never did, the internet cannot reach it.
2. **Allow only your own user** (step 3A).
3. **Use a long password** on that Mac account.
Tailscale's own SSH feature is not available in the Mac app version, so we use the Mac's normal Remote Login. That is fine.

### 3A. Turn on Remote Login
- [ ] 1. System Settings, then click **General** in the left list, then **Sharing**.
- [ ] 2. Turn ON **Remote Login**.
- [ ] 3. Click the small **(i)** button next to it.
- [ ] 4. Under **Allow access for**, pick **Only these users**. Click the **+** and add **your own Mac user**. Remove "Administrators" or "All users" if listed.
- [ ] 5. Click **Done**.
- [ ] 6. Write down the Mac username. In Terminal type `whoami` and press Return. Username: ______________

### 3B. Test it from the Windows PC
- [ ] 1. On the PC click **Start**, type `PowerShell`, press **Enter**.
- [ ] 2. Type `ssh ` then your Mac username, an `@` sign, then the Mac's `100.` number. Example: `ssh zac@100.101.102.103`. Press **Enter**.
- [ ] 3. First time it asks "Are you sure you want to continue connecting". Type `yes`, press Enter.
- [ ] 4. Type your Mac password (nothing shows while you type) and press Enter.
- [ ] 5. A line ending in `%` means you are in the Mac. Type `exit` to leave.

### 3C. Turn on Screen Sharing
- [ ] 1. System Settings, **General**, **Sharing**.
- [ ] 2. Turn ON **Screen Sharing**. (Tahoe and Sequoia show it as its own switch. If it is greyed out and says **Remote Management** is on, turn Remote Management OFF first. You cannot have both.)
- [ ] 3. Click the **(i)** button next to it.
- [ ] 4. Under **Allow access for**, pick **Only these users** and add your own user.
- [ ] 5. Click **Computer Settings...** if you see it. Turn ON **VNC viewers may control screen with password** and set a password you will remember. Write it here later, not on this page. Without this, the free Windows viewer in step 3D cannot connect.
- [ ] 6. Click **Done**.

### 3D. Connect to the Mac's screen from the Windows PC
Windows has no built-in way to open a Mac screen. You need a free viewer. Ask Claude to pick and verify one with you before you download, because downloads need your yes. Common free choices are RealVNC Viewer and TigerVNC.
- Connect to the Mac's `100.` number, port default, and use the VNC password from 3C step 5.
- **Tailscale is what protects this.** Do not forward port 5900 on your router, ever.
- If the screen shows the lock screen, you can type your password into it from the PC. That works.

### 3E. Mac-to-PC (the other direction)
Windows 11 **Home** cannot be controlled with Remote Desktop (see the 2026-10-10 guide). SSH into the PC is a different feature and is not set up. Do not worry about this direction. Work from the PC toward the Mac.

**Part C is done when you can SSH in from the PC.**

---

## Troubleshooting
- **Clone says "Repository not found" or asks for a password:** the GitHub sign-in did not take. Redo Step 6, part 5.
- **Ping works but SSH says "Connection refused":** Remote Login is off or the Mac username is wrong. Redo 3A.
- **SSH says "Permission denied":** wrong password or your user is not on the Allow list. Redo 3A step 4.
- **Mac vanishes from the Tailscale list every night:** it is sleeping. Redo Part B, make sure it is plugged in.
- **Mac vanished after a restart or update:** FileVault is waiting at the login screen. Someone has to type the password once at the Mac.
- **Tailscale icon missing on the Mac:** click the **Apple logo, System Settings, General, Login Items**, and make sure Tailscale is allowed to run in the background.
- **Two Tailscale apps on the Mac:** Tailscale says do not install both the App Store version and the downloaded standalone version. If you see two, ask Claude which to remove before you delete anything.
- **Something does not match this page:** do not guess. Stop and tell Claude what the screen says.
