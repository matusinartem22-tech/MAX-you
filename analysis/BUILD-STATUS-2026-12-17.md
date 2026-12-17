# MAX YOU — APK work status

Date: 2026-12-17

## Input APK verified
- File: `ru.oneme.app-6954(2).apk`
- Size: 43,159,975 bytes
- SHA-256: `3673f5f63628725a09d4365099368dc51cf95b62f8512689c3b17555b7a5262e`
- ZIP entries: 2,638
- DEX files: `classes.dex`, `classes2.dex`, `classes3.dex`
- Native library present: `lib/arm64-v8a/libmax.so`
- Theme-related asset present: `assets/max_colors_schemes.bin`
- Web-related resource found by filename: `res/raw/webview_share.js`

## Current result
This is an inventory of the APK archive only. It is **not** a decompilation or a successful modification. No modified APK has been built or tested, and no APK asset has been attached to the GitHub release.

## Build blocker
The current execution environment has Java but does not have Android reverse-engineering/build tools installed (`apktool`, `jadx`, `aapt`, `apksigner`, `zipalign`) or an Android SDK configured. The APK contains multiple DEX files and native libraries, so changing only a CSS file would not reliably replace the native app UI.

## Safe next steps
1. Decompile and inspect manifest/resources/code using Android build tools.
2. Identify supported local theme/resource customization points.
3. Make a minimal visual change without bypassing authentication, server controls, or app security.
4. Rebuild, sign with a new test key, and test installation and core flows.
5. Attach the tested APK to the release only after successful validation.

**Do not install or advertise the original APK as MAX YOU.**
