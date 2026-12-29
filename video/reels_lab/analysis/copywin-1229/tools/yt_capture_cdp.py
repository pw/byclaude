# raw-CDP on the old Mac's Chrome: load a YouTube video, capture captions (json3) + screenshots every 0.5 s from t=0
import json,sys,time,urllib.request,websocket,base64,os
V=sys.argv[1]; MAXS=float(sys.argv[2]) if len(sys.argv)>2 else 60
D=f"/tmp/copywin/{V}"; os.makedirs(D,exist_ok=True)
base="http://127.0.0.1:9333"
t=json.load(urllib.request.urlopen(urllib.request.Request(base+"/json/new?about:blank",method="PUT")))
ws=websocket.create_connection(t["webSocketDebuggerUrl"].replace(":9222",":9333"),timeout=60,suppress_origin=True)
mid=[0]; reqs={}; got=[None]
def send(m,p=None):
    mid[0]+=1; ws.send(json.dumps({"id":mid[0],"method":m,"params":p or {}})); return mid[0]
def handle(r):
    if r.get("method")=="Network.responseReceived":
        u=r["params"]["response"]["url"]
        if "timedtext" in u: reqs[r["params"]["requestId"]]=u
    if r.get("method")=="Network.loadingFinished" and r["params"]["requestId"] in reqs and got[0] is None:
        got[0]=r["params"]["requestId"]
def wait_id(i,deadline=30):
    end=time.time()+deadline
    while time.time()<end:
        r=json.loads(ws.recv()); handle(r)
        if r.get("id")==i: return r
def pump(sec):
    end=time.time()+sec; ws.settimeout(0.3)
    while time.time()<end:
        try: handle(json.loads(ws.recv()))
        except Exception: pass
    ws.settimeout(60)
def ev(js):
    r=wait_id(send("Runtime.evaluate",{"expression":js,"returnByValue":True}))
    return r.get("result",{}).get("result",{}).get("value")
try:
    wait_id(send("Network.enable")); wait_id(send("Page.enable"))
    wait_id(send("Page.bringToFront"))
    wait_id(send("Emulation.setDeviceMetricsOverride",{"width":540,"height":960,"deviceScaleFactor":1,"mobile":False}))
    wait_id(send("Page.navigate",{"url":f"https://www.youtube.com/watch?v={V}"}))
    pump(10)
    print("cc:",ev("""(()=>{const p=document.getElementById('movie_player'); if(!p) return 'noplayer';
      try{p.mute(); p.loadModule('captions'); p.setOption('captions','track',{languageCode:'en'}); p.seekTo(0,true); p.playVideo(); return 'ok'}catch(e){return 'err '+e}})()"""))
    pump(4)
    if got[0]:
        body=wait_id(send("Network.getResponseBody",{"requestId":got[0]}))["result"]["body"]; open(D+"/cap.json3","w").write(body); print("captions",len(body))
    else: print("no timedtext")
    # hide captions overlay + chrome for clean frames, restart from 0, screenshot the video element
    ev("""(()=>{const p=document.getElementById('movie_player'); p.unloadModule&&p.unloadModule('captions'); p.seekTo(0,true); p.playVideo(); return 1})()""")
    i=0; t0=time.time()
    while True:
        cur=ev("document.querySelector('video')?document.querySelector('video').currentTime:-1")
        dur=ev("document.querySelector('video')?document.querySelector('video').duration:0") or 0
        rect=ev("(()=>{const r=document.querySelector('video').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
        x,y,w,h=rect
        shot=wait_id(send("Page.captureScreenshot",{"format":"jpeg","quality":60,"clip":{"x":x,"y":y,"width":w,"height":h,"scale":0.5}}))
        open(f"{D}/f{i:03d}_{cur:06.2f}.jpg","wb").write(base64.b64decode(shot["result"]["data"]))
        i+=1
        if cur>=min(dur-0.3,MAXS) or time.time()-t0>MAXS+25: break
        time.sleep(0.25)
    print("frames",i,"dur",dur)
finally:
    try: ws.close()
    except Exception: pass
    urllib.request.urlopen(base+"/json/close/"+t["id"])
