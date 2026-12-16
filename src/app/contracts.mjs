// 02-A: contracts only. No game implementation and no duplicate subsystems.
const define = (owner, phase, operations) => Object.freeze({
  owner, phase, operations: Object.freeze(operations),
});
export const CONTRACTS = Object.freeze({
  board: define('board', '02-B', ['create', 'snapshot', 'applyPair', 'resolveChains', 'score']),
  clock: define('clock', '02-C', ['advance', 'pause', 'resume', 'reset']),
  input: define('input', '02-C/02-J', ['press', 'release', 'poll', 'clear']),
  screens: define('screens', '02-D', ['show', 'back', 'dialog', 'dispose']),
  renderer: define('renderer', '02-E', ['draw', 'setImage', 'setEffects', 'dispose']),
  audio: define('audio', '02-F/02-G', ['unlock', 'playSE', 'playBGM', 'stop', 'setVolume']),
  assets: define('assets', '02-H', ['select', 'validate', 'preview', 'discard']),
  storage: define('storage', '02-I', ['read', 'commit', 'rollback', 'reset']),
  gamepad: define('gamepad', '02-J', ['poll', 'bind', 'disconnect']),
});
export const CONTRACT_VERSION = 1;
