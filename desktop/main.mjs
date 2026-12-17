// Windows standalone host of the unchanged production game payload.
import {app,BrowserWindow,protocol,session} from 'electron';
import {readFile} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import {join,dirname} from 'node:path';
import {createContentHandler,URL_ROOT} from './content.mjs';

protocol.registerSchemesAsPrivileged([{scheme:'chainpuzzle',privileges:{standard:true,secure:true,supportFetchAPI:true,corsEnabled:true,stream:true,codeCache:true}}]);
const gameRoot=join(dirname(fileURLToPath(import.meta.url)),'game');
let window;
if(!app.requestSingleInstanceLock())app.quit();
else {
 app.on('second-instance',()=>{if(window){if(window.isMinimized())window.restore();window.focus();}});
 app.on('window-all-closed',()=>app.quit());
 app.whenReady().then(async()=>{
   const provenance=JSON.parse(await readFile(join(gameRoot,'build-provenance.json'),'utf8'));
   const allowed=new Set([...Object.keys(provenance.outputs),'build-provenance.json']);
   if(!allowed.has('index.html')||!allowed.has('app/main.mjs'))throw Error('Incomplete game payload');
   protocol.handle('chainpuzzle',createContentHandler(gameRoot,allowed));
   const desktopSession=session.defaultSession;
   desktopSession.setPermissionRequestHandler((_wc,_permission,callback)=>callback(false));
   desktopSession.setPermissionCheckHandler(()=>false);
   window=new BrowserWindow({width:1280,height:820,minWidth:350,minHeight:480,autoHideMenuBar:true,show:false,title:'連鎖パズル',webPreferences:{contextIsolation:true,sandbox:true,nodeIntegration:false,webSecurity:true,webviewTag:false}});
   window.removeMenu();
   window.webContents.setWindowOpenHandler(()=>({action:'deny'}));
   for(const event of ['will-navigate','will-redirect']){
     window.webContents.on(event,(e,url)=>{if(url!==URL_ROOT)e.preventDefault();});
   }
   window.webContents.on('will-attach-webview',event=>event.preventDefault());
   window.on('closed',()=>{window=null;});
   await window.loadURL(URL_ROOT);
   window?.show();
 }).catch(error=>{console.error(error);app.exit(1);});
}
