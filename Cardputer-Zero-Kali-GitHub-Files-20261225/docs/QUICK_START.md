# Quick start

## Prepare the card

1. Back up a **16 GB or larger microSD card**.
2. Download a release image and its matching SHA-256 file from this repository's Releases page.
3. Verify the download. With Python 3 installed, place the image and checksum file together and run:

   ```bash
   python tools/verify_release.py /path/to/image.img.xz.sha256
   ```

4. Select the downloaded `.img.xz` and the correct card in M5 Imager. Write it and complete verification. If necessary, extract the `.img` first and select that instead.
5. Insert the card and turn on the Cardputer. Keep power connected while storage preparation finishes.

Writing a system image replaces the card's contents.

## Set up once

Choose **Begin setup**, create your username and password, connect WiFi or continue offline, and choose whether to enable SSH. Review the summary and select **Apply setup**. Later boots go directly to the launcher.

![First-boot WiFi selection](images/wizard-wifi.png)

## Use your launcher

Move with the arrow keys. Press **Enter / OK** to open an item and tap **Esc** to go back. The five Home buttons are **menu**, **hack**, **settings**, **wifi**, and **term**.

![Home screen](images/home.png)

Select **M5 Built-in Apps** inside Menu to enter the official launcher. Press **Esc + Tab** together to return to your Kali launcher.

## Finish using the device

Choose **settings > Power > Power off**, wait for shutdown, then move the hardware switch to OFF. For a screen lock, choose **settings > System > Lock screen** and unlock with your current system password.

[Full illustrated guide](USER_GUIDE.md) · [Keyboard controls](KEYBOARD.md)
