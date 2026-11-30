# REP7 – Réplica «gafas 10 s» (vídeo del hombre publicado 22-11) con avatar D — 30-11-2026
Avatar D: `avatares/hombreD_55/` (hombre 55, mediterráneo, pelo oscuro con canas, barba canosa, camiseta azul marino, cocina).
Bolsas: NB2 no las hincha si se pide mantener la cara (2 intentos fallidos) → `scripts/propios/marcar_bolsas.py` (luz encima + sombra en el pliegue, gratis) funciona.
Imágenes NB2 v3 desde `D_cocina_marcada` (1 sola pasada NB2 + bolsas gratis). Gafas con la FOTO REAL `productos/kit/frente_apagado.png` / `encendido.png` → tamaño y acabado reales; sin la foto, NB2 hizo gafas enormes y brillantes e inventó botones «⏻ Mode».
Referencias de pose: fotogramas del hombre `REP1_I1/I2/I3/I5` (nunca imágenes de otra réplica).
Clips seedance-2.5 480p seed 2611 sin audio: c1 (I1→I1 encendida), c2, c3 (I3→I5), c5 (I7). c4 reutilizado del hombre (REP1_c4a/c4b).
Coste: avatar + imágenes ≈ 2,38 · clips 15,51 → ≈ 17,9 créditos.
Lecciones: 1) no encadenar ediciones NB2 (cada pasada pierde nitidez); 2) gafas siempre con la foto real del producto; 3) replicar desde el ORIGINAL, no desde otra réplica; 4) igualar color LAB con el original no sirve aquí (solo el plano 1 del hombre es oscuro) → pedir la luz en el prompt del plano 1.
