#!/usr/bin/env python3
"""Generate only the already-assigned VOICEVOX Nemo lines; no substitute TTS.
Start the official Nemo engine on localhost:50021 first.
VOICEVOX Nemo credit is required.  Requires no third-party Python packages.
"""
import json,pathlib,urllib.request,urllib.parse,io,wave
ROOT=pathlib.Path(__file__).resolve().parent
BASE="http://127.0.0.1:50021"
def call(route,data=None):
    return urllib.request.urlopen(urllib.request.Request(BASE+route,data=data,headers={"Content-Type":"application/json"}),timeout=90).read()
def main():
    manifest=json.loads((ROOT/"voice-lines.json").read_text(encoding="utf-8"))
    version=json.loads(call("/version"))
    speakers=json.loads(call("/speakers"))
    styles={s["id"] for sp in speakers for s in sp["styles"]}
    assigned={line["styleId"] for line in manifest}
    if not assigned<=styles: raise RuntimeError("Required Nemo style IDs unavailable: "+str(assigned-styles))
    print("engine",version)
    for line in manifest:
        q=call("/audio_query?"+urllib.parse.urlencode({"text":line["text"],"speaker":line["styleId"]}),b"")
        raw=call("/synthesis?"+urllib.parse.urlencode({"speaker":line["styleId"]}),q)
        with wave.open(io.BytesIO(raw),"rb") as w:
            assert w.getnframes()>0 and w.getframerate()>0
        target=ROOT/"voices"/(line["id"].replace("voice.","").replace(".","/",1)+".wav")
        target.parent.mkdir(parents=True,exist_ok=True); target.write_bytes(raw)
    print(len(manifest),"WAVs created; pronunciation and listening acceptance pending")
if __name__=="__main__": main()

