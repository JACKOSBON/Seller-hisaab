#!/usr/bin/env python3
"""cap add android ke baad chalao: QR scan ke liye CAMERA permission jodta hai."""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
manifest = root / "android/app/src/main/AndroidManifest.xml"
if not manifest.exists():
    sys.exit(f"AndroidManifest.xml nahi mila: {manifest}")
text = manifest.read_text()
if "android.permission.CAMERA" not in text:
    text = text.replace(
        '<uses-permission android:name="android.permission.INTERNET" />',
        '<uses-permission android:name="android.permission.INTERNET" />\n'
        '    <uses-permission android:name="android.permission.CAMERA" />')
    manifest.write_text(text)
    print("AndroidManifest: CAMERA permission jud gayi")
else:
    print("CAMERA permission pehle se hai")
