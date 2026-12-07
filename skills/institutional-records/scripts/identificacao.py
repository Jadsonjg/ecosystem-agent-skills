"""Formata identificação fornecida. Não reserva números nem autoriza emissão."""
import argparse
import re


def format_identifier(project, issuer, kind, number, version, description):
    for code in (project, issuer, kind):
        if not isinstance(code, str) or not re.fullmatch(r"[A-Z][A-Z0-9]*", code):
            raise ValueError("Códigos devem ser blocos em maiúsculas sem espaços, acentos ou hífen.")
    if type(number) is not int or number < 1:
        raise ValueError("Número deve ser inteiro positivo, já atribuído pela fonte competente.")
    if not isinstance(version, str) or not re.fullmatch(r"v(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)", version):
        raise ValueError("Versão deve seguir vX.Y.")
    if not isinstance(description, str) or not description.strip() or any(ord(c) < 32 for c in description):
        raise ValueError("Descrição deve ser uma linha de texto não vazia.")
    return f"{project}-{issuer}-{kind}-{number:03d} {version} — {description.strip()}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    parser.add_argument("issuer")
    parser.add_argument("kind")
    parser.add_argument("number", type=int)
    parser.add_argument("version")
    parser.add_argument("description")
    args = parser.parse_args()
    try:
        print(format_identifier(**vars(args)))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
