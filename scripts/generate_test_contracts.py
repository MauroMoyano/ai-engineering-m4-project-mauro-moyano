"""
Generador de imagenes de contratos de prueba para el pipeline LegalMove.

Genera 2 pares de contratos (original + enmienda) en formato PNG usando Pillow.

Par 1 (cambios simples): Contrato de servicios profesionales.
    Enmienda: cambia monto mensual y fecha de vencimiento.

Par 2 (cambios complejos): Contrato de confidencialidad (NDA).
    Enmienda: agrega clausula nueva, modifica alcance territorial y elimina restriccion.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "data" / "test_contracts"

# Dimensiones A4 a 200 DPI — mayor resolucion para que GPT-4o Vision lea correctamente
DPI = 200
WIDTH_PX = int(8.27 * DPI)   # 1654 px
HEIGHT_PX = int(11.69 * DPI)  # 2338 px
MARGIN = int(0.98 * DPI)      # ~196 px
TEXT_WIDTH = WIDTH_PX - 2 * MARGIN

# Fuentes TrueType del sistema Windows para texto legible
_FONT_CANDIDATES = [
    "C:/Windows/Fonts/arial.ttf",
    "C:/Windows/Fonts/calibri.ttf",
    "C:/Windows/Fonts/times.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",  # Linux fallback
    "/System/Library/Fonts/Helvetica.ttc",               # macOS fallback
]


def _load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Carga la primera fuente TrueType disponible en el sistema."""
    for path in _FONT_CANDIDATES:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def generate_contract_image(
    title: str,
    subtitle: str,
    sections: list[tuple[str, str]],
    output_path: Path,
) -> None:
    """Genera una imagen PNG de un contrato a partir de su contenido textual."""
    img = Image.new("RGB", (WIDTH_PX, HEIGHT_PX), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    # Borde exterior
    draw.rectangle([8, 8, WIDTH_PX - 8, HEIGHT_PX - 8], outline=(180, 180, 180), width=1)

    y = MARGIN

    def line_height(size: int, spacing: float = 1.5) -> int:
        return int(size * spacing)

    def draw_wrapped(text: str, size: int = 14, bold: bool = False, center: bool = False,
                     color: tuple = (30, 30, 30)) -> None:
        nonlocal y
        font = _load_font(size)
        # Calcular ancho de caracter promedio usando bbox
        try:
            avg_char_w = font.getbbox("M")[2]
        except AttributeError:
            avg_char_w = size * 0.6
        chars_per_line = max(1, int(TEXT_WIDTH / max(1, avg_char_w)))

        words = text.split()
        lines: list[str] = []
        current = ""
        for word in words:
            candidate = (current + " " + word).strip()
            if len(candidate) <= chars_per_line:
                current = candidate
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)

        lh = line_height(size)
        for line in lines:
            if y + lh > HEIGHT_PX - MARGIN:
                return
            if center:
                try:
                    tw = font.getbbox(line)[2]
                except AttributeError:
                    tw = len(line) * avg_char_w
                x = max(MARGIN, (WIDTH_PX - tw) // 2)
            else:
                x = MARGIN
            draw.text((x, y), line, fill=color, font=font)
            y += lh

    # Titulo
    draw_wrapped(title, size=16, bold=True, center=True, color=(15, 15, 60))
    y += 6
    draw_wrapped(subtitle, size=12, center=True, color=(90, 90, 90))
    y += 14

    # Linea separadora
    draw.line([(MARGIN, y), (WIDTH_PX - MARGIN, y)], fill=(180, 180, 180), width=2)
    y += 16

    # Secciones
    for heading, content in sections:
        if y > HEIGHT_PX - MARGIN - 60:
            break
        y += 10
        draw_wrapped(heading, size=13, bold=True, color=(15, 15, 60))
        y += 6
        for para in content.split("\n"):
            para = para.strip()
            if para and y < HEIGHT_PX - MARGIN - 30:
                draw_wrapped(para, size=11, color=(40, 40, 40))
        y += 8

    output_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(output_path, "PNG", dpi=(DPI, DPI))
    print(f"  Generado: {output_path.name}")


# ─────────────────────────────────────────────
# PAR 1: Contrato de Servicios Profesionales
# ─────────────────────────────────────────────

PAIR1_ORIGINAL_SECTIONS: list[tuple[str, str]] = [
    (
        "ENCABEZADO",
        "CONTRATO DE SERVICIOS PROFESIONALES\n"
        "Celebrado en Buenos Aires, Argentina, el 15 de enero de 2024.\n\n"
        "PARTES CONTRATANTES:\n"
        "CONTRATANTE: TechCorp S.A., domicilio en Av. Corrientes 1234, CABA.\n"
        "PRESTADOR: Juan Perez Consulting, domicilio en Av. Santa Fe 5678, CABA.",
    ),
    (
        "CLAUSULA 1 - OBJETO DEL CONTRATO",
        "El PRESTADOR se compromete a brindar servicios de consultoria en tecnologia de la "
        "informacion y desarrollo de software a la medida para el CONTRATANTE, incluyendo "
        "analisis de requerimientos, diseno de arquitectura, desarrollo de aplicaciones web "
        "y moviles, testing y documentacion tecnica.",
    ),
    (
        "CLAUSULA 2 - PLAZO DE VIGENCIA",
        "El presente contrato tendra una vigencia de doce (12) meses contados a partir de "
        "la fecha de su suscripcion, es decir, desde el 15 de enero de 2024 hasta el "
        "15 de enero de 2025. Las partes podran acordar la renovacion con un preaviso "
        "minimo de treinta (30) dias antes de su vencimiento.",
    ),
    (
        "CLAUSULA 3 - HONORARIOS Y FORMA DE PAGO",
        "El CONTRATANTE abonara al PRESTADOR la suma de PESOS CIENTO CINCUENTA MIL "
        "($150.000) mensuales, pagaderos dentro de los primeros cinco (5) dias habiles "
        "de cada mes mediante transferencia bancaria a la cuenta indicada por el PRESTADOR. "
        "Los honorarios podran ser revisados trimestralmente de comun acuerdo.",
    ),
    (
        "CLAUSULA 4 - CONFIDENCIALIDAD",
        "El PRESTADOR se compromete a mantener absoluta reserva respecto de toda la "
        "informacion, datos, procesos y documentacion a la que tenga acceso en virtud "
        "del presente contrato. Esta obligacion subsistira por dos (2) anos contados "
        "desde la finalizacion del contrato.",
    ),
    (
        "CLAUSULA 5 - RESCISION",
        "Cualquiera de las partes podra rescindir el contrato mediante notificacion "
        "fehaciente con un preaviso de treinta (30) dias. En caso de rescision por "
        "causa imputable al PRESTADOR, el CONTRATANTE tendra derecho a retener los "
        "honorarios del ultimo mes como indemnizacion.",
    ),
    (
        "CLAUSULA 6 - JURISDICCION",
        "Para cualquier controversia, las partes se someten a la jurisdiccion de los "
        "Tribunales Ordinarios de la Ciudad Autonoma de Buenos Aires, renunciando "
        "expresamente a cualquier otro fuero que pudiere corresponderles.",
    ),
    (
        "FIRMAS",
        "En prueba de conformidad, las partes firman el presente contrato en Buenos Aires.\n\n"
        "___________________________          ___________________________\n"
        "TechCorp S.A.                        Juan Perez Consulting\n"
        "CONTRATANTE                          PRESTADOR",
    ),
]

PAIR1_AMENDMENT_SECTIONS: list[tuple[str, str]] = [
    (
        "ENCABEZADO",
        "ADENDA N 1 AL CONTRATO DE SERVICIOS PROFESIONALES\n"
        "Celebrada en Buenos Aires, Argentina, el 15 de abril de 2024.\n\n"
        "CONTRATANTE: TechCorp S.A.\n"
        "PRESTADOR: Juan Perez Consulting\n\n"
        "Las partes acuerdan modificar las siguientes clausulas del contrato original "
        "suscripto el 15 de enero de 2024:",
    ),
    (
        "MODIFICACION A CLAUSULA 2 - PLAZO DE VIGENCIA",
        "Se modifica la Clausula 2. La nueva vigencia sera de dieciocho (18) meses "
        "contados desde el 15 de enero de 2024, es decir, hasta el 15 de julio de 2025.\n\n"
        "TEXTO ANTERIOR: '...hasta el 15 de enero de 2025.'\n"
        "TEXTO NUEVO: '...hasta el 15 de julio de 2025.'",
    ),
    (
        "MODIFICACION A CLAUSULA 3 - HONORARIOS Y FORMA DE PAGO",
        "Se modifica la Clausula 3. Los nuevos honorarios seran de PESOS DOSCIENTOS "
        "VEINTE MIL ($220.000) mensuales, pagaderos en las mismas condiciones establecidas "
        "en el contrato original.\n\n"
        "TEXTO ANTERIOR: '...suma de PESOS CIENTO CINCUENTA MIL ($150.000) mensuales...'\n"
        "TEXTO NUEVO: '...suma de PESOS DOSCIENTOS VEINTE MIL ($220.000) mensuales...'",
    ),
    (
        "RATIFICACION",
        "Todas las demas clausulas del contrato original suscripto el 15 de enero de 2024 "
        "permanecen vigentes y sin modificaciones.",
    ),
    (
        "FIRMAS",
        "___________________________          ___________________________\n"
        "TechCorp S.A.                        Juan Perez Consulting\n"
        "CONTRATANTE                          PRESTADOR",
    ),
]


# ─────────────────────────────────────────────
# PAR 2: Acuerdo de Confidencialidad (NDA)
# ─────────────────────────────────────────────

PAIR2_ORIGINAL_SECTIONS: list[tuple[str, str]] = [
    (
        "ENCABEZADO",
        "ACUERDO DE CONFIDENCIALIDAD Y NO DIVULGACION (NDA)\n"
        "Celebrado en Buenos Aires, Argentina, el 1 de marzo de 2024.\n\n"
        "PARTE DIVULGANTE: InnovateSoft S.R.L., domicilio en Thames 1800, CABA.\n"
        "PARTE RECEPTORA: Desarrollo Digital S.A., domicilio en Palermo 456, CABA.",
    ),
    (
        "CLAUSULA 1 - DEFINICION DE INFORMACION CONFIDENCIAL",
        "Se considera 'Informacion Confidencial' toda informacion tecnica, comercial, "
        "financiera, estrategica o de cualquier otra indole que la PARTE DIVULGANTE comparta "
        "con la PARTE RECEPTORA, ya sea en forma oral, escrita, digital o por cualquier otro "
        "medio, identificada como confidencial en el momento de su divulgacion.",
    ),
    (
        "CLAUSULA 2 - OBLIGACIONES DE CONFIDENCIALIDAD",
        "La PARTE RECEPTORA se compromete a: (a) mantener estricta confidencialidad sobre "
        "la Informacion Confidencial; (b) no divulgar, reproducir ni utilizar la Informacion "
        "para fines distintos; (c) implementar medidas de seguridad razonables; (d) notificar "
        "de inmediato ante cualquier divulgacion no autorizada.",
    ),
    (
        "CLAUSULA 3 - ALCANCE TERRITORIAL",
        "Las obligaciones del presente Acuerdo son de aplicacion en el territorio de la "
        "Republica Argentina. Cualquier uso en jurisdicciones extranjeras debera ser "
        "expresamente autorizado por escrito por la PARTE DIVULGANTE.",
    ),
    (
        "CLAUSULA 4 - RESTRICCIONES DE USO",
        "La PARTE RECEPTORA no podra: (a) utilizar la Informacion para desarrollar productos "
        "competitivos; (b) sublicenciar o ceder derechos sobre la Informacion; (c) realizar "
        "ingenieria inversa sobre software comprendido en la Informacion; (d) utilizar la "
        "Informacion con fines academicos o de investigacion sin autorizacion expresa.",
    ),
    (
        "CLAUSULA 5 - PLAZO",
        "El presente Acuerdo tendra una vigencia de tres (3) anos contados desde su "
        "suscripcion. Las obligaciones de confidencialidad subsistiran por dos (2) anos "
        "adicionales una vez concluida la vigencia del Acuerdo.",
    ),
    (
        "CLAUSULA 6 - EXCEPCIONES",
        "Las obligaciones no aplicaran a informacion que: (a) sea de dominio publico sin "
        "culpa de la PARTE RECEPTORA; (b) haya sido conocida con anterioridad; (c) sea "
        "recibida de un tercero sin obligacion de confidencialidad; (d) deba ser divulgada "
        "por mandato legal o judicial.",
    ),
    (
        "CLAUSULA 7 - JURISDICCION",
        "Las partes se someten a la jurisdiccion de los Tribunales Ordinarios de la "
        "Ciudad Autonoma de Buenos Aires para la resolucion de cualquier controversia.",
    ),
    (
        "FIRMAS",
        "___________________________          ___________________________\n"
        "InnovateSoft S.R.L.                  Desarrollo Digital S.A.\n"
        "PARTE DIVULGANTE                     PARTE RECEPTORA",
    ),
]

PAIR2_AMENDMENT_SECTIONS: list[tuple[str, str]] = [
    (
        "ENCABEZADO",
        "ADENDA N 1 AL ACUERDO DE CONFIDENCIALIDAD Y NO DIVULGACION\n"
        "Celebrada en Buenos Aires, Argentina, el 1 de julio de 2024.\n\n"
        "PARTE DIVULGANTE: InnovateSoft S.R.L.\n"
        "PARTE RECEPTORA: Desarrollo Digital S.A.\n\n"
        "Ambas partes acuerdan modificar el Acuerdo de Confidencialidad del 1 de marzo de 2024:",
    ),
    (
        "MODIFICACION A CLAUSULA 3 - ALCANCE TERRITORIAL",
        "Se modifica la Clausula 3 para ampliar el alcance territorial. Las obligaciones son "
        "de aplicacion en el territorio de la Republica Argentina y en todos los paises "
        "miembros del MERCOSUR (Brasil, Paraguay, Uruguay y Bolivia). Cualquier uso fuera "
        "del MERCOSUR requerira autorizacion previa por escrito.\n\n"
        "TEXTO ANTERIOR: '...en el territorio de la Republica Argentina.'\n"
        "TEXTO NUEVO: '...en la Republica Argentina y en los paises miembros del MERCOSUR.'",
    ),
    (
        "ELIMINACION DE CLAUSULA 4 INCISO (d)",
        "Se elimina el inciso (d) de la Clausula 4.\n"
        "TEXTO ELIMINADO: '(d) utilizar la Informacion con fines academicos o de investigacion "
        "sin autorizacion expresa.'\n\n"
        "Esta eliminacion permite el uso de la Informacion en proyectos de investigacion "
        "y desarrollo conjunto previamente acordados entre las partes.",
    ),
    (
        "NUEVA CLAUSULA 8 - PROPIEDAD INTELECTUAL DERIVADA",
        "Se incorpora la siguiente clausula nueva:\n\n"
        "Todo desarrollo, invencion, mejora o creacion intelectual que resulte del uso de "
        "la Informacion Confidencial por parte de la PARTE RECEPTORA en proyectos conjuntos "
        "acordados por escrito, sera de propiedad conjunta de ambas partes en partes iguales, "
        "salvo acuerdo expreso en contrario. La PARTE RECEPTORA debera notificar a la PARTE "
        "DIVULGANTE dentro de los treinta (30) dias de generado cualquier desarrollo derivado, "
        "bajo apercibimiento de ceder la totalidad de los derechos a la PARTE DIVULGANTE.",
    ),
    (
        "RATIFICACION",
        "Todas las demas clausulas del Acuerdo original suscripto el 1 de marzo de 2024 "
        "permanecen vigentes y sin modificaciones.",
    ),
    (
        "FIRMAS",
        "___________________________          ___________________________\n"
        "InnovateSoft S.R.L.                  Desarrollo Digital S.A.\n"
        "PARTE DIVULGANTE                     PARTE RECEPTORA",
    ),
]


def main() -> None:
    """Genera los 4 contratos de prueba en formato PNG."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Generando contratos en: {OUTPUT_DIR}\n")

    print("PAR 1: Contrato de Servicios Profesionales")
    generate_contract_image(
        title="CONTRATO DE SERVICIOS PROFESIONALES",
        subtitle="TechCorp S.A. y Juan Perez Consulting | Enero 2024",
        sections=PAIR1_ORIGINAL_SECTIONS,
        output_path=OUTPUT_DIR / "pair1_original.png",
    )
    generate_contract_image(
        title="ADENDA N1 - CONTRATO DE SERVICIOS PROFESIONALES",
        subtitle="TechCorp S.A. y Juan Perez Consulting | Abril 2024",
        sections=PAIR1_AMENDMENT_SECTIONS,
        output_path=OUTPUT_DIR / "pair1_amendment.png",
    )

    print("\nPAR 2: Acuerdo de Confidencialidad (NDA)")
    generate_contract_image(
        title="ACUERDO DE CONFIDENCIALIDAD Y NO DIVULGACION (NDA)",
        subtitle="InnovateSoft S.R.L. y Desarrollo Digital S.A. | Marzo 2024",
        sections=PAIR2_ORIGINAL_SECTIONS,
        output_path=OUTPUT_DIR / "pair2_original.png",
    )
    generate_contract_image(
        title="ADENDA N1 - ACUERDO DE CONFIDENCIALIDAD",
        subtitle="InnovateSoft S.R.L. y Desarrollo Digital S.A. | Julio 2024",
        sections=PAIR2_AMENDMENT_SECTIONS,
        output_path=OUTPUT_DIR / "pair2_amendment.png",
    )

    print("\nContratos generados exitosamente.")


if __name__ == "__main__":
    main()
