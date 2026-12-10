# Open RTSP Camera Directory

Manufacturer-documented stream formats for 25 IP-camera/recorder brands, including explicit **unknown/discovery-only** paths. Useful for preparing a local VLC or FFmpeg test, not proof that every model works with an analytics product.

## Use the data

`cameras.json` is the exact Horus canonical `tool-cameras.json` snapshot. Each record has a primary source, checked date, device-family notes, main/sub paths and separate recorder paths. `null` means **do not guess a URI**: use the authorised device interface or ONVIF media profile discovery.

- [Interactive camera guides](https://horusapp.io/cameras/)
- [Free browser RTSP builder](https://horusapp.io/tools/rtsp-url-finder/)
- [Per-brand source and test reference](BRANDS.md)

The website's expanded cohort is a staged release dependency; the JSON is independently usable. Inclusion is not a Horus certification, a firmware guarantee or permission to access a camera.

## Test on your own network

Replace placeholders only in a trusted local viewer. Never commit real credentials, Protect stream keys, private addresses or footage. Shell history and process arguments can expose secrets; prefer your viewer's credential prompt.

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:<port>/<documented-path>"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:<port>/<documented-path>" -t 10 -an -f null -
```

A successful decode establishes only that client/configuration. Main and sub labels do not guarantee a codec. Check the actual camera, recorder channel, configured port, permission and local route before changing hardware.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Provide a primary manufacturer source, exact family/firmware scope, channel numbering and review date. Do not generalise one product's endpoint to a whole brand. A missing path is better than an invented one.

The structured database and original notes are MIT licensed. Linked manufacturer manuals and trademarks retain their owners' rights. No manufacturer article, logo or model weights are redistributed.

Maintained by the [Horus AI](https://horusapp.io/) team at AG Intelligence Ltd.

The source SHA-256 in `provenance.json` normalises CRLF to LF before hashing UTF-8 bytes, so Windows and Linux agree. `python validate.py` checks this receipt as well as the data shape.
