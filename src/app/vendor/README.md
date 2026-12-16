# 02-A vendor input policy

No third-party copies are maintained in this src directory. The build reads the exact, immutable research originals in docs/01/third_party, checks their Git blob SHA-1 and copies/compiles them to dist/app/vendor.

- Howler v2.2.4: dist/howler.core.min.js (MIT)
- idb-keyval v6.3.0: src/index.ts -> ES2022 module (Apache-2.0)

This document is not shipped in dist. Use scripts/build.mjs, not a CDN.
