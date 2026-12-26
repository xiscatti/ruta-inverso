# Ruta InVerso: puesta en marcha

- `docs/`: el juego. Es lo único que se publica (GitHub Pages puede servir esta carpeta directamente).
- `servidor/Codigo.gs`: el servidor, que se pega en Apps Script.
- `fuente/`: los textos de las lecciones y los programas que las arman. Los criterios están en `fuente/CRITERIOS.md`.

## 1. Planilla y servidor (unos 10 minutos)
1. Creá una planilla nueva en Google Sheets y llamala "Ruta InVerso".
2. Entrá en **Extensiones > Apps Script**, borrá lo que haya y pegá todo `servidor/Codigo.gs`. Guardá.
3. En **Configuración del proyecto**, verificá la zona horaria (Buenos Aires).
4. Elegí la función `instalar` y tocá **Ejecutar**. Google te pide autorizar el acceso a tus planillas: es tu propio código.
5. En la hoja **Grupos**, cambiá `CLASE1` y "Mi clase" por el código y el nombre de tu grupo. Una fila por grupo; cada uno tiene su propio ranking.
6. **Implementar > Nueva implementación > Aplicación web**. Ejecutar como: **yo**. Quién tiene acceso: **cualquier persona**.
7. Copiá la dirección que termina en `/exec`. Si la abrís en el navegador, tiene que responder `"ok":true`.

## 2. Publicar el juego
1. En `docs/config.js`, pegá esa dirección entre las comillas de `api` y subí el cambio.
2. Elegí dónde se sirve la carpeta `docs/`:
   - **GitHub Pages:** Settings > Pages > Deploy from a branch > `main` / `docs`. Con la cuenta gratuita, el repositorio tiene que ser público. Con GitHub Pro puede seguir privado, aunque la página queda pública igual.
   - **Otro alojamiento** conectado a este repositorio privado, con `docs` como carpeta de salida.

## 3. Mandarlo por WhatsApp
Con el código en el enlace, los chicos no tienen que escribirlo:
`https://xiscatti.github.io/ruta-inverso/?grupo=CLASE1`

## Panel de maestros
`https://xiscatti.github.io/ruta-inverso/maestros.html?grupo=CLASE1`

1. En la planilla: menú **Ruta InVerso > Claves de maestros**. Crea una clave por grupo en la hoja *Grupos* y la muestra.
2. Pasá el enlace y la clave solo a los maestros de ese grupo. Cada clave abre únicamente su grupo, y solo para mirar.
3. **Cambiar una clave:** borrá la celda y repetí el paso 1. La anterior deja de servir.

Para verlo con datos inventados, usá `fuente/ejemplo-maestros.js` en lugar de `config.js`. No lo subas a `docs/`.

## Uso diario
- **Ver cómo van:** en la planilla, menú **Ruta InVerso > Actualizar resumen**. Se completan las hojas *Resumen* y *Preguntas dificiles*.
- **Alguien olvidó el PIN:** en *Alumnos*, borrá su celda `clave`. El próximo PIN que escriba queda como nuevo.
- **Sacar a alguien:** borrá su fila en *Alumnos*.
- **Cambiaste el código del servidor:** Implementar > Gestionar implementaciones > Editar > Nueva versión. Así se mantiene la misma dirección.
- **Corregir una lección:** editá `fuente/2027t1/lNN.txt`, ejecutá `python3 fuente/armar.py` y volvé a subir el archivo de `docs/2027t1/`.

## Cada trimestre nuevo (dos pasos, sin tocar los celulares)
1. **Sitio:** subí la carpeta nueva (`docs/2027t2/`) y reemplazá `trimestres.json`. Se puede hacer con días de anticipación: queda con candado hasta su fecha.
2. **Planilla:** menú **Ruta InVerso > Agregar trimestre**. Calcula solo el nombre y la fecha.

Los chicos siguen con el mismo enlace, ícono, apodo y PIN. Conservan racha y estrellas, y el ranking arranca de cero. El trimestre anterior queda disponible y su resumen, archivado en la planilla.

## Publicar una mejora del juego
1. Subí los archivos cambiados de `docs/`.
2. Subí en uno el número `VER` de `index.html` y `v` de `version.json`. En `novedades` podés escribir un aviso corto.

La app se actualiza sola la próxima vez que se abre, nunca en medio de una posta.

**Para no romper nada:** no cambies los nombres de los datos guardados (`days`, `token`, `stars`...) ni el orden de las columnas de la planilla. Lo nuevo se agrega al final.
