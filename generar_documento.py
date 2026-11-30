"""Exporta el notebook ejecutado a un informe Word con tablas y gráficas."""

import re
from pathlib import Path

import nbformat
from bs4 import BeautifulSoup
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


ROOT = Path(__file__).resolve().parent
NOTEBOOK = ROOT / "notebooks" / "Problema_Parqueadero_Supercentro.ipynb"
DESTINO = ROOT / "Pineda_Jose_problemaParqueadero.docx"
VIDEO_URL = "https://drive.google.com/file/d/1MDPHUXlAoEmtPZNl5Gt6Jkhkb99xIElz/view?usp=sharing"
REPOSITORIO_URL = "https://github.com/jdcpa1978-IUD/PARQUEADERO-SUPERCENTRO"
GRAFICAS = [
    "01_calentamiento.png",
    "02_media_acumulada.png",
    "03_usuarios_por_tipo.png",
    "04_mejora_tres_cuatro.png",
    "05_verificacion_teorica.png",
    "06_antes_despues.png",
]


def texto_limpio(texto):
    texto = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", texto)
    texto = texto.replace("**", "").replace("`", "")
    for anterior, nuevo in {
        r"\lambda": "λ",
        r"\rho": "ρ",
        r"\mu": "μ",
        r"\sum": "Σ",
        r"\leq": "≤",
        r"\geq": "≥",
        r"\%": "%",
        r"\,": " ",
        r"\cdot": "·",
    }.items():
        texto = texto.replace(anterior, nuevo)
    return texto.replace("$", "").replace("{", "").replace("}", "")


def agregar_markdown(documento, contenido):
    for bloque in re.split(r"\n\s*\n", contenido.strip()):
        bloque = bloque.strip()
        if not bloque:
            continue
        encabezado = re.match(r"^(#{1,4})\s+(.+)$", bloque)
        if encabezado:
            documento.add_heading(texto_limpio(encabezado.group(2)), level=min(len(encabezado.group(1)), 4))
        else:
            documento.add_paragraph(texto_limpio(bloque.replace("\n", " ")))


def agregar_tabla(documento, html):
    tabla_html = BeautifulSoup(html, "html.parser").find("table")
    if tabla_html is None:
        raise ValueError("El resultado HTML no contiene una tabla.")
    filas = tabla_html.find_all("tr")
    datos = [
        [celda.get_text(" ", strip=True) for celda in fila.find_all(["th", "td"], recursive=False)]
        for fila in filas
    ]
    datos = [fila for fila in datos if fila]
    columnas = max(len(fila) for fila in datos)
    tabla = documento.add_table(rows=len(datos), cols=columnas)
    tabla.style = "Table Grid"
    for i, fila in enumerate(datos):
        for j, valor in enumerate(fila):
            tabla.cell(i, j).text = valor
    for fila in tabla.rows:
        for celda in fila.cells:
            for parrafo in celda.paragraphs:
                for run in parrafo.runs:
                    run.font.size = Pt(8)
    documento.add_paragraph()


def agregar_portada(documento):
    elementos = [
        ("Actividad didáctica 2-M4", 18, True, 70),
        ("Solución de un problema de parqueaderos", 16, True, 12),
        ("José del Carmen Pineda Alarcón", 14, False, 60),
        ("Simulación PREICA2602B020045", 14, False, 25),
        ("Docente: Julian Andres Loaiza Lopez", 14, False, 25),
        ("Ingenieria de Software y Datos\nIUD de Antioquia", 14, False, 60),
    ]
    for texto, tamano, negrita, espacio in elementos:
        parrafo = documento.add_paragraph()
        parrafo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        parrafo.paragraph_format.space_before = Pt(espacio)
        run = parrafo.add_run(texto)
        run.bold = negrita
        run.font.size = Pt(tamano)
    documento.add_page_break()


def agregar_enlace(documento, titulo, url):
    documento.add_heading(titulo, level=2)
    parrafo = documento.add_paragraph()
    enlace = OxmlElement("w:hyperlink")
    relacion = documento.part.relate_to(url, RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    enlace.set(qn("r:id"), relacion)
    run = OxmlElement("w:r")
    propiedades = OxmlElement("w:rPr")
    estilo = OxmlElement("w:rStyle")
    estilo.set(qn("w:val"), "Hyperlink")
    propiedades.append(estilo)
    run.append(propiedades)
    texto = OxmlElement("w:t")
    texto.text = url
    run.append(texto)
    enlace.append(run)
    parrafo._p.append(enlace)


def main():
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    celdas = [c for c in notebook.cells if c.cell_type == "code"]
    if any(c.execution_count is None or not c.outputs for c in celdas):
        raise ValueError("Ejecute todas las celdas antes de exportar el informe.")
    if any(o.output_type == "error" for c in celdas for o in c.outputs):
        raise ValueError("El notebook contiene errores de ejecución.")

    documento = Document()
    estilo = documento.styles["Normal"]
    estilo.font.name = "Calibri"
    estilo.font.size = Pt(10)
    agregar_portada(documento)
    imagenes = iter(GRAFICAS)
    cantidad_imagenes = 0
    for celda in notebook.cells:
        if celda.cell_type == "markdown":
            agregar_markdown(documento, celda.source)
            continue
        if celda.cell_type != "code":
            continue
        for salida in celda.outputs:
            if salida.output_type == "stream" and salida.name == "stdout":
                texto = salida.text.strip()
                if texto and not texto.startswith("Se guardaron las seis gráficas"):
                    documento.add_paragraph(texto_limpio(texto))
            if salida.output_type not in ("display_data", "execute_result"):
                continue
            datos = salida.data
            if "image/png" in datos:
                nombre = next(imagenes, None)
                if nombre is None:
                    raise ValueError("Hay más gráficas en el notebook que en la lista de exportación.")
                imagen = ROOT / "resultados" / nombre
                if not imagen.is_file():
                    raise FileNotFoundError(f"Falta la gráfica: {imagen}")
                documento.add_picture(str(imagen), width=Inches(6.2))
                cantidad_imagenes += 1
            elif "text/html" in datos and "<table" in datos["text/html"]:
                agregar_tabla(documento, datos["text/html"])
            elif "text/markdown" in datos:
                agregar_markdown(documento, datos["text/markdown"])
    if cantidad_imagenes != len(GRAFICAS):
        raise ValueError(f"Se esperaban {len(GRAFICAS)} gráficas y se encontraron {cantidad_imagenes}.")
    agregar_enlace(documento, "Video de sustentación", VIDEO_URL)
    agregar_enlace(documento, "Repositorio de GitHub", REPOSITORIO_URL)
    documento.save(DESTINO)
    print(f"Informe generado: {DESTINO} ({cantidad_imagenes} gráficas)")


if __name__ == "__main__":
    main()
