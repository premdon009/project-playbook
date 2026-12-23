# Mobile and desktop apps

For apps that people install. See also [shared layers](shared-layers.md).

Ask first whether a website that can be installed (a progressive web app) is enough. It needs no store, no signing and no update channel.

### Mobile framework
- **Default:** [Flutter](https://docs.flutter.dev/), because one codebase looks and behaves the same on both systems.
- **Alternatives:** [React Native](https://reactnative.dev/docs/environment-setup) with [Expo](https://docs.expo.dev/) if the team knows React (its own docs recommend starting with a framework such as Expo); [Compose Multiplatform](https://kotlinlang.org/compose-multiplatform/) for Kotlin teams.
- **Don't use the default when:** the app depends on brand-new system features, widgets or a watch. Write it natively.
- **Licence:** Flutter BSD-3-Clause; React Native MIT; Expo MIT; Compose Multiplatform Apache-2.0.
- **Checked:** 2026-12-23

### Desktop framework
- **Default:** [Tauri](https://tauri.app/start/), because installers are small and the app must ask for each system right.
- **Alternatives:** [Electron](https://www.electronjs.org/docs/latest/) when every machine must show exactly the same browser engine; [Flutter](https://docs.flutter.dev/platform-integration/desktop) if you already have the mobile app.
- **Don't use the default when:** nobody can write a little Rust, or old system web views break your screens.
- **Licence:** Tauri MIT or Apache-2.0; Electron MIT; Flutter BSD-3-Clause.
- **Checked:** 2026-12-23

### Data on the device
- **Default:** SQLite, through [Drift](https://drift.simonbinder.eu/) in Flutter or your framework's own SQLite module. Keep keys and tokens in the system's key store.
- **Alternatives:** [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) for Electron.
- **Don't use the default when:** the app only shows live data. Keep nothing then.
- **Licence:** SQLite public domain; Drift MIT; better-sqlite3 MIT.
- **Checked:** 2026-12-23

### Tests on devices
- **Default:** the framework's own tests, plus [Maestro](https://docs.maestro.dev/) for the main journeys.
- **Alternatives:** [Appium](https://appium.io/docs/en/latest/) for one tool across many platforms.
- **Don't use the default when:** you need deep control of the device. Test on at least one old, slow, real phone in any case.
- **Licence:** Maestro Apache-2.0; Appium Apache-2.0.
- **Checked:** 2026-12-23

### Store builds
- **Default:** [fastlane](https://docs.fastlane.tools/), because it automates signing, screenshots and uploads on your own CI.
- **Alternatives:** [EAS Build](https://docs.expo.dev/build/introduction/) for Expo apps without a Mac.
- **Don't use the default when:** you release twice a year by hand. Write the steps down instead.
- **Licence:** fastlane MIT; EAS Build is a paid service with a free tier.
- **Checked:** 2026-12-23

### Signing
- **Default:** the platform's own route. On macOS, sign with a Developer ID and [notarize](https://support.apple.com/guide/security/app-code-signing-process-sec3ad8e6e53/web). On Windows, use a publicly trusted certificate kept in hardware or a cloud signing service. On Android, use the store's key service and keep the upload key safe.
- **Alternatives:** distribution only through the stores, which sign for you.
- **Don't use the default when:** only your own managed devices run it. An internal certificate is then enough.
- **Licence:** notarize: a paid Apple developer membership is needed. Certificates and store accounts have their own terms and costs.
- **Checked:** 2026-12-23

Two dates to plan for:

* Publicly trusted code-signing certificates last [at most 460 days](https://cabforum.org/2025/11/17/ballot-csc-31-maximum-validity-reduction/) since 2026-03-01.
* Android has started to require [verified developers](https://developer.android.com/developer-verification), first in four countries from 2026-09-30, and worldwide from 2027.

### Updates for desktop apps
- **Default:** the updater of your framework, such as [Tauri updater](https://tauri.app/plugin/updater/) or [electron-builder](https://www.electron.build/). Updates must be signed, and the app must check the signature.
- **Alternatives:** [Velopack](https://docs.velopack.io/) for other frameworks on all systems; [Sparkle](https://sparkle-project.org/documentation/) for native macOS apps.
- **Don't use the default when:** a store or company tool updates the app. Offer a beta channel and a way back in any case.
- **Licence:** Tauri updater MIT or Apache-2.0; electron-builder MIT; Velopack MIT; Sparkle MIT, with some bundled parts under similar licences.
- **Checked:** 2026-12-23

### Crash reports
- **Default:** [Sentry](https://docs.sentry.io/), because it groups crashes and reads the symbol files of all common frameworks. Ask for consent where the law wants it, and remove personal data.
- **Alternatives:** the crash reports in the [Google Play](https://developer.android.com/google/play/vitals) and Apple consoles, which need no extra code.
- **Don't use the default when:** the app must not contact any server. Write a crash file and let the user send it.
- **Licence:** Sentry's server is FSL-1.1-Apache-2.0, which is source-available, and its app SDKs are MIT; Google Play reports are part of the store account.
- **Checked:** 2026-12-23

### Security
- **Default:** [OWASP MASVS](https://mas.owasp.org/MASVS/) as the list to check against.
- **Alternatives:** [OWASP ASVS](https://asvs.owasp.org/) for the server behind the app.
- **Don't use the default when:** the app stores nothing and signs nobody in. Check storage and network items only.
- **Licence:** OWASP MASVS CC BY-SA 4.0; OWASP ASVS CC BY-SA 4.0.
- **Checked:** 2026-12-23
