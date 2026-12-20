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
var BUILD = "79";
var SELLO = "33cb3d3e03d9";   /* huella del armazon, ver herramientas/sellar.py */
var CACHE = "z18-" + BUILD;

/* La portada debe seguir visible si la primera apertura tras actualizar
   ocurre sin red. El vídeo, las arenas y el sonido se guardan al usarlos. */
var ARMAZON = [
  "./",
  "inicio.html",
  "demo.css?v=" + BUILD,
  "identidad.js?v=" + BUILD,
  "game/stages.js?v=" + BUILD,
  "game/metro.js?v=" + BUILD,
  "game/equipo.js?v=" + BUILD,
  "game/ramadas.js?v=" + BUILD,
  "game/fonda.js?v=" + BUILD,
  "demo.js?v=" + BUILD,
  "assets/logo.webp",
  "assets/intro-frame0.webp",
  "assets/sel-bg.webp",
  "assets/bungee.ttf",
  "assets/pixel.ttf",
  "manifest.json"
];

var ESPERA_RED = 3000;   /* con senal a medias, la red tiene tres segundos */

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
          return c.put(u, r);
        });
      }));
    }).then(function(){ return self.skipWaiting(); })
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
  e.waitUntil(caches.keys().then(function(ks){
    return Promise.all(ks.map(function(k){
      return k !== CACHE && k.indexOf("z18-") === 0 ? caches.delete(k) : null;
    }));
  }).then(function(){ return self.clients.claim(); }));
});

function guardar(req, res){
  if(res && res.ok && res.status !== 206){
    var copia = res.clone();
    caches.open(CACHE).then(function(c){ return c.put(req, copia); }).catch(function(){});
  }
  return res;
}

/* El documento: red primero PERO con plazo. Sin plazo, una senal que
   conecta y no trae datos —el metro, un ascensor— deja la pantalla en
   blanco teniendo una copia buena guardada. */
function documento(req){
  return new Promise(function(listo){
    var resuelto = false;
    var reloj = setTimeout(function(){
      if(resuelto) return;
      caches.match("inicio.html").then(function(hit){
        if(hit && !resuelto){ resuelto = true; listo(hit); }
      });
    }, ESPERA_RED);
    fetch(req).then(function(r){
      guardar(req, r);
      clearTimeout(reloj);
      if(!resuelto){ resuelto = true; listo(r); }
    }).catch(function(){
      clearTimeout(reloj);
      if(resuelto) return;
      caches.match("inicio.html").then(function(hit){
        resuelto = true;
        listo(hit || Response.error());
      });
    });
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
    e.respondWith(caches.match(req).then(function(hit){
      return hit || fetch(req).then(function(r){ return guardar(req, r); });
    }));
    return;
  }

  /* El manifiesto cambia el nombre y el icono de la app instalada:
     servirlo de la cache deja al lanzador con los de ayer. Red
     primero, con la copia como paracaidas. */
  if(url.pathname.indexOf("manifest") >= 0){
    e.respondWith(fetch(req).then(function(r){ return guardar(req, r); })
      .catch(function(){ return caches.match(req).then(function(h){ return h || Response.error(); }); }));
    return;
  }

  /* Arte, musica y tipografias: el nombre del archivo es su version,
     asi que la cache primero y a la red solo la primera vez. */
  e.respondWith(caches.match(req).then(function(hit){
    if(hit) return hit;
    return fetch(req).then(function(r){ return guardar(req, r); })
      .catch(function(){ return Response.error(); });
  }));
});
