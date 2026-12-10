# Evidence-first contributions

1. Open an issue identifying the exact device family and firmware, with a manufacturer manual/support URL.
2. State camera versus recorder, stream/profile meaning, channel indexing, configured port and codec limitations.
3. Never include a real password, stream token, serial number, address or private clip.
4. Keep unsupported paths null and add authorised ONVIF discovery guidance when appropriate.
5. Run `python validate.py`. The maintainer synchronises accepted facts with the Horus canonical source before regenerating the distributable.

A screenshot or a matching brand alone does not prove model compatibility. Do not post unverified universal paths or perform scans against devices you do not control.
