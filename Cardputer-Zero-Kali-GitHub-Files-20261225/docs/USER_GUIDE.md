# Kali Linux on Cardputer Zero

Illustrated Quick Guide | System 1.12.0 | English

## 1. Meet your Home screen

Turn on the device. Your Kali launcher opens automatically, in landscape.

![Home: Kali logo, time and battery, and five navigation buttons.](images/home.png)

### Choose a button, then press OK

| Button | What it opens |
| --- | --- |
| menu | Your graphical apps. |
| hack | Five graphical network tools. |
| settings | Brightness, sound, screen lock, and power. |
| wifi | WiFi networks and connections. |
| term | The Kali command line. |

**Move:** Left / Right. **Open:** Enter / OK. **Go back:** tap Esc.

On Home, press **4, 5, 6, 7, or 8** to open menu, hack, settings, wifi, or term directly.

**Quick jumps:** Fn + M = Menu, Fn + H = Hack, Fn + S = Settings.

Pictures are example screens rendered by the release software. App lists, network names, time, and battery readings can differ on your device.

## 2. Start for the first time

You only complete setup once. Next time, the device goes straight to the launcher.

### Write the card

1. Use a **16 GB or larger microSD card**. Back up its files first.
2. In M5 Imager, select the release `.img.xz` and your card. Write it and finish verification. If needed, extract the archive and write the `.img` instead.
3. Insert the card and turn on. Keep power connected while the system prepares its storage.

### Follow the setup screens

1. Select **Begin setup**. Choose a short lowercase username.
2. Set your system password, then type it again.
3. Select **Scan WiFi**, choose your network, and enter its password. Or choose **Continue offline**.
4. Choose **Enable SSH** or **Disable SSH**.
5. Read the summary, press Enter to close it, then select **Apply setup**.

![First setup: choose a WiFi network, or continue offline.](images/wizard-wifi.png)

Keep your chosen username and system password. You will use the password for the screen lock and sudo.

## 3. Open apps and come back

Select **menu** on Home. Each page holds up to ten icons: two rows of five.

![Menu: move between icons, then press Enter to open an app.](images/menu.png)

### Find an app

1. Use Left / Right to move across a row. Use Up / Down to change rows.
2. Keep moving to see more apps. Press **/** to search by name.
3. Press Enter / OK to open the selected app. Exit it normally to return.

IP Panel, Snake, Tank, SSH, and the App Store are in Menu. Extra apps depend on what you install.

### Two launchers, two return paths

**Your custom apps:** hold Esc for about **3 seconds** to close the app and return to your custom launcher. Hold Shift for about **2 seconds** to force-close the current custom app.

**Official M5 apps:** open **M5 Built-in Apps** in Menu, or hold Tab for about **2 seconds**. Inside an official app, hold its return/Esc key for about **3 seconds** to go back to the official launcher.

**Back to your Kali Home:** press **Esc + Tab together**, or select **Kali Home** in the official launcher. Kali Home is intentionally hidden from your custom Menu.

The App Store installs compatible apps. Keep the device powered until an installation finishes.

## 4. Connect WiFi and use Term

### Connect to a network

1. Open **wifi** on Home.
2. Choose your network, then select **Connect**.
3. Enter the WiFi password and press Enter. On this regular WiFi page, a blank password reuses a saved profile when one exists.
4. Wait for the connection to finish. It can take up to about **75 seconds**. The network is then saved for later use.

![WiFi: select a network to connect, disconnect, or forget it.](images/wifi.png)

**Rescan networks** refreshes the list. **Forget** removes a saved network. **Disconnect** ends the current connection, including SSH over that connection.

### Open the terminal

Select **term** on Home, or hold OK for about **2 seconds**. Type a command and press Enter. Use your system password if sudo asks for it.

Type **exit** to close Term. You can also hold Esc for about **3 seconds** to return to the launcher.

### Connect from a computer

If you enabled SSH, open **IP Panel** to find the device address. On your computer, run `ssh your_username@device_ip` and use the account you created during setup.

## 5. Use the Hack tools

Open **hack** on Home. These five graphical tools are already installed; no extra tool download is needed.

![Hack menu: scroll down to reach Packet Review.](images/hack.png)
![A scan in progress: wait for results, or hold Shift to close the tool.](images/nmap-lan-scanner-progress.png)

### Pick the tool you need

| Tool | What to do |
| --- | --- |
| Nmap LAN Scanner | Choose an interface, then Discover LAN devices. Select a device to scan its ports, services, or installed NSE scripts. |
| ARP Scan | Choose an interface, then discover devices on the local network. |
| MAC Changer | Set a random or manual MAC, or restore the previous setting. Changing it may disconnect WiFi and SSH. |
| TCPDump | Capture up to 100 packets or 20 seconds. The capture saves to a PCAP file. |
| Packet Review | Open a saved capture to view packet details and a summary. |

### While a tool is working

Watch the activity bar and elapsed time. The bar shows that work is running; it is not an exact percentage. Wait for results, or hold Shift for about **2 seconds** to close the current custom tool.

Nmap's full NSE library is installed. Router blocking needs a separately configured managed router. WiFi Survey is not included in this release.

## 6. Lock, adjust, and power off

### Lock your screen

Open **settings > System > Lock screen**, or press **Sym + L** on a custom launcher page.

![Lock screen: type your system password and press Enter.](images/lock-screen.png)

To unlock, type your **current system password** and press Enter / OK. There is no separate PIN. Backspace deletes a character; Esc clears the text. Incorrect passwords add a short delay before another attempt.

Locking protects the local launcher screen. It does not switch off SSH or encrypt the card.

### Change brightness or volume

Open **settings > Display & sound**. The original Fn brightness, volume, and screenshot keys also keep working.

### Shut down safely

1. Open **settings > Power > Power off** and confirm.
2. Wait for shutdown to finish, then move the hardware switch to OFF.
3. To start again, move the switch back to ON.

Choose **Reboot** for a full system restart. **Restart shell** restarts only your launcher.

### Updates and backups

Use the App Store for apps. The launcher has a separate signed GitHub updater under **Settings > Updates & tools**; its repository is blank until a maintainer supplies it. Back up personal files before writing a new system image.
