# Release information

## 1.12.0 reference assets

The following names and hashes come from the local release record. Match them only to these exact files; another version requires its own manifest.

| File | Size in bytes |
| --- | ---: |
| `kali-cardputerzero-arm64-1.12.0-final.img.xz` | 1,909,339,708 |
| `kali-cardputerzero-arm64-1.12.0-final.img` | 9,946,791,936 |

The compressed image is below 2 GB. The extracted image needs more space. Use a 16 GB or larger card.

See [the reference manifest](../release/1.12.0-reference.json) and [SHA256SUMS](../release/1.12.0-SHA256SUMS).

## What the local validation records establish

The recorded checks passed for full decompression and 105 ARM userland tests. Protected kernel, driver, boot, and package files were recorded unchanged. The records do **not** include physical cold-boot verification or physical access-point authentication testing for this image. Those checks still need real-device confirmation; do not present the image as hardware-certified.

## For maintainers

1. Upload the compressed image as a release asset, along with its matching SHA-256 file.
2. Include release notes with the version, changes, actual tests, and remaining limitations.
3. When distributing GPL-covered binaries, provide the corresponding source and build material required by their licenses. This documentation pack is not corresponding source.
4. Generate new hashes for new files; never reuse this version's hashes after changing an image.

GitHub upload availability is separate from this local reference record. This pack does not publish a release.
