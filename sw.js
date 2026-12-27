/* ===================================================================
   ZOMBIES EN EL 18 — service worker

   Existe por DOS motivos y ninguno es la velocidad:
   1. Android no ofrece instalar (WebAPK) sin un service worker que
      atienda `fetch`. Sin el, el icono y el nombre de esta app no
      llegan nunca al lanzador.
   2. Que el juego no muera con la senal a medias en la micro.

   ───────────────────────────────────────────────────────────────────
   LA REGLA NUEVA: UNA VERSION ENTERA O NINGUNA.

   Antes iba a la red primero archivo por archivo, y cada archivo caia
   a la cache por su cuenta cuando la red fallaba. Eso tiene un fallo
   que no se ve hasta que pasa y que es imposible de reproducir
   pidiendolo: con la senal a medias se podia servir el `inicio.html`
   NUEVO y, al segundo siguiente, el `demo.js` VIEJO desde la cache.
   El juego arrancaba hecho de dos versiones. Eso es lo que se veia
   como «vuelve la version anterior» y «se corta un poco».

   Ahora la unidad es la VERSION, no el archivo:

   · `BUILD` es el numero de esta version y tiene que ser el mismo que
     el `?v=` de los archivos en `inicio.html`. `chk-arnes` lo compara
     y falla si se separan: si no, un despliegue podria dejar el
     service worker sirviendo el armazon de otra version sin que nadie
     se entere, que es el fallo que esto viene a cerrar.
   · El armazon —documento, estilos y los tres scripts— se descarga
     ENTERO al instalar. Si falta uno, la instalacion falla y el
     telefono SIGUE con la version anterior completa. Mejor una
     version vieja que funciona que una mezcla que no.
   · Recien cuando el armazon esta completo el service worker nuevo
     toma el mando (`skipWaiting` va DESPUES de la descarga, no antes).
   · Cada version vive en su propia cache y al activarse se borran las
     demas. Como los scripts llevan `?v=` en la URL, un archivo de otra
     version ni siquiera puede encontrarse.
   =================================================================== */
var BUILD = "146";
var SELLO = "892e7e8c206f";   /* huella del armazon, ver herramientas/sellar.py */
var CACHE = "z18-" + BUILD;

/* La portada debe seguir visible si la primera apertura tras actualizar
   ocurre sin red. El vídeo, las arenas y el sonido se guardan al usarlos. */
var ARMAZON = [
  "./",
  "inicio.html",
  "demo.css?v=" + BUILD,
  "historia.css?v=" + BUILD,
  "identidad.js?v=" + BUILD,
  "game/pantalla.js?v=" + BUILD,
  "game/historia.js?v=" + BUILD,
  "game/zombis.js?v=" + BUILD,
  "game/entradas.js?v=" + BUILD,
  "game/cercos.js?v=" + BUILD,
  "game/fuego.js?v=" + BUILD,
  "game/calle.js?v=" + BUILD,
  "game/stages.js?v=" + BUILD,
  "game/metro.js?v=" + BUILD,
  "game/equipo.js?v=" + BUILD,
  "game/armas.js?v=" + BUILD,
  "game/cuerpos.js?v=" + BUILD,
  "game/andenes.js?v=" + BUILD,
  "game/publico.js?v=" + BUILD,
  "game/ramadas.js?v=" + BUILD,
  "game/jefes.js?v=" + BUILD,
  "game/cabina.js?v=" + BUILD,
  "game/fonda.js?v=" + BUILD,
  "game/finales.js?v=" + BUILD,
  "game/cuadros.js?v=" + BUILD,
  "game/aliados.js?v=" + BUILD,
  "game/estatua.js?v=" + BUILD,
  "game/laminas.js?v=" + BUILD,
  "game/poderes.js?v=" + BUILD,
  "game/nuevos.js?v=" + BUILD,
  "game/horda.js?v=" + BUILD,
  "game/ritmo.js?v=" + BUILD,
  "demo.js?v=" + BUILD,
  "assets/logo.webp",
  "assets/intro-frame0.webp",
  "assets/sel-bg.webp",
  "assets/bungee.ttf",
  "assets/pixel.ttf",
  "assets/dmsans-500.ttf",
  "manifest.json"
];

var ESPERA_RED = 3000;   /* con senal a medias, la red tiene tres segundos */

/* R09: una pieza solo entra al paquete si es lo que dice ser. Un 200 con otro contenido (una pagina
   de error con buen estado, un documento de otra compilacion) rompe la instalacion entera. */
function tipoDe(r){ return (r.headers && r.headers.get("content-type") || "").toLowerCase(); }
function pieza(u, r){
  var limpio = u.split("?")[0];
  var tipo = tipoDe(r);
  if(/\.js$/.test(limpio) && tipo.indexOf("javascript") < 0) return Promise.reject(new Error("tipo incorrecto " + u));
  if(/\.css$/.test(limpio) && tipo.indexOf("css") < 0) return Promise.reject(new Error("tipo incorrecto " + u));
  if(limpio === "./" && tipo.indexOf("text/html") < 0) return Promise.reject(new Error("tipo incorrecto " + u));
  if(limpio === "inicio.html"){
    if(tipo.indexOf("text/html") < 0) return Promise.reject(new Error("tipo incorrecto " + u));
    return r.clone().text().then(function(t){
      if(!esDeEstaCompilacion(t)) throw new Error("el documento no es de la compilacion " + BUILD);
    });
  }
  return Promise.resolve();
}
/* El documento lleva el numero de su compilacion en los scripts: `demo.js?v=N`. */
function esDeEstaCompilacion(texto){
  var m = /demo\.js\?v=(\d+)/.exec(texto);
  return !!m && m[1] === BUILD;
}
/* Aviso opaco para cuando no hay copia ni red: nunca HTML de otra compilacion. */
function aviso(){
  var html = '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
    '<title>Zombies en el 18</title><body style="margin:0;background:#12072b;color:#fff;font:700 20px system-ui;' +
    'display:flex;min-height:100vh;align-items:center;justify-content:center;text-align:center;padding:24px">' +
    '<div><p>No se pudo abrir el juego.<br>Revisa tu conexión.</p>' +
    '<button onclick="location.reload()" style="font:inherit;padding:14px 28px;background:#b5f644;border:0;border-radius:4px">REINTENTAR</button></div>';
  return new Response(html, {status: 503, headers: {"Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store"}});
}
/* Lectura ACTIVA: solo el paquete de esta compilacion, nunca el de otra. */
function mio(clave){ return caches.open(CACHE).then(function(c){ return c.match(clave); }); }

self.addEventListener("install", function(e){
  e.waitUntil(
    caches.open(CACHE).then(function(c){
      /* `reload` salta la cache HTTP del navegador: si no, se podria
         precargar en la cache nueva un archivo viejo que el navegador
         tenia guardado, y volveriamos al mismo problema por otra
         puerta. */
      return Promise.all(ARMAZON.map(function(u){
        return fetch(new Request(u, {cache: "reload"})).then(function(r){
          if(!r || !r.ok) throw new Error("no se pudo traer " + u);
          return pieza(u, r).then(function(){ return c.put(u, r); });
        });
      }));
    })
    /* R09: SIN `skipWaiting`. Una version nueva queda ESPERANDO mientras haya clientes de la
       anterior —una partida viva incluida— y se activa sola al cerrarse todos. Sin recargas
       forzadas y sin cambiar el paquete a mitad de una oleada. En la primera instalacion no hay
       nada que esperar y se activa igual. */
     .catch(function(err){
       /* SI LA DESCARGA SE CORTA, NO QUEDA NADA A MEDIAS. Sin esto, un
          armazon incompleto se quedaba guardado con el nombre de la
          version nueva: no llegaba a activarse, pero dejaba de ser
          cierto que «existe la cache z18-N» signifique «la version N
          esta entera». La invariante es lo unico que hace que el resto
          del archivo se pueda razonar, asi que se sostiene aqui.
          Lo encontro la prueba, no la lectura. */
       return caches.delete(CACHE).then(function(){ throw err; });
     })
  );
});

self.addEventListener("activate", function(e){
  var habiaAnteriores = false;
  e.waitUntil(caches.keys().then(function(ks){
    return Promise.all(ks.map(function(k){
      if(k !== CACHE && k.indexOf("z18-") === 0){ habiaAnteriores = true; return caches.delete(k); }   /* solo paquetes PROPIOS en desuso */
      return null;
    }));
  }).then(function(){
    /* R09: no se reclama una partida viva. Solo la primera instalacion toma el mando de las paginas
       abiertas; una actualizacion llega cuando ya no queda ninguna de la version anterior. */
    return habiaAnteriores ? null : self.clients.claim();
  }));
});

function guardar(req, res){
  /* R09: una URL versionada de OTRA compilacion nunca entra a este paquete. */
  var v = new URL(req.url).searchParams.get("v");
  if(v !== null && v !== BUILD) return res;
  if(res && res.ok && res.status !== 206){
    var copia = res.clone();
    caches.open(CACHE).then(function(c){ return c.put(req, copia); }).catch(function(){});
  }
  return res;
}

/* El documento: red primero PERO con plazo, y solo se sirve un documento UTILIZABLE de ESTA compilacion.
   Con estado de error, contenido incorrecto, el plazo vencido o un HTML de una compilacion mas nueva
   (que pediria scripts que este paquete no tiene) se entrega la copia validada de este paquete. Sin
   copia y sin red, un aviso con reintento manual. */
function documento(req){
  return new Promise(function(listo){
    var resuelto = false;
    function entregar(r){ if(!resuelto){ resuelto = true; clearTimeout(reloj); listo(r); } }
    function copia(){ return mio("inicio.html").then(function(hit){ return hit || aviso(); }); }
    var reloj = setTimeout(function(){
      if(resuelto) return;
      mio("inicio.html").then(function(hit){ if(hit) entregar(hit); });   /* sin copia se sigue esperando */
    }, ESPERA_RED);
    fetch(req).then(function(r){
      if(!r || !r.ok || r.status === 206 || tipoDe(r).indexOf("text/html") < 0) return copia().then(entregar);
      return r.clone().text().then(function(t){
        if(!esDeEstaCompilacion(t)){
          /* Otra compilacion: que se instale la nueva por su camino, sin mezclarla con esta. */
          if(self.registration && self.registration.update) self.registration.update().catch(function(){});
          return copia().then(entregar);
        }
        guardar(req, r);
        entregar(r);
      });
    }).catch(function(){ copia().then(entregar); });
  });
}

self.addEventListener("fetch", function(e){
  var req = e.request;
  if(req.method !== "GET") return;
  var url = new URL(req.url);
  if(url.origin !== self.location.origin) return;   /* lo de fuera, al navegador */

  if(req.mode === "navigate"){ e.respondWith(documento(req)); return; }

  /* Una URL con `?v=` es inmutable por construccion: el numero cambia
     con el contenido. Se sirve de la cache sin preguntar —es lo que
     hace imposible mezclar versiones— y solo se va a la red si falta. */
  if(url.searchParams.has("v")){
    e.respondWith(mio(req).then(function(hit){
      return hit || fetch(req).then(function(r){ return guardar(req, r); });
    }));
    return;
  }

  /* El manifiesto cambia el nombre y el icono de la app instalada:
     servirlo de la cache deja al lanzador con los de ayer. Red
     primero, con la copia como paracaidas. */
  if(url.pathname.indexOf("manifest") >= 0){
    e.respondWith(fetch(req).then(function(r){ return guardar(req, r); })
      .catch(function(){ return mio(req).then(function(h){ return h || Response.error(); }); }));
    return;
  }

  /* Arte, musica y tipografias: el nombre del archivo es su version,
     asi que la cache primero y a la red solo la primera vez. */
  e.respondWith(mio(req).then(function(hit){
    if(hit) return hit;
    /* Falta en ESTA version: se le pregunta al servidor aunque el navegador tenga una copia de la semana pasada con
       el mismo nombre. Si no, un retrato repintado seguiria viendose viejo hasta siete dias. */
    return fetch(req, {cache:"no-cache"}).then(function(r){ return guardar(req, r); })
      .catch(function(){ return Response.error(); });
  }));
});
