# Fundamentos de programación orientada a eventos

Curso con 59 videos interactivos en nueve clases: Java, Git, programación
orientada a objetos, interfaces gráficas con Swing y MVC.

Publicado en https://cardel.github.io/orientadoeventos/

## Autores

Joshua Triana, Carlos Delgado y Diana Margarita Díaz.

## Cómo se edita

Las páginas HTML de la raíz se generan. El contenido está en estos archivos:

| Qué se cambia | Archivo |
|---|---|
| Tema, objetivos, títulos y notas de los videos, y enlaces de cada clase | `datos/clases.json` |
| Estructura de la portada, las clases y el contacto | `plantillas/` |
| Enunciado del ejercicio de cada clase | `datos/clases.json`, campo `ejercicio` |
| Código base de los ejercicios | `ejercicios/claseN/` |
| Programa académico en PDF | `documentos/programa-academico.pdf` |
| Preguntas de un video | `resources/h5p/claseN/claseN.M/content/content.json` |

Las actividades comparten las librerías de `resources/h5p/librerias/`. Al agregar
una actividad nueva se copian solo su `h5p.json` y su carpeta `content/`, y a
`librerias/` va únicamente la librería que falte.

Versiones en uso: h5p-standalone 3.8.2, H5P.InteractiveVideo 1.27.9 y
H5P.Video 1.6.81. Esta última viene de la rama `release` de `h5p/h5p-video`,
porque la 1.6.66 que trae el paquete descargable deja en negro los videos de
YouTube.

El generador empaqueta cada `ejercicios/claseN/` en un `.zip` para descargar.

Después de editar los datos, las plantillas o el código base:

```bash
python3 herramientas/generar.py
python3 -m http.server 8000
```

El sitio queda en http://localhost:8000. Al subir a `main`, GitHub Actions lo
publica.

## Componentes

- [h5p-standalone](https://github.com/tunapanda/h5p-standalone) muestra las actividades H5P.
- Plantilla Mentor, de [BootstrapMade](https://bootstrapmade.com/).
