#!/usr/bin/env python3
"""Genera las páginas del sitio a partir de datos/clases.json y plantillas/.

Uso: python3 herramientas/generar.py
"""
import json
import re
import zipfile
from html import escape
from pathlib import Path
from string import Template

RAIZ = Path(__file__).resolve().parent.parent
CLASES = json.loads((RAIZ / "datos/clases.json").read_text(encoding="utf-8"))
CURSO = "Fundamentos de programación orientada a eventos"


def plantilla(nombre):
    return Template((RAIZ / "plantillas" / nombre).read_text(encoding="utf-8"))


def menu(actual):
    def enlace(archivo, texto):
        marca = ' class="active" aria-current="page"' if archivo == actual else ""
        return f'<li><a href="{archivo}"{marca}>{escape(texto)}</a></li>'

    clases = "\n".join(
        " " * 16 + enlace(f"clase{n}.html", f"{n}. {c['tema']}")
        for n, c in enumerate(CLASES, 1)
    )
    return f"""            {enlace("index.html", "Inicio")}
            <li class="dropdown">
              <a href="index.html#clases"><span>Clases</span><i class="bi bi-chevron-down toggle-dropdown"></i></a>
              <ul>
{clases}
              </ul>
            </li>
            {enlace("contact.html", "Contacto")}"""


def escribir(archivo, titulo, descripcion, contenido, clase_body, cabeza="", guiones=""):
    pagina = plantilla("base.html").substitute(
        titulo=escape(titulo),
        descripcion=escape(descripcion),
        contenido=contenido.rstrip("\n"),
        clase_body=clase_body,
        menu=menu(archivo),
        cabeza=cabeza,
        guiones=guiones,
    )
    (RAIZ / archivo).write_text(pagina, encoding="utf-8")


def tarjeta(n, clase):
    return f"""            <div class="col-lg-4 col-md-6">
              <a class="tarjeta-clase" href="clase{n}.html">
                <span class="numero">Clase {n}</span>
                <h3>{escape(clase["tema"])}</h3>
                <p>{escape(clase["intro"])}</p>
                <span class="cantidad"><i class="bi bi-play-circle"></i> {len(clase["videos"])} videos</span>
              </a>
            </div>"""


def texto(cadena):
    """Escapa el texto y pasa a <code> lo que va entre comillas invertidas."""
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", escape(cadena, quote=False))


def empaquetar(n):
    """Crea el .zip con el código base de la clase, si lo tiene."""
    carpeta = RAIZ / f"ejercicios/clase{n}"
    if not carpeta.is_dir():
        return None
    destino = RAIZ / f"ejercicios/clase{n}.zip"
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as paquete:
        for archivo in sorted(carpeta.rglob("*.java")):
            # Fecha fija: el .zip solo cambia si cambia el código.
            ficha = zipfile.ZipInfo(f"clase{n}/{archivo.relative_to(carpeta).as_posix()}", (2026, 1, 1, 0, 0, 0))
            ficha.compress_type = zipfile.ZIP_DEFLATED
            ficha.external_attr = 0o644 << 16
            paquete.writestr(ficha, archivo.read_bytes())
    return f"ejercicios/clase{n}.zip"


def seccion_ejercicio(n, e):
    pasos = "\n".join(f"                <li>{texto(p)}</li>" for p in e["pasos"])
    if "salida" in e:
        prueba = f'<h4>Resultado esperado</h4>\n              <pre tabindex="0"><code>{escape(e["salida"])}</code></pre>'
    else:
        prueba = f'<h4>Cómo comprobarlo</h4>\n              <p>{texto(e["comprobar"])}</p>'
    paquete = empaquetar(n)
    descarga = (
        f'<a class="descarga-codigo" href="{paquete}" download><i class="bi bi-download"></i> Descargar código base</a>'
        if paquete
        else ""
    )
    return plantilla("ejercicio.html").substitute(
        titulo=escape(e["titulo"]),
        enunciado=texto(e["enunciado"]),
        pasos=pasos,
        prueba=prueba,
        reto=texto(e["reto"]),
        descarga=descarga,
    )


def pagina_clase(n, clase):
    if clase["imagen"]:
        figura = f'<img src="{clase["imagen"]}" class="img-fluid" alt="" />'
    else:
        figura = f'<div class="icono-clase"><i class="bi {clase["icono"]}"></i></div>'

    pestanas, paneles = [], []
    for v, titulo in enumerate(clase["videos"], 1):
        activa = v == 1
        nota = clase.get("notas", {}).get(str(v))
        pie = f'<p class="nota-video"><i class="bi bi-info-circle"></i> {escape(nota)}</p>' if nota else ""
        pestanas.append(
            f'                <button class="nav-link{" active" if activa else ""}" id="tab-{v}" type="button" role="tab"'
            f' data-bs-toggle="pill" data-bs-target="#content-{v}" data-video="{v}"'
            f' aria-controls="content-{v}" aria-selected="{str(activa).lower()}">{v}. {escape(titulo)}</button>'
        )
        paneles.append(
            f'                <div class="tab-pane fade{" show active" if activa else ""}" id="content-{v}"'
            f' role="tabpanel" aria-labelledby="tab-{v}"><div id="h5p-container-{v}"></div>{pie}</div>'
        )

    apoyo = "\n".join(
        f"""            <div class="col-xl-4 col-md-6">
              <div class="icon-box d-flex flex-column justify-content-center align-items-center">
                <i class="bi {a["icono"]}"></i>
                <h3>{escape(a["titulo"])}</h3>
                <p>{escape(a["texto"])}</p>
                <a href="{escape(a["url"])}" target="_blank" rel="noopener">{escape(a["enlace"])}</a>
              </div>
            </div>"""
        for a in clase["apoyo"]
    )

    def paso(m, texto):
        if not 1 <= m <= len(CLASES):
            return "<span></span>"
        return f'<a href="clase{m}.html"><small>{texto}</small>{m}. {escape(CLASES[m - 1]["tema"])}</a>'

    contenido = plantilla("clase.html").substitute(
        numero=n,
        tema=escape(clase["tema"]),
        intro=escape(clase["intro"]),
        figura=figura,
        puntos="\n".join(
            f'                <li><i class="bi bi-check-circle"></i> <span>{escape(p)}</span></li>'
            for p in clase["puntos"]
        ),
        pestanas="\n".join(pestanas),
        paneles="\n".join(paneles),
        ejercicio=seccion_ejercicio(n, clase["ejercicio"]),
        apoyo=apoyo,
        anterior=paso(n - 1, "Clase anterior"),
        siguiente=paso(n + 1, "Clase siguiente"),
    )
    escribir(
        f"clase{n}.html",
        f"Clase {n}: {clase['tema']} | {CURSO}",
        clase["intro"],
        contenido,
        "clase-page",
        cabeza='    <link rel="stylesheet" href="dist/styles/h5p.css" />\n',
        guiones='    <script src="dist/main.bundle.js"></script>\n    <script src="js/clase.js"></script>\n',
    )


def main():
    tarjetas = "\n".join(tarjeta(n, c) for n, c in enumerate(CLASES, 1))
    escribir(
        "index.html",
        CURSO,
        "Curso con videos interactivos sobre Java, Git, interfaces gráficas y MVC.",
        plantilla("portada.html").substitute(tarjetas=tarjetas),
        "index-page",
    )
    escribir(
        "contact.html",
        f"Contacto | {CURSO}",
        "Datos de contacto del curso.",
        plantilla("contacto.html").substitute(),
        "contact-page",
    )
    for n, clase in enumerate(CLASES, 1):
        pagina_clase(n, clase)


if __name__ == "__main__":
    main()
