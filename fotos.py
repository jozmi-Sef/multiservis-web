"""Fotos de cada página del sitio actual (rutas dentro de wp-content/uploads)."""
A = "2024/10/"
def wa(*x): return [f"{A}Imagen-de-WhatsApp-2024-{n}.jpg" for n in x]
def cap(dia, *x): return [f"{A}imagen_2024-{dia}_{n}.png" for n in x]
def t(*x): return [f"{A}{n}-topaz-denoise-enhance-sharpen.jpg" for n in x]

SERVICIOS = {
 "drywall": ["2025/03/worker-builds-a-plasterboard-wall-2023-11-27-05-23-40-utc.jpg", A+"3-topaz-enhance.jpg", A+"24-topaz-enhance-930x1024.jpg"],
 "cielo-raso": cap("10-09","112531099","112857386","112816789","112709790","112837551","112755731","112732114"),
 "techos-policarbonato": t("techo_policarbonato-h1","techo_policarbonato-h2","techo_policarbonato-h3","techo_policarbonato-7777") + [A+"techo_policarbonato-7777-topaz-denoise-enhance-sharpen-1.jpg"],
 "techos-sol-y-sombra": wa("10-06-a-las-23.29.41_b4af8814","10-06-a-las-23.29.41_b4af8814-1") + cap("10-09","122642692","122731331","122804803","122821489","122748560"),
 "remodelaciones": [A+"1-topaz-enhance.jpg"] + cap("10-09","115202044","115437911","115336817","115004722","115407599","115135114","115226290","115422561","115319287","115351242"),
 "albanileria": ["2024/09/1111-1.jpg", A+"a3-topaz-denoise-enhance-faceai-sharpen.jpg"] + t("a4","a5","a6","services-a2"),
 "pintura": [A+"14-topaz-enhance-1.jpg"] + t("Pintura-2222","Pintura-b1","Pintura-b2","Pintura-b3","Pintura-b4") + wa(
   "10-06-a-las-23.29.39_df26eac7","10-06-a-las-23.29.39_85c70b52","10-06-a-las-23.29.38_731b7829","10-03-a-las-22.17.06_2edc4952",
   "10-06-a-las-23.29.39_afc2d3b6","10-03-a-las-22.17.07_5f74c935","10-06-a-las-23.29.40_7d889255","10-06-a-las-23.29.39_60ca64b1",
   "10-06-a-las-23.29.40_d723a25e","10-06-a-las-23.29.38_894579c1","10-03-a-las-22.17.07_817cc0ef","10-06-a-las-23.29.39_31d12008"),
 "revestimiento-y-enchape": cap("10-09","120727954","120904166","120840918","120926567"),
 "vidrieria": cap("10-09","123356868","123505585") + wa("10-03-a-las-22.17.07_d5a5192c","10-03-a-las-22.17.07_f0aa98c0",
   "10-06-a-las-23.29.42_82c5d3bd","10-06-a-las-23.29.41_3f20ea3a","10-06-a-las-23.29.42_48435347"),
 "carpinteria-y-ebanisteria": [f"{A}carpi{i}.jpg" for i in (2,1,3,4,5,6,7)],
 "electricidad": wa("10-16-a-las-22.40.52_759a0973","10-16-a-las-22.41.25_ffddd495","10-16-a-las-22.40.36_f6efe373"),
 "gasfiteria": ["2024/09/3333.jpg"],
 "aire-acondicionado": wa(*("10-12-a-las-"+n for n in """18.36.45_94472cba 18.36.45_c89dfeb1 18.36.46_67a159fd 18.36.48_d0edcebb
   18.36.46_6ca20042 18.38.57_60e0575f 18.36.51_b5ae6a35 18.36.51_331987c9 18.36.46_9fab61fd 18.36.47_5dffa4dd 18.36.46_913fc555
   18.36.47_7aec3681 18.36.47_0f52749d 18.36.50_53ca833f 18.36.48_4b89a128 18.36.49_d52db010 18.36.51_2ac266c9 18.36.46_bc3e1ff8
   18.36.50_0a4b121f 18.36.47_344ad556 18.36.49_27755915 18.39.29_2ffd8473 18.36.49_ebbfe23d 18.36.47_6b8622a9 18.36.50_bf16f87c
   18.37.20_deea52ab 18.36.45_8343e6ce 18.36.50_68f192e6 18.36.49_df8c3cbf 18.37.54_f82d87e3 18.36.45_8a9efeff 18.36.49_f87a5273
   18.36.51_751ef644""".split())),
 "camaras-de-seguridad": [f"{A}cam{i}.jpg" for i in range(1,6)] + wa("10-06-a-las-23.29.40_b993a117"),
 "cerco-electrico": [A+"cerco1-1.png", A+"cerco2-1.png"],
 "sistema-estructurado": cap("10-09","121917275","121714532","121735754","121754232") + wa("10-06-a-las-23.01.01_79df803e","10-06-a-las-23.01.01_c1fa178e","10-06-a-las-23.01.01_bf99582a"),
 "planos": cap("10-09","113627043","114122225","114106348","114028697","114138469","114047274"),
}
EQUIPO = [("equipo1", A+"team2-topaz-denoise-enhance-faceai-sharpen.png", "Miguel Ángel Villavicencio Arapa", "Supervisor de obra"),
          ("equipo2", A+"team2-topaz-denoise-enhance-faceai-sharpen-scaled.jpg", "Diego Nevado Espinoza", "Jefe comercial")]
