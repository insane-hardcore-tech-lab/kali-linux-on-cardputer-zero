# Contributing

Please keep changes small and describe the behavior before and after your change.

## Project conventions

- Keep visible interface text in English and readable on the landscape display.
- Preserve the native keyboard, display, battery, WiFi, and power behavior.
- Keep the custom launcher and official M5 launcher return paths separate.
- Preserve native Fn brightness, volume, and screenshot controls.
- Keep graphical network tools in Hack, rather than duplicating them in both launchers.
- Bound retries and background tasks; a failed launcher must have a usable fallback.

## Pull requests

State the release or commit you tested, the affected pages, and whether testing used a real Cardputer or only a build environment. Include screenshots for visible changes. Do not describe untested hardware behavior as verified.

Follow the license of each file you change. New original project integration code is GPL-3.0-only. Keep third-party notices and identify the origin of imported code or artwork.

Never commit passwords, WiFi profiles, private keys, session recordings containing credentials, or personal capture files. Keep images and large release archives in Releases.
