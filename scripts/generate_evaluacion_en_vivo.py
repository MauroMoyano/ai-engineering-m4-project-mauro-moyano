"""
Generador de imagenes de contratos para la evaluacion en vivo del M4.

Genera un par de contratos (original + adenda) con el nombre
evaluacion_en_vivo_original.png y evaluacion_en_vivo_amendment.png.

Par: Contrato de Licencia de Software entre DigitalHub S.A. y CloudOps S.R.L.
Adenda: modifica el alcance de licencias, agrega SLA y cambia el precio.
"""

import sys
from pathlib import Path

# Reutiliza la funcion de generacion del script principal
sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_test_contracts import generate_contract_image

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "data" / "test_contracts"

# ─────────────────────────────────────────────────────────────────
# CONTRATO ORIGINAL: Licencia de Software
# ─────────────────────────────────────────────────────────────────

ORIGINAL_SECTIONS: list[tuple[str, str]] = [
    (
        "ENCABEZADO",
        "CONTRATO DE LICENCIA DE SOFTWARE EMPRESARIAL\n"
        "Celebrado en Buenos Aires, Argentina, el 10 de enero de 2025.\n\n"
        "LICENCIANTE: DigitalHub S.A., CUIT 30-71234567-8, domicilio en "
        "Av. del Libertador 6250, CABA.\n"
        "LICENCIATARIO: CloudOps S.R.L., CUIT 30-98765432-1, domicilio en "
        "Reconquista 350, CABA.",
    ),
    (
        "CLAUSULA 1 - OBJETO",
        "El LICENCIANTE otorga al LICENCIATARIO una licencia de uso no exclusiva, "
        "intransferible e insublicenciable del software denominado 'DataFlow Pro v3.2', "
        "en adelante 'el Software'. La licencia comprende el uso del Software en modalidad "
        "SaaS unicamente para fines internos del LICENCIATARIO.",
    ),
    (
        "CLAUSULA 2 - ALCANCE DE LICENCIAS",
        "La presente licencia autoriza el acceso concurrente de hasta CINCO (5) usuarios "
        "activos dentro de la organizacion del LICENCIATARIO. Cada usuario debera contar "
        "con credenciales propias e intransferibles. El LICENCIATARIO se compromete a "
        "reportar de inmediato cualquier uso no autorizado detectado.",
    ),
    (
        "CLAUSULA 3 - PRECIO Y FORMA DE PAGO",
        "El LICENCIATARIO abonara al LICENCIANTE la suma de USD TRES MIL (USD 3.000) "
        "mensuales mas IVA, pagaderos dentro de los primeros diez (10) dias de cada mes "
        "mediante transferencia bancaria internacional. El precio incluye acceso a la "
        "plataforma, actualizaciones menores y soporte tecnico de nivel 1.",
    ),
    (
        "CLAUSULA 4 - NIVELES DE SERVICIO",
        "El LICENCIANTE garantiza una disponibilidad de la plataforma del NOVENTA Y OCHO "
        "POR CIENTO (98%) mensual. Ante interrupciones que superen las cuatro (4) horas "
        "continuas, el LICENCIATARIO podra solicitar un credito equivalente al monto "
        "diario proporcional del canon mensual.",
    ),
    (
        "CLAUSULA 5 - PROPIEDAD INTELECTUAL",
        "El Software y todos sus componentes, incluyendo codigo fuente, documentacion, "
        "interfaces y algoritmos, son y permanecen propiedad exclusiva del LICENCIANTE. "
        "La presente licencia no transfiere al LICENCIATARIO ningun derecho de propiedad "
        "intelectual sobre el Software.",
    ),
    (
        "CLAUSULA 6 - PLAZO",
        "El presente contrato tendra una vigencia de DOCE (12) meses contados a partir "
        "del 10 de enero de 2025, venciendo el 10 de enero de 2026. La renovacion sera "
        "automatica por periodos iguales salvo notificacion de rescision con sesenta (60) "
        "dias de anticipacion.",
    ),
    (
        "CLAUSULA 7 - JURISDICCION Y LEY APLICABLE",
        "Las partes se someten a la legislacion de la Republica Argentina y a la "
        "jurisdiccion de los Tribunales Ordinarios en lo Comercial de la Ciudad Autonoma "
        "de Buenos Aires para resolver cualquier controversia derivada del presente contrato.",
    ),
    (
        "FIRMAS",
        "En prueba de conformidad, ambas partes suscriben el presente en Buenos Aires.\n\n"
        "___________________________          ___________________________\n"
        "DigitalHub S.A.                      CloudOps S.R.L.\n"
        "LICENCIANTE                          LICENCIATARIO",
    ),
]

# ─────────────────────────────────────────────────────────────────
# ADENDA: Ampliacion de licencias, SLA mejorado y nuevo precio
# ─────────────────────────────────────────────────────────────────

AMENDMENT_SECTIONS: list[tuple[str, str]] = [
    (
        "ENCABEZADO",
        "ADENDA N 1 AL CONTRATO DE LICENCIA DE SOFTWARE EMPRESARIAL\n"
        "Celebrada en Buenos Aires, Argentina, el 1 de abril de 2025.\n\n"
        "LICENCIANTE: DigitalHub S.A.\n"
        "LICENCIATARIO: CloudOps S.R.L.\n\n"
        "Las partes acuerdan modificar el contrato original suscripto el "
        "10 de enero de 2025 en los terminos que se detallan a continuacion:",
    ),
    (
        "MODIFICACION A CLAUSULA 2 - ALCANCE DE LICENCIAS",
        "Se modifica la Clausula 2. La nueva licencia autoriza el acceso concurrente "
        "de hasta VEINTE (20) usuarios activos. Adicionalmente, se habilita el uso del "
        "Software en la filial de CloudOps S.R.L. en la ciudad de Rosario, Provincia de "
        "Santa Fe.\n\n"
        "TEXTO ANTERIOR: '...acceso concurrente de hasta CINCO (5) usuarios activos...'\n"
        "TEXTO NUEVO: '...acceso concurrente de hasta VEINTE (20) usuarios activos...'",
    ),
    (
        "MODIFICACION A CLAUSULA 3 - PRECIO Y FORMA DE PAGO",
        "Se modifica la Clausula 3. El nuevo canon mensual sera de USD OCHO MIL "
        "(USD 8.000) mas IVA, a partir del 1 de abril de 2025. El plazo de pago "
        "se reduce a los primeros CINCO (5) dias del mes.\n\n"
        "TEXTO ANTERIOR: '...USD TRES MIL (USD 3.000) mensuales...dentro de los "
        "primeros diez (10) dias...'\n"
        "TEXTO NUEVO: '...USD OCHO MIL (USD 8.000) mensuales...dentro de los "
        "primeros cinco (5) dias...'",
    ),
    (
        "MODIFICACION A CLAUSULA 4 - NIVELES DE SERVICIO (SLA)",
        "Se modifica la Clausula 4. El LICENCIANTE garantiza una disponibilidad del "
        "NOVENTA Y NUEVE COMA CINCO POR CIENTO (99,5%) mensual. Ante interrupciones "
        "que superen DOS (2) horas continuas, el credito aplicable sera el DOBLE del "
        "monto diario proporcional.\n\n"
        "TEXTO ANTERIOR: '...disponibilidad del 98%...superen las cuatro (4) horas...'\n"
        "TEXTO NUEVO: '...disponibilidad del 99,5%...superen las dos (2) horas...'",
    ),
    (
        "NUEVA CLAUSULA 8 - SOPORTE TECNICO PRIORITARIO",
        "Se incorpora la siguiente clausula nueva al contrato original:\n\n"
        "'El LICENCIANTE se compromete a brindar al LICENCIATARIO soporte tecnico de "
        "nivel 2 y nivel 3, con tiempo de respuesta maximo de DOS (2) horas para "
        "incidentes criticos y OCHO (8) horas para incidentes de severidad media, "
        "en horario de 7:00 a 22:00 hs de lunes a sabado. Se designara un Customer "
        "Success Manager dedicado para la cuenta de CloudOps S.R.L.'",
    ),
    (
        "RATIFICACION",
        "Todas las demas clausulas y condiciones del contrato original suscripto "
        "el 10 de enero de 2025 permanecen vigentes e inalteradas.",
    ),
    (
        "FIRMAS",
        "___________________________          ___________________________\n"
        "DigitalHub S.A.                      CloudOps S.R.L.\n"
        "LICENCIANTE                          LICENCIATARIO",
    ),
]


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Generando contratos en: {OUTPUT_DIR}\n")

    print("PAR EVALUACION EN VIVO: Licencia de Software Empresarial")
    generate_contract_image(
        title="CONTRATO DE LICENCIA DE SOFTWARE EMPRESARIAL",
        subtitle="DigitalHub S.A. y CloudOps S.R.L. | Enero 2025",
        sections=ORIGINAL_SECTIONS,
        output_path=OUTPUT_DIR / "evaluacion_en_vivo_original.png",
    )
    generate_contract_image(
        title="ADENDA N1 - LICENCIA DE SOFTWARE EMPRESARIAL",
        subtitle="DigitalHub S.A. y CloudOps S.R.L. | Abril 2025",
        sections=AMENDMENT_SECTIONS,
        output_path=OUTPUT_DIR / "evaluacion_en_vivo_amendment.png",
    )

    print("\nImagenes generadas exitosamente.")


if __name__ == "__main__":
    main()
