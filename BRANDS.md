# Documented brand families

Paths are manufacturer-documented templates, not camera compatibility certification. Configured ports and firmware take precedence. URL credentials must be percent-encoded; examples are placeholders.

## Hikvision

Hikvision combines the one-based channel with 01 for main or 02 for sub. A standalone camera commonly starts on channel 1.

The same documented channel pattern covers NVR, DVR and encoder access. Read the configured RTSP port: the linked US guide distinguishes 554 and 10554 in its examples rather than establishing one port for every authenticated deployment.

| Selection | Documented path |

| --- | --- |

| main | /Streaming/channels/{channel}01 |

| sub | /Streaming/channels/{channel}02 |

| nvrMain | /Streaming/channels/{channel}01 |

| nvrSub | /Streaming/channels/{channel}02 |

Example service: RTSP port 554. Reviewed 2026-12-07.

[Manufacturer source](https://supportusa.hikvision.com/support/solutions/articles/17000129064-how-do-i-get-my-rtsp-stream-)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/Streaming/channels/101"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/Streaming/channels/101" -t 10 -an -f null -
```

### Troubleshooting

- Confirm the device RTSP port; authenticated examples may use 10554.
- Use the recorder channel, not the camera IP suffix.
- Check RTSP account permissions and stream encryption settings.

## Dahua

Dahua documents cam/realmonitor with one-based channel and subtype 0 for main or 1 for sub. Start with the service port configured on the device.

For a recorder, verify its exposed channel mapping and supported stream URI in the recorder manual; the table illustrates the common channel-based format, not a universal NVR certification.

| Selection | Documented path |

| --- | --- |

| main | /cam/realmonitor?channel={channel}&subtype=0 |

| sub | /cam/realmonitor?channel={channel}&subtype=1 |

| nvrMain | /cam/realmonitor?channel={channel}&subtype=0 |

| nvrSub | /cam/realmonitor?channel={channel}&subtype=1 |

Example service: RTSP port 554. Reviewed 2026-12-07.

[Manufacturer source](https://material.dahuasecurity.com/uploads/cpq/DOR/PUM0005750/All-in-one%20Active%20Deterrence%20Camera_User%27s%20Manual_V1.0.0.pdf)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/cam/realmonitor?channel=1&subtype=0"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/cam/realmonitor?channel=1&subtype=0" -t 10 -an -f null -
```

### Troubleshooting

- Confirm RTSP is enabled and the account may view the channel.
- Do not confuse subtype with the recorder channel number.
- Use the normal compatible codec profile for the first client test.

## Axis

Axis uses /axis-media/media.amp by default. A configured streamprofile can select a named profile; Axis has no universal main/sub profile name.

For supported multi-input devices, the camera query selects the source. This is a device input selector, not a universal Axis NVR relay endpoint; obtain the actual recorder URI if connecting through a recorder.

| Selection | Documented path |

| --- | --- |

| main | /axis-media/media.amp |

| sub | /axis-media/media.amp?streamprofile=<sub-profile> |

| nvrMain | /axis-media/media.amp?camera={channel} |

| nvrSub | /axis-media/media.amp?camera={channel}&streamprofile=<sub-profile> |

Example service: RTSP port 554. Reviewed 2026-12-07.

[Manufacturer source](https://developer.axis.com/video-streaming-and-recording/video-streaming/reference/rtsp-endpoints/)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/axis-media/media.amp"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/axis-media/media.amp" -t 10 -an -f null -
```

### Troubleshooting

- Create or select a real named stream profile before replacing <sub-profile>.
- Check multi-sensor view and camera input identifiers.
- A default endpoint can inherit device codec settings rather than a fixed codec.

## Reolink

Current Reolink guidance uses Preview_01_main and Preview_01_sub. Legacy h264Preview paths occur on some firmware; use the current model documentation.

Reolink NVR channels use the same two-digit Preview pattern with recorder credentials. Home Hub channel mapping needs checking; supported battery devices can sleep or limit viewing sessions, making continuous analytics unsuitable.

| Selection | Documented path |

| --- | --- |

| main | /Preview_{channel02}_main |

| sub | /Preview_{channel02}_sub |

| nvrMain | /Preview_{channel02}_main |

| nvrSub | /Preview_{channel02}_sub |

Example service: RTSP port 554. Reviewed 2026-12-07.

[Manufacturer source](https://support.reolink.com/articles/900000630706-Introduction-to-RTSP/)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/Preview_{channel02}_main"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/Preview_{channel02}_main" -t 10 -an -f null -
```

### Troubleshooting

- Enable the RTSP service in device port settings.
- Check model support and any hub requirement before testing.
- Do not assume a battery camera supplies a continuous analytics stream.

## Uniview

Uniview IPC live streams use /media/video1 for main and /media/video2 for sub in the documented general format.

Uniview NVR paths differ from direct IPC paths: /unicast/c{channel}/s0/live selects the main stream and s1 the sub stream. The channel is one based; special multi-lens models can have additional stream arrangements.

| Selection | Documented path |

| --- | --- |

| main | /media/video1 |

| sub | /media/video2 |

| nvrMain | /unicast/c{channel}/s0/live |

| nvrSub | /unicast/c{channel}/s1/live |

Example service: RTSP port 554. Reviewed 2026-12-07.

[Manufacturer source](https://www.uniview.com/res/202310/26/20231026_1890323_How%20to%20Get%20the%20URLs%20for%20Uniview%20IPC%20and%20NVR_975509_168459_0.pdf)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/media/video1"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/media/video1" -t 10 -an -f null -
```

### Troubleshooting

- Choose IPC versus NVR before copying the path.
- Use the exposed NVR channel rather than the camera address.
- Check fisheye and multi-lens stream mappings in the model manual.

## Hanwha Vision

Hanwha camera endpoints select a numbered profile using /profileN/media.smp. Profile 1 and 2 below are examples; confirm which configured profile provides your intended main or sub workload.

NVR LiveChannel numbering is zero based and can select a profile explicitly. Use the last configured Device Port (for example a 554–558 range uses 558); camera RTSP port and recorder Device Port are different settings.

| Selection | Documented path |

| --- | --- |

| main | /profile1/media.smp |

| sub | /profile2/media.smp |

| nvrMain | /LiveChannel/{channel0}/media.smp/profile=1 |

| nvrSub | /LiveChannel/{channel0}/media.smp/profile=2 |

Example service: RTSP port 554. Reviewed 2026-12-07.

[Manufacturer source](https://support.hanwhavision.com/hc/en-001/articles/47782445700243-RTSP-URL-Information-for-Hanwha-Devices)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/profile1/media.smp"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/profile1/media.smp" -t 10 -an -f null -
```

### Troubleshooting

- Profile numbers represent configured profiles, not universal main/sub assignments.
- UI channel 1 maps to LiveChannel/0.
- Check the last Device Port for an NVR, not only the camera default.

## Bosch

Bosch VIP streaming uses the root RTSP path, with inst=2 selecting the second stream. The line parameter selects an input on supported multi-channel devices.

The line examples below concern device inputs. They do not establish a universal NVR or Video Recording Manager live relay URL; obtain that URI from the actual recorder or management configuration. nvrMain: Device input only: /?line={channel}&inst=1; recorder URI must be verified. nvrSub: Device input only: /?line={channel}&inst=2; recorder URI must be verified.

| Selection | Documented path |

| --- | --- |

| main | /?line={channel}&inst=1 |

| sub | /?line={channel}&inst=2 |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-07.

[Manufacturer source](https://knowledge.keenfinity-group.com/video-systems/article/how-is-rtsp-usage-supported-with-bosch-vip-devices)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/?line=1&inst=1"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/?line=1&inst=1" -t 10 -an -f null -
```

### Troubleshooting

- Keep stream instance and input line separate.
- Check firmware support for the requested codec and transport.
- Do not substitute device input syntax for an unverified recorder URI.

## Ubiquiti UniFi

UniFi Protect lists RTSPS on 7441 and RTSP on 7447. Copy the complete stream URI and key for the desired quality from your authorised Protect configuration; no generic camera-ID formula is verified here.

Protect mediates the shared stream. Main and sub below are descriptive placeholders for separately configured quality outputs, not generated keys or universal recorder channels. nvrMain: Copy full Protect URI for the chosen quality. nvrSub: Copy full Protect URI for the chosen quality.

| Selection | Documented path |

| --- | --- |

| main | /<main-stream-key-from-protect> |

| sub | /<sub-stream-key-from-protect> |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSPS port 7441. Reviewed 2026-12-07.

[Manufacturer source](https://help.ui.com/hc/en-us/articles/218506997-Required-Ports-Reference)

```text
vlc --rtsp-tcp "rtsps://<username>:<password>@<camera-host>:7441/<main-stream-key-from-protect>"
ffmpeg -rtsp_transport tcp -i "rtsps://<username>:<password>@<camera-host>:7441/<main-stream-key-from-protect>" -t 10 -an -f null -
```

### Troubleshooting

- Copy the full URI, including any query and key, from your own Protect console.
- Never paste the private stream key into this website.
- Confirm RTSPS support in the exact client; do not blindly rewrite the scheme or port.

## Lorex

Lorex documents cam/realmonitor with a selected channel, subtype 0 for main or 1 for sub, and default RTSP port 554 for certain supported devices.

The official guide covers selected DVR/NVR and IP camera models. Check the recorder channel and RTSP service in its menu; this is not a claim that cloud-only or wire-free Lorex devices expose the same endpoint.

| Selection | Documented path |

| --- | --- |

| main | /cam/realmonitor?channel={channel}&subtype=0 |

| sub | /cam/realmonitor?channel={channel}&subtype=1 |

| nvrMain | /cam/realmonitor?channel={channel}&subtype=0 |

| nvrSub | /cam/realmonitor?channel={channel}&subtype=1 |

Example service: RTSP port 554. Reviewed 2026-12-07.

[Manufacturer source](https://www.lorex.com/blogs/help/ip-cameras-using-real-time-streaming-protocol-rtsp-with-your-dvr-nvr)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/cam/realmonitor?channel=1&subtype=0"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/cam/realmonitor?channel=1&subtype=0" -t 10 -an -f null -
```

### Troubleshooting

- Confirm the exact model supports third-party RTSP.
- Use recorder credentials for a recorder stream.
- Check the configured RTSP port rather than assuming the app service port.

## Amcrest

Amcrest documents cam/realmonitor for IP cameras. The camera example uses channel=1 and subtype=0; verify the enabled sub stream before selecting subtype=1.

The linked Amcrest guide separately documents h264Preview_01_main for NVR/DVR access. Select the recorder format when appropriate instead of assuming all Amcrest devices share the IP-camera path.

| Selection | Documented path |

| --- | --- |

| main | /cam/realmonitor?channel={channel}&subtype=0 |

| sub | /cam/realmonitor?channel={channel}&subtype=1 |

| nvrMain | /h264Preview_{channel02}_main |

| nvrSub | /h264Preview_{channel02}_sub |

Example service: RTSP port 554. Reviewed 2026-12-07.

[Manufacturer source](https://support.amcrest.com/hc/en-us/articles/360061228311-Accessing-Amcrest-Products-Using-RTSP)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/cam/realmonitor?channel=1&subtype=0"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/cam/realmonitor?channel=1&subtype=0" -t 10 -an -f null -
```

### Troubleshooting

- Select the IP camera or NVR/DVR path for the actual device.
- Smart Home models can have separate RTSP requirements.
- Verify recorder channel numbering and the requested stream against its manual.

## VIVOTEK

Read Configuration → Network → Streaming protocols. Access names are configurable; live.sdp and live2.sdp are documented examples, not immutable endpoints.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | /live.sdp |

| sub | /live2.sdp |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://vivotek.zendesk.com/hc/en-001/articles/900005560446--All-cameras-Anystream-compatible-How-to-use-the-Anystream-functionality-in-VIVOTEK-cameras)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/live.sdp"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/live.sdp" -t 10 -an -f null -
```

### Troubleshooting

- Check the Anystream capability flag before choosing dynamic streams.

## Milesight

The linked parking camera manual documents main, sub and third stream access. Confirm the same path in the manual for another Milesight family.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | /main |

| sub | /sub |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://www.milesight.com/support/download/document-center/intelligent-traffic/parking/en/user-manual/rtsp.html)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/main"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/main" -t 10 -an -f null -
```

### Troubleshooting

- The /third endpoint is a third stream, not a third recorder channel.

## TP-Link VIGI

TP-Link documents stream1 for high-quality video and stream2 for the lower-quality feed. The local camera account must have stream access.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | /stream1 |

| sub | /stream2 |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://www.tp-link.com/us/support/faq/3718/)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/stream1"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/stream1" -t 10 -an -f null -
```

### Troubleshooting

- A VIGI mobile preview does not establish permissions for a separate RTSP client.

## Avigilon

Obtain the actual URI through authorised ONVIF profile discovery. The example third-party camera URI in the support article is not an Avigilon hardware endpoint.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | Discover from device; no generic recorder path asserted |

| sub | Discover from device; no generic recorder path asserted |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://support.avigilon.com/s/article/stream-rtsp-from-onvif-camera-in-vlc)

### Troubleshooting

- Alta and Unity are different architectures; identify the installed product first.

## Panasonic i-PRO

The command-interface document shows DESCRIBE on /Src/MediaInput/stream_1. Read the stream configuration rather than inventing a second profile URI.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | /Src/MediaInput/stream_1 |

| sub | Discover from device; no generic recorder path asserted |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://i-pro.com/products_and_solutions/sites/default/files/2025-10/Command%20interface%20iPRO_H.265models_ver1.14.pdf)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/Src/MediaInput/stream_1"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/Src/MediaInput/stream_1" -t 10 -an -f null -
```

### Troubleshooting

- RTSP DESCRIBE, SETUP and PLAY examples are different protocol operations.

## Pelco

These Profile100 and Profile101 examples are for Sarix Value. Other Sarix generations use different endpoints; check the precise camera range.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | /media/stream.sdp?profile=Profile100 |

| sub | /media/stream.sdp?profile=Profile101 |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://support.pelco.com/s/article/What-is-the-RTSP-Stream-for-the-Value-range)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/media/stream.sdp?profile=Profile100"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/media/stream.sdp?profile=Profile100" -t 10 -an -f null -
```

### Troubleshooting

- Profile102 is another configured media profile, not recorder channel 102.

## Honeywell

The 60 Series product page documents ONVIF profiles. Request the device media URI from its configured profile; no universal Honeywell path is asserted here.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | Discover from device; no generic recorder path asserted |

| sub | Discover from device; no generic recorder path asserted |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://buildings.honeywell.com/in/en/products/by-category/video-systems/cameras/dome-cameras/60-series-ai-ip-camera)

### Troubleshooting

- Match the 35, 60 or 70 Series and the regional model suffix.

## Sony

The SNC-VB630 documentation describes H.264/JPEG and ONVIF support. Discover the media URI for the installed model instead of copying an undocumented universal path.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | Discover from device; no generic recorder path asserted |

| sub | Discover from device; no generic recorder path asserted |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://pro.sony/en_HN/pdf/snc-vb630)

### Troubleshooting

- Match firmware documentation to the SNC generation before selecting an ONVIF profile.

## Provision-ISR

Provision-ISR publishes separate camera and recorder documentation. Obtain the configured RTSP URI from the exact IPC manual or authorised ONVIF discovery.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | Discover from device; no generic recorder path asserted |

| sub | Discover from device; no generic recorder path asserted |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://provision-isr.com/ipcameras/)

### Troubleshooting

- Do not interchange camera RTSP settings with recorder playback endpoints.

## Tiandy

The TC-C38XS V4.0 page lists RTSP and ONVIF S/T/G/M. Use the installed device profile to obtain its URI; this page does not guess a vendor-wide path.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | Discover from device; no generic recorder path asserted |

| sub | Discover from device; no generic recorder path asserted |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://en.tiandy.com/pro-2023790/63692701.html)

### Troubleshooting

- The complete lens and hardware specification matters; TC-C38XS variants differ.

## Swann

Swann support limits RTSP access to supported models. EliteX recorder /XY syntax uses zero-based X for the channel and Y=0 for main or 1 for sub.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | Discover from device; no generic recorder path asserted |

| sub | Discover from device; no generic recorder path asserted |

| nvrMain | /{channel0}0 |

| nvrSub | /{channel0}1 |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://support.swann.com/hc/en-us/articles/60259789314713-Access-Your-Swann-Camera-Using-RTSP)

### Troubleshooting

- Battery and app-only products must not inherit an EliteX recorder template.

## ANNKE

ANNKE documents the Streaming/Channels path, with 101 for the first main stream and 102 for its sub stream. Use the configured RTSP service port.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | /Streaming/Channels/{channel}01 |

| sub | /Streaming/Channels/{channel}02 |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://help.annke.com/hc/en-us/articles/900005370266-Annke-Vision-How-to-Live-Stream-Your-ANNKE-Device-on-YouTube-by-FFmpeg)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/Streaming/Channels/101"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/Streaming/Channels/101" -t 10 -an -f null -
```

### Troubleshooting

- An HTTP or recorder server port is not the RTSP streaming port.

## Foscam

This manual family documents videoMain and videoSub. Older Foscam families can use another configured port; consult the exact model manual.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | /videoMain |

| sub | /videoSub |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://www.foscam.com/Uploads/usermanual/homecamera/User%20Manual%20for%20R2%20R4%20R2C%20R2E_V2.6_English.pdf)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/videoMain"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/videoMain" -t 10 -an -f null -
```

### Troubleshooting

- Disable automatic camera patrol movement for a fixed counting boundary.

## MOBOTIX

Recent Mx7 RTP mode uses profile0 through profile3. ONVIF mode instead uses onvif-default0, while Genetec integration has another endpoint.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | /stream/profile0 |

| sub | /stream/profile1 |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 554. Reviewed 2026-12-10.

[Manufacturer source](https://community.mobotix.com/t/rtsp-streaming-with-mobotix-cameras/4912)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:554/stream/profile0"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:554/stream/profile0" -t 10 -an -f null -
```

### Troubleshooting

- Legacy MxPEG video is not interchangeable with an H.264 RTSP profile.

## GeoVision

The GV-CR1320 manual documents CH001.sdp on RTSP port 8554. Other GeoVision products require their own manual; a second-stream endpoint is not inferred.

Use the recorder manual and its authorised channel mapping; direct-camera examples do not establish a recorder endpoint.

| Selection | Documented path |

| --- | --- |

| main | /CH001.sdp |

| sub | Discover from device; no generic recorder path asserted |

| nvrMain | Discover from device; no generic recorder path asserted |

| nvrSub | Discover from device; no generic recorder path asserted |

Example service: RTSP port 8554. Reviewed 2026-12-10.

[Manufacturer source](https://dlcdn.geovision.com.tw/Manual/Access-Control/CR1320/GV-CR1320_UserManual.pdf)

```text
vlc --rtsp-tcp "rtsp://<username>:<password>@<camera-host>:8554/CH001.sdp"
ffmpeg -rtsp_transport tcp -i "rtsp://<username>:<password>@<camera-host>:8554/CH001.sdp" -t 10 -an -f null -
```

### Troubleshooting

- Keep a camera video URI separate from access-control event endpoints.
