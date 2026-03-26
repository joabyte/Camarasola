# ================================================
# CANNAI - CAMARA FIX - CAMBIAR SOLO ESTAS 2
# ================================================

GITHUB_TOKEN = "ghp_TuTokenAqui"
GITHUB_REPO  = "joabyte/Cannai"

# ================================================
# NO TOQUES NADA DE ACA PARA ABAJO
# ================================================

import subprocess, sys
print("Instalando dependencias...")
subprocess.check_call([sys.executable, "-m", "pip", "install", "PyGithub", "-q"])
from github import Github

print("Conectando con GitHub...")
repo = Github(GITHUB_TOKEN).get_repo(GITHUB_REPO)

def subir(path, texto):
    import base64, urllib.request, json
    contenido = texto.encode("utf-8")
    b64 = base64.b64encode(contenido).decode("utf-8")
    api_url = "https://api.github.com/repos/" + GITHUB_REPO + "/contents/" + path
    headers = {
        "Authorization": "token " + GITHUB_TOKEN,
        "Accept": "application/vnd.github.v3+json",
        "Content-Type": "application/json"
    }
    sha = None
    try:
        req = urllib.request.Request(api_url, headers=headers)
        resp = urllib.request.urlopen(req)
        data = json.loads(resp.read().decode("utf-8"))
        sha = data.get("sha")
    except Exception:
        sha = None
    body = {"message": "fix camara getUserMedia", "content": b64}
    if sha:
        body["sha"] = sha
    body_bytes = json.dumps(body).encode("utf-8")
    req2 = urllib.request.Request(api_url, data=body_bytes, headers=headers, method="PUT")
    try:
        urllib.request.urlopen(req2)
        print("  OK -> " + path)
    except Exception as e:
        print("  ERROR -> " + path + " : " + str(e))

# ==================== CAMARA - solo este archivo ====================

CAM = ""

# ---- HTML de la seccion camara ----
CAM += "seccion_camara = \"\"\"\n"
CAM += "<section class='sec' id='sec-camara'>\n"
CAM += "<div class='stit'>IA SCAN</div>\n"
CAM += "<div class='ssub'>Escanea tu planta para diagnostico completo</div>\n"
CAM += "<div class='card'>\n"
CAM += "<div class='ctit'>\U0001f4f7 Escanear Planta</div>\n"
CAM += "<input type='file' id='fotoInput' accept='image/*' style='display:none'>\n"

CAM += "<div id='estadoInicial'>\n"
CAM += "  <div style='text-align:center;padding:18px 0 14px'>\n"
CAM += "    <div style='font-size:64px;margin-bottom:10px'>\U0001f33f</div>\n"
CAM += "    <p style='font-size:13px;color:var(--mut);line-height:1.6'>Toma una foto de tu planta y la IA detecta plagas, carencias, excesos y da el tratamiento</p>\n"
CAM += "  </div>\n"
CAM += "  <div style='display:flex;gap:10px;margin-top:4px'>\n"
CAM += "    <button id='btnCamara' style='flex:1;padding:14px 8px;border-radius:14px;border:none;background:linear-gradient(135deg,#16a34a,#4ade80);color:#000;font-family:Space Grotesk;font-size:14px;font-weight:700;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:8px;box-shadow:0 4px 16px rgba(74,222,128,.3)'>\U0001f4f7 Camara</button>\n"
CAM += "    <button id='btnGaleria' style='flex:1;padding:14px 8px;border-radius:14px;border:1px solid rgba(255,255,255,.15);background:rgba(255,255,255,.06);color:#e8fce8;font-family:Space Grotesk;font-size:14px;font-weight:700;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:8px'>\U0001f5bc\ufe0f Galeria</button>\n"
CAM += "  </div>\n"
CAM += "</div>\n"

CAM += "<div id='estadoVisor' style='display:none'>\n"
CAM += "  <div style='position:relative;border-radius:14px;overflow:hidden;margin-bottom:12px'>\n"
CAM += "    <video id='videoStream' autoplay playsinline muted style='width:100%;max-height:320px;object-fit:cover;display:block;border-radius:14px;box-shadow:0 6px 24px rgba(0,0,0,.6)'></video>\n"
CAM += "    <div style='position:absolute;inset:0;border:2px solid rgba(74,222,128,.4);border-radius:14px;pointer-events:none'></div>\n"
CAM += "    <div style='position:absolute;top:10px;left:50%;transform:translateX(-50%);background:rgba(0,0,0,.55);backdrop-filter:blur(8px);border:1px solid rgba(255,255,255,.15);border-radius:20px;padding:4px 14px;font-size:11px;color:#e8fce8;white-space:nowrap'>Apunta a tu planta</div>\n"
CAM += "    <div id='indicadorCamara' style='position:absolute;bottom:14px;left:50%;transform:translateX(-50%);width:60px;height:60px;border-radius:50%;background:linear-gradient(135deg,#16a34a,#4ade80);display:flex;align-items:center;justify-content:center;font-size:26px;cursor:pointer;box-shadow:0 4px 20px rgba(74,222,128,.5);border:3px solid rgba(255,255,255,.3)'>\U0001f4f7</div>\n"
CAM += "  </div>\n"
CAM += "  <div style='display:flex;gap:10px'>\n"
CAM += "    <button id='btnCerrarCamara' style='flex:1;padding:11px;border-radius:12px;border:1px solid rgba(255,255,255,.15);background:rgba(255,255,255,.06);color:#e8fce8;font-family:Space Grotesk;font-size:13px;font-weight:600;cursor:pointer'>X Cancelar</button>\n"
CAM += "    <button id='btnFlip' style='flex:1;padding:11px;border-radius:12px;border:1px solid rgba(74,222,128,.3);background:rgba(74,222,128,.08);color:var(--acc);font-family:Space Grotesk;font-size:13px;font-weight:600;cursor:pointer'>Voltear</button>\n"
CAM += "  </div>\n"
CAM += "  <canvas id='canvasCaptura' style='display:none'></canvas>\n"
CAM += "</div>\n"

CAM += "<div id='estadoFoto' style='display:none'>\n"
CAM += "  <img id='fotoPreview' alt='' style='width:100%;max-height:300px;object-fit:cover;border-radius:14px;display:block;margin-bottom:12px;box-shadow:0 6px 24px rgba(0,0,0,.5)'>\n"
CAM += "  <div style='display:flex;gap:10px'>\n"
CAM += "    <button id='btnAnalizar' style='flex:2;padding:14px;border-radius:14px;border:none;background:linear-gradient(135deg,#16a34a,#4ade80);color:#000;font-family:Space Grotesk;font-size:14px;font-weight:700;cursor:pointer;box-shadow:0 4px 16px rgba(74,222,128,.3)'>\U0001f9ec Analizar con IA</button>\n"
CAM += "    <button id='btnNueva' style='flex:1;padding:14px;border-radius:14px;border:1px solid rgba(255,255,255,.15);background:rgba(255,255,255,.06);color:#e8fce8;font-family:Space Grotesk;font-size:13px;font-weight:600;cursor:pointer'>Nueva</button>\n"
CAM += "  </div>\n"
CAM += "</div>\n"

CAM += "<div id='estadoCargando' style='display:none;padding:20px 0;text-align:center'>\n"
CAM += "  <div style='font-size:13px;color:var(--mut);margin-bottom:12px' id='textoScan'>\U0001f33f Analizando tu planta...</div>\n"
CAM += "  <div style='width:100%;background:rgba(255,255,255,.07);border-radius:4px;height:6px'>\n"
CAM += "    <div id='barraScan' style='width:0%;height:6px;background:linear-gradient(90deg,#16a34a,#4ade80);border-radius:4px;transition:width .5s'></div>\n"
CAM += "  </div>\n"
CAM += "</div>\n"

CAM += "<div id='estadoResultado' style='display:none;margin-top:14px;padding:14px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.12);border-radius:14px;font-size:12px;line-height:1.8;white-space:pre-wrap'></div>\n"
CAM += "</div>\n"

CAM += "<div class='card'>\n"
CAM += "<div class='ctit'>\U0001f4a1 Consejos para mejor diagnostico</div>\n"
CAM += "<div class='paso'><div class='paso-num'>1</div><div><div class='paso-tit'>Buena iluminacion</div><div class='paso-sub'>Luz natural o LED blanca neutra. El flash tapa los colores reales.</div></div></div>\n"
CAM += "<div class='paso'><div class='paso-num'>2</div><div><div class='paso-tit'>Enfocar el problema</div><div class='paso-sub'>Acercate a las hojas afectadas. Fotografiar el enves si hay manchas.</div></div></div>\n"
CAM += "<div class='paso'><div class='paso-num'>3</div><div><div class='paso-tit'>Foto general</div><div class='paso-sub'>Ayuda a ver si el problema es generalizado o localizado.</div></div></div>\n"
CAM += "</div>\n"
CAM += "</section>\n"
CAM += "\"\"\"\n"

# ---- JS de la camara ----
CAM += "\n"
CAM += "js_camara = \"\"\"\n"
CAM += "// === CAMARA v2 getUserMedia con permisos ===\n"
CAM += "var fotoB64=null;\n"
CAM += "var fotoMime='image/jpeg';\n"
CAM += "var streamActivo=null;\n"
CAM += "var camaraFrontal=false;\n"
CAM += "\n"
CAM += "function mostrarEstado(id){\n"
CAM += "  ['estadoInicial','estadoVisor','estadoFoto','estadoCargando'].forEach(function(s){\n"
CAM += "    var el=document.getElementById(s);\n"
CAM += "    if(el)el.style.display=(s===id)?'block':'none';\n"
CAM += "  });\n"
CAM += "}\n"
CAM += "\n"
CAM += "function detenerStream(){\n"
CAM += "  if(streamActivo){\n"
CAM += "    streamActivo.getTracks().forEach(function(t){t.stop();});\n"
CAM += "    streamActivo=null;\n"
CAM += "  }\n"
CAM += "}\n"
CAM += "\n"
CAM += "async function iniciarCamara(){\n"
CAM += "  detenerStream();\n"
CAM += "  var constraints={video:{facingMode:camaraFrontal?'user':'environment',width:{ideal:1280},height:{ideal:720}},audio:false};\n"
CAM += "  try{\n"
CAM += "    var stream=await navigator.mediaDevices.getUserMedia(constraints);\n"
CAM += "    streamActivo=stream;\n"
CAM += "    var video=document.getElementById('videoStream');\n"
CAM += "    video.srcObject=stream;\n"
CAM += "    mostrarEstado('estadoVisor');\n"
CAM += "  }catch(err){\n"
CAM += "    if(err.name==='NotAllowedError'||err.name==='PermissionDeniedError'){\n"
CAM += "      alert('Permiso de camara denegado. Habilita el permiso en Configuracion del navegador y recarga la pagina.');\n"
CAM += "    }else if(err.name==='NotFoundError'){\n"
CAM += "      alert('No se encontro camara en este dispositivo.');\n"
CAM += "    }else{\n"
CAM += "      alert('No se pudo acceder a la camara: '+err.message);\n"
CAM += "    }\n"
CAM += "    mostrarEstado('estadoInicial');\n"
CAM += "  }\n"
CAM += "}\n"
CAM += "\n"
CAM += "function capturarFoto(){\n"
CAM += "  var video=document.getElementById('videoStream');\n"
CAM += "  var canvas=document.getElementById('canvasCaptura');\n"
CAM += "  canvas.width=video.videoWidth||1280;\n"
CAM += "  canvas.height=video.videoHeight||720;\n"
CAM += "  var ctx=canvas.getContext('2d');\n"
CAM += "  ctx.drawImage(video,0,0);\n"
CAM += "  var dataURL=canvas.toDataURL('image/jpeg',0.92);\n"
CAM += "  fotoB64=dataURL.split(',')[1];\n"
CAM += "  fotoMime='image/jpeg';\n"
CAM += "  document.getElementById('fotoPreview').src=dataURL;\n"
CAM += "  detenerStream();\n"
CAM += "  document.getElementById('estadoResultado').style.display='none';\n"
CAM += "  document.getElementById('estadoResultado').innerHTML='';\n"
CAM += "  mostrarEstado('estadoFoto');\n"
CAM += "}\n"
CAM += "\n"
CAM += "document.getElementById('btnCamara').addEventListener('click',function(){\n"
CAM += "  camaraFrontal=false;\n"
CAM += "  iniciarCamara();\n"
CAM += "});\n"
CAM += "document.getElementById('indicadorCamara').addEventListener('click',function(){\n"
CAM += "  capturarFoto();\n"
CAM += "});\n"
CAM += "document.getElementById('btnFlip').addEventListener('click',function(){\n"
CAM += "  camaraFrontal=!camaraFrontal;\n"
CAM += "  iniciarCamara();\n"
CAM += "});\n"
CAM += "document.getElementById('btnCerrarCamara').addEventListener('click',function(){\n"
CAM += "  detenerStream();\n"
CAM += "  mostrarEstado('estadoInicial');\n"
CAM += "});\n"
CAM += "document.getElementById('btnGaleria').addEventListener('click',function(){\n"
CAM += "  var inp=document.getElementById('fotoInput');\n"
CAM += "  inp.removeAttribute('capture');\n"
CAM += "  inp.click();\n"
CAM += "});\n"
CAM += "document.getElementById('fotoInput').addEventListener('change',function(e){\n"
CAM += "  var archivo=e.target.files[0];\n"
CAM += "  if(!archivo)return;\n"
CAM += "  fotoMime=archivo.type||'image/jpeg';\n"
CAM += "  var lector=new FileReader();\n"
CAM += "  lector.onload=function(ev){\n"
CAM += "    fotoB64=ev.target.result.split(',')[1];\n"
CAM += "    document.getElementById('fotoPreview').src=ev.target.result;\n"
CAM += "    document.getElementById('estadoResultado').style.display='none';\n"
CAM += "    document.getElementById('estadoResultado').innerHTML='';\n"
CAM += "    mostrarEstado('estadoFoto');\n"
CAM += "  };\n"
CAM += "  lector.readAsDataURL(archivo);\n"
CAM += "  this.value='';\n"
CAM += "});\n"
CAM += "document.getElementById('btnNueva').addEventListener('click',function(){\n"
CAM += "  fotoB64=null;\n"
CAM += "  document.getElementById('estadoResultado').style.display='none';\n"
CAM += "  document.getElementById('estadoResultado').innerHTML='';\n"
CAM += "  mostrarEstado('estadoInicial');\n"
CAM += "});\n"
CAM += "document.getElementById('btnAnalizar').addEventListener('click',function(){\n"
CAM += "  if(!fotoB64)return;\n"
CAM += "  var pasos=[\n"
CAM += "    {p:15,t:'\U0001f50d Analizando estructura de la planta...'},\n"
CAM += "    {p:35,t:'\U0001f7e1 Evaluando coloracion y patron de hojas...'},\n"
CAM += "    {p:55,t:'\U0001f99f Buscando plagas y enfermedades...'},\n"
CAM += "    {p:75,t:'\U0001f9ea Evaluando estado nutricional...'},\n"
CAM += "    {p:90,t:'\U0001f4dd Generando diagnostico y tratamiento...'}\n"
CAM += "  ];\n"
CAM += "  mostrarEstado('estadoCargando');\n"
CAM += "  document.getElementById('estadoResultado').style.display='none';\n"
CAM += "  var idx=0;\n"
CAM += "  var timer=setInterval(function(){\n"
CAM += "    if(idx<pasos.length){document.getElementById('textoScan').textContent=pasos[idx].t;document.getElementById('barraScan').style.width=pasos[idx].p+'%';idx++;}\n"
CAM += "  },1200);\n"
CAM += "  fetch('/api/analyze',{\n"
CAM += "    method:'POST',\n"
CAM += "    headers:{'Content-Type':'application/json'},\n"
CAM += "    body:JSON.stringify({image:fotoB64,media_type:fotoMime})\n"
CAM += "  })\n"
CAM += "  .then(function(r){return r.json();})\n"
CAM += "  .then(function(datos){\n"
CAM += "    clearInterval(timer);\n"
CAM += "    document.getElementById('barraScan').style.width='100%';\n"
CAM += "    document.getElementById('textoScan').textContent='\u2705 Analisis completado';\n"
CAM += "    setTimeout(function(){\n"
CAM += "      mostrarEstado('estadoFoto');\n"
CAM += "      var res=document.getElementById('estadoResultado');\n"
CAM += "      res.innerHTML=formatearAnalisis(datos.analysis||'No se pudo obtener el analisis.');\n"
CAM += "      res.style.display='block';\n"
CAM += "    },600);\n"
CAM += "  })\n"
CAM += "  .catch(function(){\n"
CAM += "    clearInterval(timer);\n"
CAM += "    mostrarEstado('estadoFoto');\n"
CAM += "    var res=document.getElementById('estadoResultado');\n"
CAM += "    res.textContent='Error al analizar. Verificar la API key en Render.';\n"
CAM += "    res.style.display='block';\n"
CAM += "  });\n"
CAM += "});\n"
CAM += "\n"
CAM += "function formatearAnalisis(texto){\n"
CAM += "  var secs=['ESTADO GENERAL','PROBLEMAS DETECTADOS','DIAGNOSTICO','PLAGAS O ENFERMEDADES','CARENCIAS NUTRICIONALES','EXCESOS','TRATAMIENTO PASO A PASO','MEZCLA DE ABONO RECOMENDADA'];\n"
CAM += "  var icos={'ESTADO GENERAL':'\U0001f331','PROBLEMAS DETECTADOS':'\U0001f50d','DIAGNOSTICO':'\U0001f9ec','PLAGAS O ENFERMEDADES':'\U0001f99f','CARENCIAS NUTRICIONALES':'\U0001f7e1','EXCESOS':'\U0001f534','TRATAMIENTO PASO A PASO':'\U0001f48a','MEZCLA DE ABONO RECOMENDADA':'\U0001f9ea'};\n"
CAM += "  var html=texto;\n"
CAM += "  secs.forEach(function(s){var ico=icos[s]||'';html=html.replace(s+':','<span style=\"display:block;font-weight:700;color:#4ade80;font-size:11px;text-transform:uppercase;letter-spacing:1px;margin-top:12px;margin-bottom:4px\">'+ico+' '+s+'</span>');});\n"
CAM += "  return html;\n"
CAM += "}\n"
CAM += "\"\"\"\n"

print(CAM)

print("")
print("=" * 50)
print("  REFERENCIA DE USO EN EL PY PRINCIPAL:")
print("=" * 50)
print("")
print("  En tu script de deploy, reemplazar:")
print("")
print("  HTML: buscar la linea:")
print("  H += \"<section class='sec' id='sec-camara'>\"")
print("  ...hasta el cierre </section>")
print("  Por: el contenido de seccion_camara")
print("")
print("  JS: buscar la linea:")
print("  H += \"// === CAMARA BIOHUERTA STYLE ===\"")
print("  ...hasta antes de // CHAT")
print("  Por: el contenido de js_camara")
print("=" * 50)
