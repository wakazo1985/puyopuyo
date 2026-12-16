# web-gamepad-starter

A single-file, zero-dependency input layer for adding **game controller support to any website**, plus a live tester page to verify your hardware before you write a line of game code.

Built and verified against an **8BitDo Pro 2 in X mode over USB**, but the input layer is generic — anything Chromium reports as `mapping: "standard"` works, and there's a fallback path for everything else.

**▶︎ [Live tester → htlin222.github.io/web-gamepad-starter](https://htlin222.github.io/web-gamepad-starter/)**

Plug in a controller, press any button, and the page shows you exactly what the browser reports. Open it in Chrome — Safari's Gamepad API support is poor for Bluetooth pads and it has no rumble at all.

![The tester page showing a connected controller, live button values, deadzone visualization, and semantic action states](docs/tester.png)

<sub>Screenshot generated headlessly with a synthetic gamepad — see [Regenerating the screenshot](#regenerating-the-screenshot). The UI and values are real; the button presses are scripted.</sub>

## What's in here

| File | Purpose |
| --- | --- |
| `src/input.js` | **The thing you actually want.** ~250 lines, no dependencies, framework-agnostic. Copy it into your project. |
| `src/main.js` | Wires the input layer to the tester UI. You do **not** need this in your game. |
| `index.html` | The tester page: live button/axis readout, deadzone slider, rebinding, rumble test. |

## Quick start

```bash
pnpm install
pnpm dev          # http://localhost:5173
```

Open it in **Chrome** (Safari's gamepad support is weak and it has no rumble), then **press any button on the controller** — until you do, `navigator.getGamepads()` returns nothing. That's an anti-fingerprinting requirement, not a bug.

Confirm four things on the page before you build anything:

1. `mapping` shows a green **`standard`**. If it doesn't, the problem is your controller's firmware or mode switch — fix it there, don't work around it in JS.
2. Pressing a face button lights up the expected index (see [Button layout](#button-layout)).
3. Releasing the stick returns the dot to dead center and it **stays still**. Drift means you need a bigger deadzone.
4. L2/R2 values ramp continuously from 0.00 to 1.00 rather than snapping between 0 and 1.

---

## Using this in your own site

### 1. Copy one file

```bash
cp src/input.js your-project/src/input.js
```

No build step, no dependencies, no framework assumptions. It's an ES module — `import` it from anywhere.

### 2. Define what your actions are

The core rule: **your game logic never reads `buttons[3]`.** It reads semantic actions. That indirection is what buys you rebinding, keyboard parity, and non-standard-device fallback for free.

```js
import { InputManager } from './input.js'

const input = new InputManager({
  bindings: {
    jump:   { pad: 'FACE_DOWN',  key: 'Space' },
    shoot:  { pad: 'R2',         key: 'KeyJ' },
    reload: { pad: 'FACE_LEFT',  key: 'KeyR' },
    pause:  { pad: 'START',      key: 'Escape' },
  },
  deadzone: 0.12,
}).attach()
```

Every action can have a `pad` binding, a `key` binding, or both — they're OR'd, so keyboard and controller work simultaneously with no extra code.

### 3. Poll once per frame

There are no button events in the Gamepad API. You must poll, and `getGamepads()` returns a **snapshot** — call it fresh every frame, never cache it. `input.poll()` handles this.

```js
function frame() {
  input.poll()                            // exactly once, at the top of the frame

  if (input.justPressed('jump')) player.jump()
  if (input.isDown('shoot'))     player.fire()

  const { x, y } = input.stick('LEFT')    // deadzone already applied
  player.move(x, y)

  const throttle = input.trigger('R2')    // analog 0..1

  requestAnimationFrame(frame)
}
requestAnimationFrame(frame)
```

### React

```jsx
import { useEffect, useRef } from 'react'
import { InputManager } from './input.js'

export function useGamepad(bindings) {
  const ref = useRef(null)
  if (!ref.current) ref.current = new InputManager({ bindings })

  useEffect(() => {
    const input = ref.current.attach()
    let raf = requestAnimationFrame(function loop() {
      input.poll()
      raf = requestAnimationFrame(loop)
    })
    return () => { cancelAnimationFrame(raf); input.detach() }
  }, [])

  return ref.current
}
```

Read it inside your own render/update loop, not in React state — updating state 60× a second will melt your reconciler. Keep gamepad values in refs and drive canvas/DOM imperatively.

### Rebinding

`beginRebind` captures the next button or key the user presses and resolves with the new binding:

```js
await input.beginRebind('jump')   // next pad button OR keyboard key becomes `jump`
localStorage.setItem('bindings', JSON.stringify(input.bindings))
```

Restore on load by passing the parsed object as `bindings` to the constructor.

### Rumble

```js
await input.rumble({ duration: 200, strongMagnitude: 0.9, weakMagnitude: 0.5 })
```

Returns `false` instead of throwing when the device has no actuator. Works reliably over USB; over Bluetooth `playEffect` may resolve without anything actually happening. Never gate game logic on the return value.

The promise resolves when the effect finishes, so `await`ing a long rumble blocks that long. To cut one short:

```js
input.stopRumble()   // → vibrationActuator.reset()
```

Browsers without `vibrationActuator` but with the older `hapticActuators[0].pulse()` (some Firefox builds) fall back to that automatically — single intensity, no strong/weak split.

---

## Deployment checklist

These bite people in production, not in dev:

| Requirement | Detail |
| --- | --- |
| **Secure context** | Gamepad API only works over HTTPS or `localhost`. A plain-HTTP staging server silently returns no gamepads. |
| **User gesture** | The controller doesn't appear until the user presses a button on it. Show a "press any button" prompt — the tester page does this. |
| **Cross-origin iframes** | Need `allow="gamepad"` on the `<iframe>`. Matters if you publish to itch.io, Newgrounds, or embed in a CMS. |
| **No events** | `gamepadconnected` fires once; button presses never fire events. Polling is mandatory. |
| **Snapshot semantics** | `getGamepads()` returns a frozen snapshot. Cache it and your inputs freeze. |
| **Page visibility** | `requestAnimationFrame` stops in background tabs, so polling stops too. Clear held-button state on `visibilitychange` if a stuck input would be bad. |

## Button layout

Standard mapping, as returned when `gamepad.mapping === "standard"`:

| Index | Name in this library | XInput | Notes |
| --- | --- | --- | --- |
| 0 | `FACE_DOWN` | A | |
| 1 | `FACE_RIGHT` | B | |
| 2 | `FACE_LEFT` | X | |
| 3 | `FACE_UP` | Y | |
| 4 / 5 | `L1` / `R1` | LB / RB | |
| 6 / 7 | `L2` / `R2` | LT / RT | **Analog** — read `.value`, not `.pressed` |
| 8 / 9 | `SELECT` / `START` | Back / Start | |
| 10 / 11 | `L3` / `R3` | Stick clicks | |
| 12–15 | `DPAD_UP/DOWN/LEFT/RIGHT` | D-pad | |
| 16 | `HOME` | Guide | Not exposed on every browser |

Axes: `0/1` = left stick X/Y, `2/3` = right stick X/Y. **Y is negative when pushed up.**

### The Nintendo-layout trap

8BitDo controllers use the Nintendo face-button arrangement (A on the right, B on the bottom). In X mode, `buttons[0]` — XInput's A — is the button **physically labeled B** on the shell.

So a prompt reading "Press A to jump" makes users press the wrong button. Two fixes:

- Use positional prompts ("press the bottom face button") or render a button glyph, or
- Swap A↔B and X↔Y in firmware via 8BitDo Ultimate Software.

Otherwise, **leave the controller on its default profile** and do all remapping in JS. Hardware remaps decouple what the browser sees from what the user thinks they pressed, and your code can't detect that it happened.

## Controller setup (8BitDo Pro 2)

Set the switch on the back to **X** (XInput). Verify with:

```bash
# macOS
ioreg -c IOHIDDevice -r -d 1 | grep -iE '"Product"|"VendorID"|"ProductID"|"Transport"'
```

A correctly configured Pro 2 in X mode reports:

| Field | Value |
| --- | --- |
| VendorID | `1118` (`0x045E`, Microsoft) |
| ProductID | `654` (`0x028E`, Xbox 360 Controller) |
| Transport | `USB` |
| macOS driver | `com.apple.gamecontroller.driver.XboxGamepad` |

The other two modes are worse for web: **D mode** (DirectInput) often reports an empty `mapping` string with a scrambled button order, and **S mode** (Switch) is inconsistently recognized across browsers and platforms.

Update the firmware with 8BitDo Firmware Updater before testing — older firmware has enumeration and stick-calibration bugs over Bluetooth. Develop over **USB-C**: lowest latency, most reliable enumeration, and rumble actually works.

The **P1/P2 paddles on the back send no HID codes** and are invisible to the browser. To use them, map them in Ultimate Software to a button your game doesn't otherwise use (L3/R3 are good candidates).

## Deadzones

The Pro 2 uses potentiometer sticks, not Hall effect, so **they drift**. A radial deadzone around `0.12` is a requirement, not an option.

`applyRadialDeadzone()` uses vector magnitude rather than per-axis clamping (which distorts diagonals) and rescales `[deadzone, 1]` back to `[0, 1]` so values don't jump discontinuously as the stick exits the deadzone. Use the tester's slider to find your own unit's floor — 0.12 is a starting point, not a guarantee.

## API

| Member | Returns | Description |
| --- | --- | --- |
| `new InputManager({ bindings, deadzone, triggerThreshold })` | | All options optional |
| `.attach()` / `.detach()` | `this` / `void` | Add/remove window listeners |
| `.poll()` | `void` | Call exactly once per frame |
| `.isDown(action)` | `boolean` | Currently held |
| `.justPressed(action)` | `boolean` | Pressed this frame only |
| `.justReleased(action)` | `boolean` | Released this frame only |
| `.stick('LEFT' \| 'RIGHT')` | `{x, y, magnitude}` | Deadzone applied |
| `.trigger('L2' \| 'R2')` | `number` | Analog `0..1` |
| `.rumble({duration, strongMagnitude, weakMagnitude})` | `Promise<boolean>` | `false` if unsupported |
| `.stopRumble()` | `boolean` | Cancels an in-flight effect |
| `.beginRebind(action)` | `Promise<binding>` | Captures next input |
| `.cancelRebind()` | `void` | |
| `.rawButtons()` / `.rawAxes()` | `array` | Debug UI only — don't use in game logic |
| `.pad` / `.mapping` / `.id` | | Current frame's snapshot and metadata |

## Regenerating the screenshot

```bash
pnpm screenshot     # → docs/tester.png
```

`scripts/screenshot.mjs` boots Vite programmatically, drives headless Chromium with Playwright, and writes a 2× PNG. Run it after any UI change so the README image doesn't drift.

**Playwright cannot see a real controller.** There is no CDP domain for injecting HID devices, and headless Chromium has no gamepad access at all — so a naive screenshot would just capture the "press any button" empty state. The script works around this by overriding `navigator.getGamepads()` before page scripts run:

```js
await page.addInitScript(installFakeGamepad, { id: PAD_ID, pose: POSE })
```

`addInitScript` is the important part — it executes on every new document *before* your app's code, so `input.js` sees the fake pad on its very first `poll()`. The fake object mirrors what real Chrome returns: `mapping: 'standard'`, 17 buttons, 4 axes, a `vibrationActuator`, and the actual `id` string a Pro 2 reports over USB. Edit `POSE` to stage a different pressed-button/stick combination.

The same trick is how you'd write **automated tests** for gamepad-driven UI — mock the snapshot, advance frames, assert on your game state. It's the only practical option, since no browser automation tool can synthesize gamepad input.

## Prior art

**No, this isn't the first gamepad wrapper — and if you just want a maintained dependency, use one of these instead:**

| Project | Notes |
| --- | --- |
| [gamecontroller.js](https://github.com/alvaromontoro/gamecontroller.js/) | ~6 KB, no dependencies, event-callback style (`gameControl.on('button0', ...)`). The friendliest drop-in. |
| [Gamepads.js](https://github.com/FThompson/Gamepads.js/) | Event-based, per-axis and per-joystick deadzone config (0.10 default). |
| [gamepad-api-mappings](https://github.com/ensemblejs/gamepad-api-mappings) | Focused purely on normalizing layouts across browsers/devices — raw and normalized algorithms. |
| [HTML5-JavaScript-Gamepad-Controller-Library](https://github.com/kallaspriit/HTML5-JavaScript-Gamepad-Controller-Library) | Long-lived, event-based, deadzone + maximize settings. |
| [gamepad-wrapper](https://www.npmjs.com/package/gamepad-wrapper) | Common in three.js / WebXR projects. |

If you're on a **game engine, use its built-in support** — Phaser 3, PlayCanvas, and Babylon.js all ship gamepad plugins that are better integrated than anything you'd bolt on.

For **testing hardware only**, [gamepad-tester.com](https://gamepad-tester.com/) and [html5gamepad.com](https://html5gamepad.com/) already exist and need no install.

### So why this one

It's deliberately a *template*, not a library — the point is that you own and edit `input.js`, not depend on it:

- **The semantic action layer is the primary interface**, not an optional extra. Controller and keyboard bindings live in the same table and are OR'd, so keyboard parity and rebinding come free rather than being bolted on later.
- **Scaled radial deadzone by default**, following Josh Sutphin's [Doing Thumbstick Dead Zones Right](https://joshsutphin.com/gamedev/doing-thumbstick-dead-zones-right.html) — magnitude-based rather than per-axis, and rescaled so values don't jump on exit. See [Minimuino/thumbstick-deadzones](https://github.com/Minimuino/thumbstick-deadzones) for the visual comparison of the alternatives.
- **The hardware-verification workflow is the deliverable**, not a footnote. Most bugs here aren't in your JS; they're a controller in the wrong mode, stale firmware, or a missing secure context. The tester and the setup docs are aimed squarely at that.
- **~250 readable lines.** You can fork the behavior instead of filing an issue.

Nothing here is novel. It's assembled, documented, and verified against real hardware — that's the whole claim.

## Non-standard controllers

When `mapping !== "standard"`, `poll()` resolves one entry from `FALLBACK_PROFILES` in `src/input.js` — a list of `{ match: /regex against gamepad.id/, buttons: [remap table], hatAxis }`. Add an entry for any device you need to support. Firefox reports standard layout like Chrome but formats `id` differently, so match loosely.

**D-pads are the common trap.** In standard mapping the d-pad is four discrete buttons (indices 12–15). Plenty of controllers in D mode instead report it as a single HID *hat switch* on one axis, where eight directions are spaced across `[-1, 1]` and the neutral value sits just past `1`. Set `hatAxis` on the profile (`9` for an 8BitDo Pro 2 in D mode) and `DPAD_*` bindings resolve through `readHat()` instead of button indices — diagonals included. Without it, the d-pad reads as permanently unpressed and nothing errors.

## License

MIT
