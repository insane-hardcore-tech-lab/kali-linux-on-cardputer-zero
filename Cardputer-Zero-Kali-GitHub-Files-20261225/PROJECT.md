# Kali Linux on Cardputer Zero

A small-screen Kali ARM64 system for M5Stack Cardputer Zero, with a custom boot launcher, an English interface, and access to the original M5 APPLaunch.

![Kali Home](docs/images/home.png)

## Start here

- [Quick start](docs/QUICK_START.md)
- [Illustrated user guide](docs/USER_GUIDE.md)
- [Printable guide](docs/User-Guide.en.pdf)
- [Keyboard controls](docs/KEYBOARD.md)
- [Release information](docs/RELEASES.md)
- [Contributing](CONTRIBUTING.md)

## One Home screen, five sections

| Section | Purpose |
| --- | --- |
| menu | Launch graphical apps in a two-row, five-column grid. |
| hack | Open the installed graphical network tools. |
| settings | Adjust display and sound, lock the screen, and manage power. |
| wifi | Scan, connect, disconnect, and manage saved networks. |
| term | Open the Kali terminal. |

![App Menu](docs/images/menu.png)

The launcher starts automatically in landscape. Initial account, password, WiFi, and SSH setup runs once on a fresh image. The original M5 launcher remains available through **M5 Built-in Apps**. Press **Esc + Tab** there to return to Kali Home.

## Included graphical network tools in the 1.12.0 image

Nmap LAN Scanner, ARP Scan, MAC Changer, TCPDump, and Packet Review are grouped under Hack. WiFi Survey is not included in that release. Use the tools on networks you own or are authorized to assess.

![Hack tools](docs/images/hack.png)

## Downloads

Open this repository's **Releases** page for its available downloads. Check the version and SHA-256 before writing an image. System images belong in release assets, rather than the Git source tree.

This documentation reflects the local 1.12.0 release materials. It does not assert that a particular file has already been uploaded to GitHub. Screenshots are examples rendered by the release software; installed apps and live readings can differ.

Project integration code uses GPL-3.0-only. Included third-party software, trademarks, and artwork retain their own terms; see [licensing](LICENSING.md). This is a community project, with no claim of official M5Stack or Kali endorsement.
