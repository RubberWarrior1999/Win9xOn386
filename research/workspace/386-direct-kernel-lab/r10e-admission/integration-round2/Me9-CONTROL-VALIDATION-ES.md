# Chaves en Windows Me: validación actual

UTC: 2026-12-09T00:54:45.692615+00:00

Se confirmaron menú de vídeo, título con créditos, selección de Chaves contra Quico y combate con escenario y HUD. Up produjo un salto y V una patada fuerte con bloqueo de Quico. No se terminó una ronda completa. La ventana blanca/negra inicial fue transitoria: la inicialización y conversión de imágenes originales terminaron sin parchear el juego. La CPU es Cx486DLC40 de control; no es una validación del juego en Am386. La pantalla nativa Display Properties confirmó Cirrus Logic a 640×480 y 256 colores después de salir del juego; no se cambió el modo. No es una llamada GetDeviceCaps capturada durante el combate. Alt+F4 produjo un aviso original calificado: List index out of bounds (1). FormClose accede al índice 1 de una lista de música serializada con un elemento; no se capturó el Count en el punto de lanzamiento. El proceso terminó con código 0. El aviso durante el cierre se conserva; no se clasifica como salida sin errores. Apagado nativo de Windows verificado.

Me9 confirmó audio nativo del juego original en el control Cx486DLC40: DirectSoundCreate, creación de búferes y Buffer.Play con S_OK, proveedor y llamador verificados. Se conservaron PCM estéreo de 48 kHz de la ficha y de la música de combate: RMS -37,91 y -32,72 dBFS respectivamente. La captura ocurre antes de la ganancia del anfitrión, que sigue silenciado. No hay síntesis ni normalización. Los fallos del instrumental de Me6 y la salida forzada del auxiliar DDHelp en Me7 permanecen como resultados históricos separados.

Evidencia reproducible: `Me9-validation-checkpoint-08.json`, `Me9-close-dialog-qualified.json`, `Me9-close-lifecycle-progress.json`, `Me9-native-coin-PCM-1s.json`, `Me9-native-battle-music-PCM-1s.json` y `windows/me-apps-9/native-player-input-and-attack-observed.json`.

Los informes anteriores se conservan por hash en `document-history/*.zlib`; descomprimir con zlib y comprobar SHA-256 indicado en el nombre antes de restaurar. No se incluyen discos ni ISO en estos archivos.
