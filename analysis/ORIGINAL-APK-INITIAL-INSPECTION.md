# MAX APK inspection (initial)

Date: 2026-12-17

## Input examined

- File: `ru.oneme.app-6954.apk`
- Size: 43,159,975 bytes
- SHA-256: `3673f5f63628725a09d4365099368dc51cf95b62f8512689c3b17555b7a5262e`

## Confirmed archive facts

- APK is a ZIP archive with 2,638 entries.
- It contains three DEX bytecode files:
  - `classes.dex` — 7,018,544 bytes
  - `classes2.dex` — 10,401,828 bytes
  - `classes3.dex` — 7,159,704 bytes
- It contains native libraries, including `lib/arm64-v8a/libmax.so` and WebRTC/media/image-processing libraries.
- The only filename matching a WebView-related resource in the archive listing is `res/raw/webview_share.js`.
- Assets include theme/pattern resources such as `assets/max_colors_schemes.bin` and several SVG pattern files.

## What this does and does not establish

This is an initial container/archive inspection, not a full decompilation. The presence of DEX files and native libraries does not by itself identify all UI implementation details or prove that the app's complete interface can be replaced with CSS.

No modified APK has been built or tested. No claim is made that ads have been removed or that chats, calls, login, push notifications, or updates would continue working after modification.

## Next technical work

1. Decode the binary Android manifest and inspect package metadata, components, permissions, and SDK levels.
2. Decompile DEX code and map the app's theme, navigation, promotional/ad surfaces, and any WebView entry points.
3. Identify supported, local-only customization hooks before attempting changes.
4. Only then produce a patch and build/test plan. Do not bypass authentication, server controls, DRM, or app-signature protections.

## Design direction

The requested MAX YOU visual direction is a dark glass-like interface with violet accents. The existing CSS in `design/MAX-YOU-GLASS-DARK.css` is a design reference, not a drop-in patch for native Android screens.
