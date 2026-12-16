/**
 * Gamepad input — edge-detected presses, hold timers, deadzoned sticks and
 * menu stepping on top of the poll-only Gamepad API.
 *
 * From the SpaceChakra arcade. MIT licensed — see LICENSE.
 *
 * The Gamepad API has no events for button state — only `gamepadconnected`
 * and a snapshot array you have to poll. So this is a poller: `sample()` is
 * called once per frame and diffs the new snapshot against the last one to
 * synthesise the press/release edges a game actually wants.
 *
 * Usage:
 *   import { GamepadInput, PAD } from './gamepad.js';
 *   const pad = new GamepadInput((engaged) => showPadPrompts(engaged));
 *   // each frame, before game logic:
 *   pad.sample();
 *   if (pad.pressed(PAD.A)) jump();
 *   const { x, y } = pad.leftStick;
 *   const dir = pad.menuStep();   // 'up' | 'down' | 'left' | 'right' | null
 */

/** Standard-layout button indices. Names follow the Xbox labels. */
export const PAD = Object.freeze({
  A: 0, B: 1, X: 2, Y: 3,
  LB: 4, RB: 5, LT: 6, RT: 7,
  BACK: 8, START: 9, L3: 10, R3: 11,
  DPAD_UP: 12, DPAD_DOWN: 13, DPAD_LEFT: 14, DPAD_RIGHT: 15,
  HOME: 16
});

/**
 * Sticks rest slightly off-centre, and worn ones rest a long way off. Below
 * this the stick reads as centred; above it the response is rescaled so the
 * usable range still starts at zero (no jump from dead to 0.25).
 */
export const DEADZONE = 0.18;

/** A trigger is "pressed" past this, for pads that report them as analog. */
const TRIGGER_THRESHOLD = 0.5;

export class GamepadInput {
  /** @param {(engaged: boolean) => void} [onEngagedChange] fires when the player starts/stops using a pad */
  constructor(onEngagedChange) {
    this.onEngagedChange = onEngagedChange;
    this.wasDown = [];
    this.downAt = [];
    this.held = [];
    this.justPressed = new Set();
    this.justReleased = new Set();
    this.padIndex = null;
    this.livePad = false;
    this.engaged = false;
    this.sampledPad = null;
    this.waitingForNeutral = false;
    this.lastMenuStepAt = 0;
    this.menuStickLatched = false;

    // The connect event is the only reliable way to learn a pad exists before
    // the user touches it; Chrome hides pads from getGamepads() until then.
    addEventListener('gamepadconnected', (e) => {
      if (this.padIndex === null) this.padIndex = e.gamepad.index;
    });
    addEventListener('gamepaddisconnected', (e) => {
      if (this.padIndex === e.gamepad.index) {
        this.padIndex = null;
        this.reset();
        this.setEngaged(false);
      }
    });
  }

  /** Is a pad plugged in, as of the last `sample()`? (Read from the poll, so a
   *  flaky dongle that vanishes without an event stops reporting next frame.) */
  get connected() { return this.livePad; }

  /** Has the player actually used the pad? `connected` alone is not a good
   *  enough reason to swap on-screen prompts — plenty of people leave a pad
   *  plugged in while they play on keyboard. */
  get inUse() { return this.engaged; }

  /** The raw Gamepad from the last sample (for ids, extra axes, etc.). */
  get raw() { return this.sampledPad; }

  /** Ignore everything until the pad returns to neutral — e.g. after a menu
   *  closes, so the button that closed it doesn't also fire in the game. */
  suppressUntilNeutral() {
    this.waitingForNeutral = true;
    this.reset();
  }

  setEngaged(v) {
    if (this.engaged === v) return;
    this.engaged = v;
    this.onEngagedChange?.(v);
  }

  reset() {
    this.sampledPad = null;
    this.menuStickLatched = false;
    this.lastMenuStepAt = 0;
    this.wasDown = [];
    this.downAt = [];
    this.held = [];
    this.justPressed.clear();
    this.justReleased.clear();
  }

  /** Rescale past the deadzone so the usable range still starts at 0. */
  static applyDeadzone(value, deadzone = DEADZONE) {
    const magnitude = Math.abs(value);
    if (magnitude < deadzone) return 0;
    return Math.sign(value) * (magnitude - deadzone) / (1 - deadzone);
  }

  activePad() {
    let pads;
    try { pads = Array.from(navigator.getGamepads?.() ?? []); }
    catch { return null; } // a permissions policy can deny access; don't crash the game

    // Prefer the pad we already latched onto; fall back to the first live one
    // so unplug/replug or starting mid-session still finds a controller.
    if (this.padIndex !== null) {
      const pad = pads[this.padIndex];
      if (pad?.connected) return pad;
    }
    for (const pad of pads) {
      if (pad?.connected) {
        if (this.padIndex !== pad.index) this.reset();
        this.padIndex = pad.index;
        return pad;
      }
    }
    this.padIndex = null;   // nothing live: drop the stale index so a replug re-latches cleanly
    return null;
  }

  /** Read the pad. Call exactly once per frame, before anything reads it. */
  sample() {
    this.justPressed.clear();
    this.justReleased.clear();

    const pad = this.activePad();
    this.sampledPad = pad;
    this.livePad = !!pad;

    if (!pad) {
      if (this.held.length) this.reset();
      this.setEngaged(false);
      return;
    }

    if (this.waitingForNeutral) {
      const active = pad.buttons.some((b) => b.pressed || b.value > TRIGGER_THRESHOLD) ||
        pad.axes.some((a) => Math.abs(a) > DEADZONE);
      this.reset();
      this.sampledPad = pad;
      if (!active) this.waitingForNeutral = false;
      return;
    }

    const now = performance.now();
    let anyActivity = false;
    for (let i = 0; i < pad.buttons.length; i++) {
      const button = pad.buttons[i];
      // Triggers report an analog `value` with `pressed` only at full travel on
      // some pads, so treat a half-pull as a press.
      const down = button.pressed || button.value > TRIGGER_THRESHOLD;
      const before = this.wasDown[i] ?? false;
      if (down && !before) { this.justPressed.add(i); this.downAt[i] = now; }
      else if (!down && before) { this.justReleased.add(i); this.downAt[i] = 0; }
      this.wasDown[i] = down;
      this.held[i] = down;
      if (down) anyActivity = true;
    }
    if (!anyActivity) anyActivity = pad.axes.some((a) => Math.abs(a) > 0.5);
    if (anyActivity) this.setEngaged(true);
  }

  /** Did this button go down on the most recent sample? One-shot per press. */
  pressed(index) { return this.justPressed.has(index); }
  released(index) { return this.justReleased.has(index); }
  /** Is this button down right now? */
  isHeld(index) { return this.held[index] ?? false; }

  /** Held continuously for at least `ms`? Good for "hold to quit" chords that
   *  must not fight with whatever the same buttons do in gameplay. */
  heldFor(index, ms) {
    const since = this.downAt[index];
    return this.isHeld(index) && Number.isFinite(since) && performance.now() - since >= ms;
  }

  /** Analog trigger travel 0..1 (PAD.LT / PAD.RT). */
  trigger(index) { return this.sampledPad?.buttons[index]?.value ?? 0; }

  /** Left stick, deadzoned. `y` is negative up, matching the raw axis. */
  get leftStick() {
    const p = this.sampledPad;
    if (!p) return { x: 0, y: 0 };
    return { x: GamepadInput.applyDeadzone(p.axes[0] ?? 0), y: GamepadInput.applyDeadzone(p.axes[1] ?? 0) };
  }

  /** Right stick, deadzoned. */
  get rightStick() {
    const p = this.sampledPad;
    if (!p) return { x: 0, y: 0 };
    return { x: GamepadInput.applyDeadzone(p.axes[2] ?? 0), y: GamepadInput.applyDeadzone(p.axes[3] ?? 0) };
  }

  /**
   * D-pad as a one-shot direction for menus. Falls back to the left stick,
   * with a repeat delay so one flick moves one row instead of racing to the
   * bottom of the list.
   * @param {number} [repeatMs=180]
   * @returns {'up'|'down'|'left'|'right'|null}
   */
  menuStep(repeatMs = 180) {
    if (this.pressed(PAD.DPAD_UP)) return 'up';
    if (this.pressed(PAD.DPAD_DOWN)) return 'down';
    if (this.pressed(PAD.DPAD_LEFT)) return 'left';
    if (this.pressed(PAD.DPAD_RIGHT)) return 'right';

    const { x, y } = this.leftStick;
    if (Math.max(Math.abs(x), Math.abs(y)) < 0.4) { this.menuStickLatched = false; return null; }
    const now = performance.now();
    if (this.menuStickLatched && now - this.lastMenuStepAt < repeatMs) return null;
    this.lastMenuStepAt = now;
    this.menuStickLatched = true;
    if (Math.abs(y) >= Math.abs(x)) return y < 0 ? 'up' : 'down';
    return x < 0 ? 'left' : 'right';
  }
}
