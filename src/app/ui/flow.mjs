// Exact structural contract from 01-D, not a claim that future services work.
export const FLOW=Object.freeze({
  "BOOT": {
    "loaded": "TITLE",
    "storageFailure": "TITLE"
  },
  "TITLE": {
    "start": "READY",
    "seedFailure": "ERROR_TITLE",
    "settings": "SETTINGS",
    "help": "HELP",
    "credits": "CREDITS"
  },
  "HELP": {
    "back": "TITLE"
  },
  "CREDITS": {
    "back": "TITLE"
  },
  "SETTINGS": {
    "audio": "AUDIO",
    "images": "IMAGES",
    "controls": "CONTROLS",
    "display": "DISPLAY",
    "storage": "STORAGE",
    "back": "TITLE"
  },
  "AUDIO": {
    "chain": "CHAIN",
    "normal": "NORMAL",
    "bgm": "BGM",
    "volume": "VOLUME",
    "back": "SETTINGS"
  },
  "IMAGES": {
    "select": "EDIT_IMAGE",
    "batch": "BATCH_IMAGE",
    "back": "SETTINGS"
  },
  "CHAIN": {
    "select": "EDIT_CHAIN",
    "batch": "BATCH_CHAIN",
    "back": "AUDIO"
  },
  "NORMAL": {
    "select": "EDIT_NORMAL",
    "batch": "BATCH_NORMAL",
    "back": "AUDIO"
  },
  "BGM": {
    "select": "EDIT_BGM",
    "batch": "BATCH_BGM",
    "back": "AUDIO"
  },
  "VOLUME": {
    "apply": "SAVE_VOLUME",
    "back": "AUDIO"
  },
  "CONTROLS": {
    "capture": "CAPTURE",
    "reset": "CONFIRM_KEYS",
    "back": "SETTINGS",
    "pad": "PAD_SELECT"
  },
  "CAPTURE": {
    "valid": "KEY_DRAFT",
    "invalid": "CAPTURE",
    "cancel": "CONTROLS"
  },
  "CONFIRM_KEYS": {
    "yes": "SAVE_KEYS",
    "no": "CONTROLS"
  },
  "DISPLAY": {
    "apply": "SAVE_DISPLAY",
    "back": "SETTINGS"
  },
  "STORAGE": {
    "resetAssets": "CONFIRM_ASSETS",
    "resetSettings": "CONFIRM_SETTINGS",
    "resetRecord": "CONFIRM_RECORD",
    "back": "SETTINGS"
  },
  "CONFIRM_ASSETS": {
    "yes": "SAVE_ASSETS",
    "no": "STORAGE"
  },
  "CONFIRM_SETTINGS": {
    "yes": "SAVE_SETTINGS",
    "no": "STORAGE"
  },
  "CONFIRM_RECORD": {
    "yes": "SAVE_RECORD",
    "no": "STORAGE"
  },
  "READY": {
    "ready": "PLAY",
    "pause": "PAUSE",
    "blur": "PAUSE",
    "resize": "PAUSE",
    "disconnect": "PAUSE"
  },
  "PLAY": {
    "pause": "PAUSE",
    "blur": "PAUSE",
    "lose": "GAME_OVER",
    "resize": "PAUSE",
    "disconnect": "PAUSE"
  },
  "GAME_OVER": {
    "resolved": "RESULT"
  },
  "RESULT": {
    "retry": "READY",
    "seedFailure": "ERROR_RESULT",
    "title": "TITLE"
  },
  "PAUSE": {
    "resumeReady": "READY",
    "resumePlay": "PLAY",
    "retry": "CONFIRM_RETRY",
    "title": "CONFIRM_TITLE",
    "pad": "PAD_PAUSE_SELECT",
    "resumeBlocked": "PAUSE"
  },
  "CONFIRM_RETRY": {
    "yes": "READY",
    "seedFailure": "ERROR_PAUSE",
    "no": "PAUSE"
  },
  "CONFIRM_TITLE": {
    "yes": "TITLE",
    "no": "PAUSE"
  },
  "ERROR_TITLE": {
    "close": "TITLE"
  },
  "ERROR_RESULT": {
    "close": "RESULT"
  },
  "ERROR_PAUSE": {
    "close": "PAUSE"
  },
  "EDIT_IMAGE": {
    "choose": "EDIT_IMAGE",
    "preview": "EDIT_IMAGE",
    "apply": "SAVING_EDIT_IMAGE",
    "reset": "RESET_EDIT_IMAGE",
    "cancel": "IMAGES",
    "error": "ERROR_EDIT_IMAGE"
  },
  "SAVING_EDIT_IMAGE": {
    "commit": "IMAGES",
    "abort": "ERROR_EDIT_IMAGE"
  },
  "RESET_EDIT_IMAGE": {
    "yes": "SAVING_EDIT_IMAGE",
    "no": "EDIT_IMAGE"
  },
  "ERROR_EDIT_IMAGE": {
    "close": "EDIT_IMAGE"
  },
  "BATCH_IMAGE": {
    "choose": "BATCH_IMAGE",
    "preview": "BATCH_IMAGE",
    "apply": "SAVING_BATCH_IMAGE",
    "reset": "RESET_BATCH_IMAGE",
    "cancel": "IMAGES",
    "error": "ERROR_BATCH_IMAGE"
  },
  "SAVING_BATCH_IMAGE": {
    "commit": "IMAGES",
    "abort": "ERROR_BATCH_IMAGE"
  },
  "RESET_BATCH_IMAGE": {
    "yes": "SAVING_BATCH_IMAGE",
    "no": "BATCH_IMAGE"
  },
  "ERROR_BATCH_IMAGE": {
    "close": "BATCH_IMAGE"
  },
  "EDIT_CHAIN": {
    "choose": "EDIT_CHAIN",
    "preview": "EDIT_CHAIN",
    "apply": "SAVING_EDIT_CHAIN",
    "reset": "RESET_EDIT_CHAIN",
    "cancel": "CHAIN",
    "error": "ERROR_EDIT_CHAIN"
  },
  "SAVING_EDIT_CHAIN": {
    "commit": "CHAIN",
    "abort": "ERROR_EDIT_CHAIN"
  },
  "RESET_EDIT_CHAIN": {
    "yes": "SAVING_EDIT_CHAIN",
    "no": "EDIT_CHAIN"
  },
  "ERROR_EDIT_CHAIN": {
    "close": "EDIT_CHAIN"
  },
  "BATCH_CHAIN": {
    "choose": "BATCH_CHAIN",
    "preview": "BATCH_CHAIN",
    "apply": "SAVING_BATCH_CHAIN",
    "reset": "RESET_BATCH_CHAIN",
    "cancel": "CHAIN",
    "error": "ERROR_BATCH_CHAIN"
  },
  "SAVING_BATCH_CHAIN": {
    "commit": "CHAIN",
    "abort": "ERROR_BATCH_CHAIN"
  },
  "RESET_BATCH_CHAIN": {
    "yes": "SAVING_BATCH_CHAIN",
    "no": "BATCH_CHAIN"
  },
  "ERROR_BATCH_CHAIN": {
    "close": "BATCH_CHAIN"
  },
  "EDIT_NORMAL": {
    "choose": "EDIT_NORMAL",
    "preview": "EDIT_NORMAL",
    "apply": "SAVING_EDIT_NORMAL",
    "reset": "RESET_EDIT_NORMAL",
    "cancel": "NORMAL",
    "error": "ERROR_EDIT_NORMAL"
  },
  "SAVING_EDIT_NORMAL": {
    "commit": "NORMAL",
    "abort": "ERROR_EDIT_NORMAL"
  },
  "RESET_EDIT_NORMAL": {
    "yes": "SAVING_EDIT_NORMAL",
    "no": "EDIT_NORMAL"
  },
  "ERROR_EDIT_NORMAL": {
    "close": "EDIT_NORMAL"
  },
  "BATCH_NORMAL": {
    "choose": "BATCH_NORMAL",
    "preview": "BATCH_NORMAL",
    "apply": "SAVING_BATCH_NORMAL",
    "reset": "RESET_BATCH_NORMAL",
    "cancel": "NORMAL",
    "error": "ERROR_BATCH_NORMAL"
  },
  "SAVING_BATCH_NORMAL": {
    "commit": "NORMAL",
    "abort": "ERROR_BATCH_NORMAL"
  },
  "RESET_BATCH_NORMAL": {
    "yes": "SAVING_BATCH_NORMAL",
    "no": "BATCH_NORMAL"
  },
  "ERROR_BATCH_NORMAL": {
    "close": "BATCH_NORMAL"
  },
  "EDIT_BGM": {
    "choose": "EDIT_BGM",
    "preview": "EDIT_BGM",
    "apply": "SAVING_EDIT_BGM",
    "reset": "RESET_EDIT_BGM",
    "cancel": "BGM",
    "error": "ERROR_EDIT_BGM"
  },
  "SAVING_EDIT_BGM": {
    "commit": "BGM",
    "abort": "ERROR_EDIT_BGM"
  },
  "RESET_EDIT_BGM": {
    "yes": "SAVING_EDIT_BGM",
    "no": "EDIT_BGM"
  },
  "ERROR_EDIT_BGM": {
    "close": "EDIT_BGM"
  },
  "BATCH_BGM": {
    "choose": "BATCH_BGM",
    "preview": "BATCH_BGM",
    "apply": "SAVING_BATCH_BGM",
    "reset": "RESET_BATCH_BGM",
    "cancel": "BGM",
    "error": "ERROR_BATCH_BGM"
  },
  "SAVING_BATCH_BGM": {
    "commit": "BGM",
    "abort": "ERROR_BATCH_BGM"
  },
  "RESET_BATCH_BGM": {
    "yes": "SAVING_BATCH_BGM",
    "no": "BATCH_BGM"
  },
  "ERROR_BATCH_BGM": {
    "close": "BATCH_BGM"
  },
  "PAD_SELECT": {
    "choose": "PAD_EDIT",
    "unavailable": "PAD_SELECT",
    "back": "CONTROLS"
  },
  "PAD_EDIT": {
    "capture": "PAD_CAPTURE",
    "apply": "PAD_SAVE",
    "reset": "PAD_RESET",
    "back": "PAD_DISCARD"
  },
  "PAD_CAPTURE": {
    "neutral": "PAD_CAPTURE",
    "valid": "PAD_EDIT",
    "invalid": "PAD_CAPTURE",
    "cancel": "PAD_EDIT"
  },
  "PAD_SAVE": {
    "commit": "PAD_EDIT",
    "abort": "PAD_ERROR",
    "timeout": "PAD_SAVE_UNKNOWN"
  },
  "PAD_ERROR": {
    "close": "PAD_EDIT",
    "retry": "PAD_SAVE"
  },
  "PAD_RESET": {
    "confirm": "PAD_SAVE",
    "cancel": "PAD_EDIT"
  },
  "PAD_DISCARD": {
    "confirm": "PAD_SELECT",
    "cancel": "PAD_EDIT"
  },
  "PAD_PAUSE_SELECT": {
    "choose": "PAD_PAUSE_NEUTRAL",
    "unavailable": "PAD_PAUSE_SELECT",
    "back": "PAUSE"
  },
  "PAD_PAUSE_NEUTRAL": {
    "neutral": "PAUSE",
    "cancel": "PAUSE",
    "disconnect": "PAD_PAUSE_SELECT"
  },
  "KEY_DRAFT": {
    "apply": "SAVE_KEYS",
    "cancel": "CONTROLS",
    "capture": "CAPTURE"
  },
  "SAVE_VOLUME": {
    "commit": "VOLUME",
    "abort": "SAVE_ERROR_VOLUME",
    "timeout": "SAVE_UNKNOWN_VOLUME"
  },
  "SAVE_UNKNOWN_VOLUME": {
    "commit": "VOLUME",
    "abort": "SAVE_ERROR_VOLUME",
    "reload": "BOOT"
  },
  "SAVE_ERROR_VOLUME": {
    "close": "VOLUME",
    "retry": "SAVE_VOLUME"
  },
  "SAVE_DISPLAY": {
    "commit": "DISPLAY",
    "abort": "SAVE_ERROR_DISPLAY",
    "timeout": "SAVE_UNKNOWN_DISPLAY"
  },
  "SAVE_UNKNOWN_DISPLAY": {
    "commit": "DISPLAY",
    "abort": "SAVE_ERROR_DISPLAY",
    "reload": "BOOT"
  },
  "SAVE_ERROR_DISPLAY": {
    "close": "DISPLAY",
    "retry": "SAVE_DISPLAY"
  },
  "SAVE_KEYS": {
    "commit": "CONTROLS",
    "abort": "SAVE_ERROR_KEYS",
    "timeout": "SAVE_UNKNOWN_KEYS"
  },
  "SAVE_UNKNOWN_KEYS": {
    "commit": "CONTROLS",
    "abort": "SAVE_ERROR_KEYS",
    "reload": "BOOT"
  },
  "SAVE_ERROR_KEYS": {
    "close": "KEY_DRAFT",
    "retry": "SAVE_KEYS"
  },
  "SAVE_ASSETS": {
    "commit": "STORAGE",
    "abort": "SAVE_ERROR_ASSETS",
    "timeout": "SAVE_UNKNOWN_ASSETS"
  },
  "SAVE_UNKNOWN_ASSETS": {
    "commit": "STORAGE",
    "abort": "SAVE_ERROR_ASSETS",
    "reload": "BOOT"
  },
  "SAVE_ERROR_ASSETS": {
    "close": "STORAGE",
    "retry": "SAVE_ASSETS"
  },
  "SAVE_SETTINGS": {
    "commit": "STORAGE",
    "abort": "SAVE_ERROR_SETTINGS",
    "timeout": "SAVE_UNKNOWN_SETTINGS"
  },
  "SAVE_UNKNOWN_SETTINGS": {
    "commit": "STORAGE",
    "abort": "SAVE_ERROR_SETTINGS",
    "reload": "BOOT"
  },
  "SAVE_ERROR_SETTINGS": {
    "close": "STORAGE",
    "retry": "SAVE_SETTINGS"
  },
  "SAVE_RECORD": {
    "commit": "STORAGE",
    "abort": "SAVE_ERROR_RECORD",
    "timeout": "SAVE_UNKNOWN_RECORD"
  },
  "SAVE_UNKNOWN_RECORD": {
    "commit": "STORAGE",
    "abort": "SAVE_ERROR_RECORD",
    "reload": "BOOT"
  },
  "SAVE_ERROR_RECORD": {
    "close": "STORAGE",
    "retry": "SAVE_RECORD"
  },
  "PAD_SAVE_UNKNOWN": {
    "commit": "PAD_EDIT",
    "abort": "PAD_ERROR",
    "reload": "BOOT"
  }
});
export const SLOTS=Object.freeze([
  {
    "id": "puyo.color.1",
    "role": "A:red"
  },
  {
    "id": "puyo.color.2",
    "role": "B:green"
  },
  {
    "id": "puyo.color.3",
    "role": "C:blue"
  },
  {
    "id": "puyo.color.4",
    "role": "D:yellow"
  },
  {
    "id": "puyo.color.5",
    "role": "E:purple"
  },
  {
    "id": "chain.1",
    "role": "1連鎖"
  },
  {
    "id": "chain.2",
    "role": "2連鎖"
  },
  {
    "id": "chain.3",
    "role": "3連鎖"
  },
  {
    "id": "chain.4",
    "role": "4連鎖"
  },
  {
    "id": "chain.5",
    "role": "5連鎖"
  },
  {
    "id": "chain.6",
    "role": "6連鎖"
  },
  {
    "id": "chain.7",
    "role": "7連鎖"
  },
  {
    "id": "chain.8",
    "role": "8連鎖"
  },
  {
    "id": "chain.9",
    "role": "9連鎖"
  },
  {
    "id": "chain.10",
    "role": "10連鎖"
  },
  {
    "id": "chain.11",
    "role": "11連鎖"
  },
  {
    "id": "chain.12",
    "role": "12連鎖"
  },
  {
    "id": "chain.13",
    "role": "13連鎖"
  },
  {
    "id": "chain.14",
    "role": "14連鎖"
  },
  {
    "id": "chain.15",
    "role": "15連鎖"
  },
  {
    "id": "chain.16",
    "role": "16連鎖"
  },
  {
    "id": "chain.17",
    "role": "17連鎖"
  },
  {
    "id": "chain.18",
    "role": "18連鎖"
  },
  {
    "id": "chain.19",
    "role": "19連鎖"
  },
  {
    "id": "se.land",
    "role": "se.land"
  },
  {
    "id": "se.clear",
    "role": "se.clear"
  },
  {
    "id": "se.allclear",
    "role": "se.allclear"
  },
  {
    "id": "se.rotate",
    "role": "se.rotate"
  },
  {
    "id": "se.menu.select",
    "role": "se.menu.select"
  },
  {
    "id": "se.menu.cancel",
    "role": "se.menu.cancel"
  },
  {
    "id": "se.game.start",
    "role": "se.game.start"
  },
  {
    "id": "se.game.over",
    "role": "se.game.over"
  },
  {
    "id": "se.game.result",
    "role": "se.game.result"
  },
  {
    "id": "se.warning",
    "role": "se.warning"
  },
  {
    "id": "se.pause",
    "role": "se.pause"
  },
  {
    "id": "bgm.title",
    "role": "bgm.title"
  },
  {
    "id": "bgm.play",
    "role": "bgm.play"
  },
  {
    "id": "bgm.result",
    "role": "bgm.result"
  }
]);
export function destination(state,event){const to=FLOW[state]?.[event];if(!to)throw Error('invalid screen transition: '+state+'/'+event);return to;}
