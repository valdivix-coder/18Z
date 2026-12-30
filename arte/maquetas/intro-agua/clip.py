#!/usr/bin/env python3
"""El Mapocho y la llave, para el juego (B164). `python3 clip.py` lee la prueba que animó el ilustrador (arte/entregas/intro-agua/prueba-agua.mp4: 336 cuadros a 60, tres
compases justos) y escribe assets/intro/agua-01.mp4, más liviano. También saca cuatro láminas de respaldo: `agua-0`, que es el primer cuadro y va debajo del clip, y las
tres de la llave. Con ellas la historia se entiende aunque el clip no llegue o el teléfono no lo deje correr. El cuadro 224, donde corta a la llave, queda como cuadro clave."""
import os, subprocess, tempfile
RAIZ = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../.."); DE = RAIZ + "/arte/entregas/intro-agua/prueba-agua.mp4"; A = RAIZ + "/assets/intro/"; PESO = "2450k"
if __name__ == "__main__":
    tmp = tempfile.mkdtemp(); base = ["ffmpeg", "-v", "error", "-y", "-i", DE, "-an", "-c:v", "libx264", "-preset", "slower", "-tune", "animation", "-profile:v", "high", "-level", "3.2", "-pix_fmt", "yuv420p", "-b:v", PESO, "-maxrate", "5200k", "-bufsize", "6000k", "-g", "120", "-force_key_frames", "expr:eq(n,0)+eq(n,224)", "-passlogfile", tmp + "/p"]
    subprocess.run(base + ["-pass", "1", "-f", "null", "/dev/null"], check=True); subprocess.run(base + ["-pass", "2", "-movflags", "+faststart", A + "agua-01.mp4"], check=True)
    for k, n in enumerate((0, 236, 279, 330)):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", DE, "-vf", f"select=eq(n\\,{n})", "-frames:v", "1", "-c:v", "libwebp", "-quality", "74", "-compression_level", "6", f"{A}agua-{k}-01.webp"], check=True)
    for f in ("agua-01.mp4", *(f"agua-{k}-01.webp" for k in range(4))): print(f, os.path.getsize(A + f) // 1024, "KB")
