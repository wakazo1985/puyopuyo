// 01-C ASSET_MANIFEST and PuyoW Sound.en.md mapping; no upstream game sounds.
export const SE=Object.freeze({
  "chain.1": "assets/audio/se/chain-01.wav",
  "chain.2": "assets/audio/se/chain-02.wav",
  "chain.3": "assets/audio/se/chain-03.wav",
  "chain.4": "assets/audio/se/chain-04.wav",
  "chain.5": "assets/audio/se/chain-05.wav",
  "chain.6": "assets/audio/se/chain-06.wav",
  "chain.7": "assets/audio/se/chain-07.wav",
  "chain.8": "assets/audio/se/chain-08.wav",
  "chain.9": "assets/audio/se/chain-09.wav",
  "chain.10": "assets/audio/se/chain-10.wav",
  "chain.11": "assets/audio/se/chain-11.wav",
  "chain.12": "assets/audio/se/chain-12.wav",
  "chain.13": "assets/audio/se/chain-13.wav",
  "chain.14": "assets/audio/se/chain-14.wav",
  "chain.15": "assets/audio/se/chain-15.wav",
  "chain.16": "assets/audio/se/chain-16.wav",
  "chain.17": "assets/audio/se/chain-17.wav",
  "chain.18": "assets/audio/se/chain-18.wav",
  "chain.19": "assets/audio/se/chain-19.wav",
  "se.land": "assets/audio/se/land.wav",
  "se.clear": "assets/audio/se/clear.wav",
  "se.allclear": "assets/audio/se/allclear.wav",
  "se.rotate": "assets/audio/se/rotate.wav",
  "se.menu.select": "assets/audio/se/menu-select.wav",
  "se.menu.cancel": "assets/audio/se/menu-cancel.wav",
  "se.game.start": "assets/audio/se/game-start.wav",
  "se.game.over": "assets/audio/se/game-over.wav",
  "se.game.result": "assets/audio/se/game-result.wav",
  "se.warning": "assets/audio/se/warning.wav",
  "se.pause": "assets/audio/se/pause.wav"
});
export const priority=id=>id.startsWith('chain.')||['se.allclear','se.game.over'].includes(id)?3:['se.game.start','se.game.result','se.warning','se.pause'].includes(id)?2:1;
export function chainId(n){return Number.isInteger(n)&&n>0?n<=19?'chain.'+n:'se.clear':null;}
export const EVENT_SE=Object.freeze({LOCK:'se.land',ROTATE:'se.rotate',ALL_CLEAR:'se.allclear',START:'se.game.start',PAUSE:'se.pause',OVER:'se.game.over',RESULT:'se.game.result'});
