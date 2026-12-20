# R01 · Prueba de aceptación del retorno al Metro

Se reproduce en B61 sin modificar una partida real. El guardado existe. El error es la elección de ruta al volver por Campaña.

En `pruebas/test-metro.py`, antes de cerrar el navegador, crear una página de contexto nuevo, sin compartir almacenamiento. El siguiente fragmento utiliza los nombres del archivo. Conserva la comprobación previa de errores y añade la del contexto nuevo. Es una prueba para la futura corrección. No instalarla en el corredor como una falla permanente.

```python
    prueba = b.new_page(viewport=dict(width=844, height=390),
                        has_touch=True, is_mobile=True)
    prueba.set_default_timeout(12000)
    fallos = []
    prueba.on('pageerror', lambda e: fallos.append(str(e)))
    prueba.goto(ayuda.servidor())
    prueba.tap('#skip')
    prueba.wait_for_selector('#title.ready')
    prueba.evaluate("""()=>{
      localStorage.setItem('18z.hero', 'pedrito');
      localStorage.setItem('18z.metro.v1.pedrito', JSON.stringify({
        version:1, id:'pedrito', index:2, hp:63, lives:2, kills:29,
        score:4850, elapsed:80, best:7, assist:true
      }));
    }""")
    prueba.reload()
    prueba.wait_for_selector('#title.ready')
    ok(prueba.evaluate("Metro.load('pedrito')?.score===4850"),
       'control del Metro válido antes de abrir el selector')
    prueba.tap('#credits')
    texto = prueba.locator('#goBtn').inner_text()
    ok('CONTINUAR' in texto and 'LÍNEA 1' in texto,
       'Campaña ofrece continuar el Metro', texto)
    prueba.tap('#goBtn')
    prueba.wait_for_function("Arena.state.mode==='fight'")
    datos = prueba.evaluate("""()=>{
      const s = Arena.state;
      return [s.hero, s.sector, s.hp, s.lives, s.kills, s.score,
              document.getElementById('fight').getAttribute('aria-label')];
    }""")
    ok(datos[:6] == ['pedrito', 2, 63, 2, 29, 4850] and 'Los Héroes' in datos[6],
       'se recupera la pelea en el vagón, no una partida nueva', datos)
    ok(not fallos, 'sin errores durante la vuelta', fallos)
    prueba.close()
```

La última comparación usa el objetivo accesible de la Línea 1 en B61. Cuando se amplíe el viaje mantener la comprobación del destino de esa vía o verificar su ID estable. Para comprobar `best`, `elapsed` y `usedAssist` usar el gancho local de la suite, sin publicar el gancho. La preferencia de ayuda actual y la marca de ayuda ya empleada son distintas. Añadir las variantes de la ficha. No reemplazar por `SEL.entrar('metro')`, ya que saltaría precisamente el botón que falla.

**Esperado antes de corregir.** La primera comprobación pasa. El botón dice «INICIAR RUTA». Se abre el sector 0 de Alameda con 100 de salud, tres vidas y cero puntos. Tras resolver R01 deben pasar todas.
