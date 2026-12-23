"""Fourier display regression tests (standalone HTML, real offline Chromium).
Original source is read-only. Requires Python, NumPy, Matplotlib, Playwright, Chromium.
Environment overrides: CHROMIUM_PATH, FOURIER_ORIGINAL, FOURIER_TEST, FOURIER_PYTHON.
"""
from pathlib import Path
import os,sys,math,json,importlib.util,hashlib,shutil,tempfile,threading,functools,http.server
import numpy as np
from playwright.sync_api import sync_playwright
base=Path(__file__).parent.resolve()
orig=Path(os.environ.get('FOURIER_ORIGINAL',base/'original/index.html' if (base/'original/index.html').exists() else base.parent/'index.html')).resolve()
fixed=Path(os.environ.get('FOURIER_TEST',base/'fixed/index-test.html' if (base/'fixed/index-test.html').exists() else base.parent/'index-test.html')).resolve()
source=Path(os.environ.get('FOURIER_PYTHON',base/'original/Fourier_1D_GUI.py' if (base/'original/Fourier_1D_GUI.py').exists() else base.parent.parent.parent/'downloads/python/fourier/Fourier_1D_GUI.py')).resolve()
spec=importlib.util.spec_from_file_location('reference_fourier',source)
ref=importlib.util.module_from_spec(spec);sys.modules['reference_fourier']=ref;spec.loader.exec_module(ref)
results=[];errors=[];console=[];requests=[]
def check(name,good,detail=''):
    good=bool(good);results.append({'name':name,'passed':good,'detail':str(detail)});print('OK' if good else 'FAIL',name,detail,flush=True)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class Var:
    def __init__(self,val=None):self.val=val
    def get(self):return self.val
    def set(self,v):self.val=v
def py_model(kind,n,filter_,cutoff):
    a=ref.Fourier1DDemo.__new__(ref.Fourier1DDemo);a.x=np.linspace(0,2*np.pi,ref.N,endpoint=False);a.signal_var=Var(kind);a.k_var=Var(n);a.filter_var=Var(filter_);a.grenze_var=Var(cutoff);a.info_var=Var()
    a.signal=a._signal_erzeugen();a.koeff=np.fft.rfft(a.signal)/ref.N;a.freq=np.fft.rfftfreq(ref.N,d=1/ref.N);a._rekonstruktion_berechnen()
    return a
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote'])
 def setup(page,label,strict=True):
    page.on('pageerror',lambda e: errors.append([label,str(e)]))
    page.on('console',lambda m: console.append([label,m.type,m.text]) if strict and m.type in ('warning','error') else None)
    if strict:page.on('request',lambda r:requests.append([label,r.url]))
 def metrics(pg):
    return pg.evaluate('''()=>[...document.querySelectorAll("canvas")].map(c=>{let r=c.getBoundingClientRect(),m=c.getContext("2d").getTransform();return {id:c.id,w:r.width,h:r.height,bw:c.width,bh:c.height,dpr:devicePixelRatio,a:m.a,d:m.d,b:m.b,c:m.c,e:m.e,f:m.f}})''')
 def valid(ms):
    return all(abs(a['bw']-round(a['w']*min(2.5,max(1,a['dpr']))))<=1 and abs(a['bh']-round(a['h']*min(2.5,max(1,a['dpr']))))<=1 and abs(a['a']-a['bw']/a['w'])<1e-6 and abs(a['d']-a['bh']/a['h'])<1e-6 and all(abs(a[k])<1e-10 for k in ('b','c','e','f')) for a in ms)
 def stable(prev,cur):
    return all(a['bw']==z['bw'] and a['bh']==z['bh'] and abs(a['w']-z['w'])<.05 and abs(a['h']-z['h'])<.05 for a,z in zip(prev,cur))
 def sett(pg,k,v,event='input'):
    pg.locator('#'+k).evaluate('(el,[v,ev])=>{el.value=String(v);el.dispatchEvent(new Event(ev,{bubbles:true}))}',[v,event])
 def shot(pg,name):
    pg.wait_for_timeout(120);pg.screenshot(path=str(base/name),full_page=True,scale='css')
 # Reproduce original exponential growth safely, without exhausting memory.
 growth=[]
 if os.environ.get('FOURIER_REPRODUCE_OLD')=='1':
  oldctx=b.new_context(viewport={'width':1362,'height':696},device_scale_factor=1.25,offline=True)
  old=oldctx.new_page();setup(old,'original-growth',False)
  old.goto(orig.as_uri());old.wait_for_timeout(140)
  growth=[metrics(old)]
  old.locator('#signal').select_option('Rechteck');growth.append(metrics(old))
  sett(old,'components',11);growth.append(metrics(old))
  for _ in range(4):old.evaluate('drawAll()');growth.append(metrics(old))
  check('Originalfehler reproduziert: DPR 1,25 vervielfacht Backing-Store bei jedem Redraw',all(z['bw']>=a['bw']*1.24 and z['bh']>=a['bh']*1.24 for aa,zz in zip(growth,growth[1:]) for a,z in zip(aa,zz)),[[m['bw'] for m in g] for g in growth])
  shot(old,'Fourier_Vorher_DPR125_1362x696.png');oldctx.close()
 # Original physics and fixed version at DPR=1, cloned offline
 # to compare every model state exactly.
 oldctx=b.new_context(viewport={'width':1362,'height':696},device_scale_factor=1,offline=True)
 old=oldctx.new_page();setup(old,'original-model',False);old.goto(orig.as_uri())
 ctx=b.new_context(viewport={'width':1362,'height':696},device_scale_factor=1.25,offline=True,accept_downloads=True)
 pg=ctx.new_page();setup(pg,'fixed');pg.goto(fixed.as_uri());pg.wait_for_timeout(160)
 check('Standalone Offline-Start mit drei Canvas-Diagrammen',pg.url.startswith('file:') and pg.locator('canvas').count()==3 and pg.locator('#info').inner_text().endswith('0,000'))
 check('Initiale Backing-Stores entsprechen tatsächlicher CSS-Größe × DPR',valid(metrics(pg)),metrics(pg))
 # Geometry/physics parity with baseline and actual numpy/Python model.
 combinations=[(n,flt,co) for n in (1,5,11,12,25,50) for flt,co in [('Alle',8),('Tiefpass',1),('Tiefpass',8),('Tiefpass',50),('Hochpass',1),('Hochpass',8),('Hochpass',50)]]
 model_script='''([count,filter,cutoff])=>{get("components").value=count;get("filter").value=filter;get("cutoff").value=cutoff;update();return {selected:[...selected],order:[...order],re:[...re],im:[...im],signal:[...signal],reconstruction:[...reconstruction],info:get("info").textContent}}'''
 coeff_err=0.;signal_err=0.;recon_err=0.;rms_err=0.;old_equivalent=True;single_jump_verified=True;num_cases=0;meaningful_equal=True;noise_diffs=0;python_active_diffs=0
 for kind in ('Sinus','Rechteck','Dreieck','Sägezahn'):
  old.locator('#signal').select_option(kind);pg.locator('#signal').select_option(kind)
  for n,flt,co in combinations:
   a=old.evaluate(model_script,[n,flt,co]);z=pg.evaluate(model_script,[n,flt,co]);m=py_model(kind,n,flt,co)
   num_cases+=1
   ds=np.asarray(z['signal'])-np.asarray(a['signal'])
   if kind=='Rechteck':
    single_jump_verified=single_jump_verified and np.array_equal(np.flatnonzero(ds),[ref.N//2]) and ds[ref.N//2]==-2
    # Difference in any reconstruction is bounded by the DFT of a single
    # two-unit sample. Physically meaningful selected harmonics are unchanged.
    old_equivalent=old_equivalent and float(np.max(np.abs(np.asarray(z['reconstruction'])-np.asarray(a['reconstruction']))))<=2*(2*n+1)/ref.N+1e-10
   else:
    old_equivalent=old_equivalent and np.max(np.abs(ds))<2e-14 and np.max(np.abs(np.asarray(z['reconstruction'])-np.asarray(a['reconstruction'])))<2e-11
   coeff_err=max(coeff_err,float(np.max(np.abs(np.asarray(z['re'])+1j*np.asarray(z['im'])-m.koeff))))
   signal_err=max(signal_err,float(np.max(np.abs(np.asarray(z['signal'])-m.signal))))
   recon_err=max(recon_err,float(np.max(np.abs(np.asarray(z['reconstruction'])-m.rekonstruktion))))
   rms_z=float(np.sqrt(np.mean((np.asarray(z['signal'])-np.asarray(z['reconstruction']))**2)));rms_p=float(np.sqrt(np.mean((m.signal-m.rekonstruktion)**2)));rms_err=max(rms_err,abs(rms_z-rms_p))
   active_z=set(z['selected']);active_p=set(map(int,m.aktive_idx));meaningful_equal=meaningful_equal and all(abs(m.koeff[k])<1e-10 for k in active_z.symmetric_difference(active_p))
   if active_z!=active_p:noise_diffs+=1
   if len(active_z)!=len(active_p):python_active_diffs+=1
  print('Vergleich abgeschlossen:',kind,len(combinations),'Zustände',flush=True)
 check(f'HTML-Bestand: {num_cases} Zustände entsprechen Original, bis auf korrigierten Rechteck-Sprungwert und Rundungsrauschen',old_equivalent and single_jump_verified)
 check('Python-Parität Signal und komplexe Fourier-Koeffizienten',signal_err<2e-14 and coeff_err<2e-13,(signal_err,coeff_err))
 check('Python-Parität Rekonstruktion und RMS-Abweichung',recon_err<2e-12 and rms_err<2e-13,(recon_err,rms_err))
 check('Python-Parität aller physikalisch relevanten Harmonischen; Rundungsrauschen getrennt',meaningful_equal,dict(noise_selection_diffs=noise_diffs,noise_active_count_diffs=python_active_diffs))
 oldctx.close()
 # Targeted interface scenarios and actual Canvas draw instrumentation.
 pg.locator('#signal').select_option('Rechteck');sett(pg,'components',11);pg.locator('#filter').select_option('Alle')
 start=metrics(pg);shot(pg,'Fourier_Nachher_Rechteck11_DPR125_1362x696.png')
 check('Rechteck 11 Komponenten, deutsche Anzeige',pg.locator('#components-out').inner_text()=='11' and 'aktive Komponenten: 11' in pg.locator('#info').inner_text() and ',' in pg.locator('#info').inner_text())
 check('Filter Alle deaktiviert die Grenzfrequenz',pg.locator('#cutoff').is_disabled())
 # Instrument the real rendering function, not an independent approximation.
 count_render='''()=>{let calls=[],orig=strokeArray;strokeArray=function(g,values,color,width,dashed,alpha){calls.push({id:g.ctx.canvas.id,n:values.length,color});return orig.apply(this,arguments)};try{drawAll()}finally{strokeArray=orig};return calls}'''
 sett(pg,'components',50);calls=pg.evaluate(count_render);parts=[x for x in calls if x['id']=='parts-plot'];check('Maximal 12 Einzelkomponenten plus Summenkurve',len(parts)==13 and all(x['n']==1600 for x in parts),len(parts))
 pg.locator('#plus').click();check('Plus begrenzt auf 50',pg.locator('#components-out').inner_text()=='50')
 sett(pg,'components',1);pg.locator('#minus').click();check('Minus begrenzt auf 1',pg.locator('#components-out').inner_text()=='1')
 pg.locator('#plus').click();check('Plus erhöht um eins',pg.locator('#components-out').inner_text()=='2')
 pg.locator('#minus').click();check('Minus verringert um eins',pg.locator('#components-out').inner_text()=='1')
 sett(pg,'components',11);pg.locator('#filter').select_option('Tiefpass');sett(pg,'cutoff',8)
 check('Tiefpass und aktive Harmonische',not pg.locator('#cutoff').is_disabled() and pg.evaluate('selected.every(k=>k<=8)') and pg.locator('#cutoff-out').inner_text()=='8')
 shot(pg,'Fourier_Tiefpass_DPR125_1362x696.png')
 pg.locator('#filter').select_option('Hochpass');sett(pg,'cutoff',8)
 check('Hochpass und aktive Harmonische',pg.evaluate('selected.every(k=>k>=8)') and pg.locator('#cutoff-out').inner_text()=='8')
 pg.locator('#filter').select_option('Alle')
 pg.locator('#original').uncheck();calls=pg.evaluate(count_render);check('Originalsignal unabhängig ausblendbar',len([x for x in calls if x['id']=='signal-plot'])==1)
 pg.locator('#sum').uncheck();calls=pg.evaluate(count_render);check('Summenkurve in beiden Zeitdiagrammen ausgeblendet',len([x for x in calls if x['id']=='signal-plot'])==0 and len([x for x in calls if x['id']=='parts-plot'])==11)
 pg.locator('#individual').uncheck();calls=pg.evaluate(count_render);check('Einzelkomponenten unabhängig ausblendbar',not calls)
 pg.locator('#original').check();pg.locator('#sum').check();pg.locator('#individual').check()
 check('Wiedereinblenden stellt beide Zeitdiagramme wieder her',len(pg.evaluate(count_render))==14)
 check('Wiederholte reale Bedienung ändert Backing-Store nicht',stable(start,metrics(pg)) and valid(metrics(pg)),metrics(pg))
 # DPR and dimensions, including many more redraws than the failure used.
 for W,H,dpr in [(1362,696,1),(1362,696,1.25),(1362,696,1.5),(1362,696,2),(1362,696,2.5),(1362,696,3),(1000,690,1.25),(1920,1080,1.5),(390,844,3)]:
  c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=dpr,offline=True);q=c.new_page();setup(q,f'{W}x{H}-{dpr}');q.goto(fixed.as_uri());q.wait_for_timeout(100)
  q.locator('#signal').select_option('Rechteck');sett(q,'components',11);m0=metrics(q)
  q.evaluate('()=>{for(let i=0;i<24;i++)drawAll()}');q.wait_for_timeout(50);m1=metrics(q)
  check(f'DPR {dpr}, {W}×{H}: 24 Redraws idempotent',valid(m1) and stable(m0,m1),[(z['bw'],z['bh']) for z in m1])
  check(f'DPR {dpr}, {W}×{H}: kein horizontaler Überlauf und alle drei Diagramme lesbar',q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and all(z['w']>190 and z['h']>=180 for z in m1))
  if (W,H,dpr) in [(1362,696,1.5),(1362,696,2),(1000,690,1.25),(1920,1080,1.5),(390,844,3)]:shot(q,f'Fourier_Nachher_{W}x{H}_DPR{str(dpr).replace(".","")}.png')
  c.close()
 # Runtime resize and emulated display scaling/zoom in same live page.
 for W,H in [(1000,690),(390,844),(1920,1080),(1362,696)]:
  pg.set_viewport_size({'width':W,'height':H});pg.wait_for_timeout(170)
  check(f'Live-Resize auf {W}×{H} ohne Benutzeraktion',valid(metrics(pg)),[(x['bw'],x['bh']) for x in metrics(pg)])
 # Actual Chromium CDP device scale factor changes; this also triggers DPR
 # media-query observation independently of the content.
 session=ctx.new_cdp_session(pg)
 for r in [1.5,2,1.25]:
  session.send('Emulation.setDeviceMetricsOverride',{'width':1362,'height':696,'deviceScaleFactor':r,'mobile':False})
  pg.wait_for_timeout(400)
  check(f'Live-DPR-Wechsel auf {r} ohne Reglerbewegung',valid(metrics(pg)) and all(abs(x['dpr']-r)<1e-8 for x in metrics(pg)),metrics(pg))
 session.send('Emulation.clearDeviceMetricsOverride');pg.wait_for_timeout(150)
 for zoom in [1.25,1.5,1.0]:
  pg.evaluate('z=>document.body.style.zoom=String(z)',zoom);pg.wait_for_timeout(150)
  check(f'CSS-Zoom {zoom}: CSS-Abmessungen neu berücksichtigt',valid(metrics(pg)),[(x['bw'],x['bh']) for x in metrics(pg)])
 # A mirror of actual repository path structure ensures relative download
 # links work without touching live Pages.
 with tempfile.TemporaryDirectory() as tmp:
  mirror=Path(tmp);target=mirror/'simulationen/fourier/index-test.html';target.parent.mkdir(parents=True)
  download=mirror/'downloads/python/fourier/Fourier_1D_GUI.py';download.parent.mkdir(parents=True)
  shutil.copyfile(fixed,target);shutil.copyfile(source,download)
  class QuietHandler(http.server.SimpleHTTPRequestHandler):
   def log_message(self,*_):pass
  server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(QuietHandler,directory=tmp))
  thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
  host='http://127.0.0.1:'+str(server.server_port)
  local=b.new_context(viewport={'width':1362,'height':696},accept_downloads=True)
  local.route('**/*',lambda route:route.continue_() if route.request.url.startswith(host+'/') else route.abort())
  q=local.new_page();setup(q,'download-mirror',False);q.goto(host+'/simulationen/fourier/index-test.html')
  try:
   with q.expect_download(timeout=10000) as dl:q.get_by_text('Python-Version dieser Demo herunterladen').click()
   downloaded=dl.value;check('Relativer Python-Download in lokalem HTTP-Spiegel unverändert und bytegleich',downloaded.suggested_filename=='Fourier_1D_GUI.py' and sha(downloaded.path())==sha(source))
  except Exception as e:check('Relativer Python-Download in lokalem HTTP-Spiegel unverändert und bytegleich',False,str(e))
  check('Portal-Rücklink und kein HTML-Epizykel-Angebot',q.locator('header a').get_attribute('href')=='../../index.html' and q.locator('canvas').count()==3 and not q.get_by_text('Epizykel',exact=False).count())
  local.close();server.shutdown();server.server_close()
 check('Standalone Offline-Test: keine externen Ressourcen',all(url.startswith('file:') for _,url in requests),requests[:4])
 check('Keine JavaScript-Fehler im korrigierten Browserlauf',not errors,errors)
 check('Keine Browser-Konsolenwarnung im korrigierten Browserlauf',not console,console)
 b.close()
summary={'passed':sum(x['passed'] for x in results),'total':len(results),'numeric_cases':num_cases,'max_signal_error':signal_err,'max_coeff_error':coeff_err,'max_recon_error':recon_err,'max_rms_error':rms_err,'noise_selection_diffs':noise_diffs,'noise_active_count_diffs':python_active_diffs,'original_backing_growth':growth,'fixed_sha256':sha(fixed),'original_html_sha256':sha(orig),'python_sha256':sha(source),'results':results,'errors':errors,'console':console,'requests':requests}
(base/'fourier-results.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print(f'FINAL {summary["passed"]} / {summary["total"]}',flush=True)
sys.exit(0 if summary['passed']==summary['total'] else 1)
