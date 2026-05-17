#!/usr/bin/env python3
"""Organizador de arquivos por data extraída do nome.

Bibliotecas externas necessárias:
- nenhuma; usa somente a biblioteca padrão do Python.

Requisitos:
- Lê todos os arquivos dentro do diretório "input".
- Extrai a data no formato "YYYYMMDD_*" do nome do arquivo.
- Move o arquivo para "output/YYYY-MM/".
- Gera um relatório de resumo no arquivo "resumo_processamento.txt".
"""

from __future__ import annotations

import logging
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Optional

DATE_PATTERN = re.compile(r"^(?P<date>\d{8})_")


@dataclass
class FailureRecord:
    source_path: Path
    reason: str


def configure_logging() -> None:
    """Configura o logger para exibir progresso no terminal."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def extract_target_month(file_name: str) -> Optional[str]:
    """Extrai o valor YYYY-MM da data presente no nome do arquivo.

    O nome do arquivo deve começar com YYYYMMDD_ para ser considerado válido.

    Args:
        file_name: Nome do arquivo a ser analisado.

    Returns:
        O mês de destino no formato YYYY-MM ou None se a data não for encontrada.
    """
    match = DATE_PATTERN.match(file_name)
    if not match:
        return None

    date_text = match.group("date")
    year = date_text[:4]
    month = date_text[4:6]

    if not (1 <= int(month) <= 12):
        return None

    return f"{year}-{month}"


def list_input_files(input_dir: Path) -> Iterable[Path]:
    """Enumera somente arquivos regulares dentro do diretório de entrada.

    Ignora arquivos do sistema como `.DS_Store`.
    """
    if not input_dir.exists():
        raise FileNotFoundError(f"Diretório de entrada não encontrado: {input_dir}")
    if not input_dir.is_dir():
        raise NotADirectoryError(f"Entrada não é um diretório: {input_dir}")

    return (
        entry
        for entry in input_dir.iterdir()
        if entry.is_file() and entry.name != ".DS_Store"
    )


def move_file_to_target(file_path: Path, output_root: Path, target_month: str) -> None:
    """Move um arquivo para o subdiretório target_month dentro de output_root."""
    destination_dir = output_root / target_month
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination_path = destination_dir / file_path.name
    file_path.rename(destination_path)


def generate_summary_report(
    output_path: Path,
    total_files: int,
    success_count: int,
    failures: List[FailureRecord],
) -> None:
    """Gera o arquivo de resumo contendo as métricas de processamento."""
    lines = [
        f"Total de arquivos encontrados no 'input': {total_files}",
        f"Total de arquivos processados com sucesso: {success_count}",
        f"Total de arquivos não processados: {len(failures)}",
        "",
        "Arquivos não processados:",
    ]

    if failures:
        for failure in failures:
            lines.append(f"- {failure.source_path} | Motivo: {failure.reason}")
    else:
        lines.append("Nenhum arquivo não processado.")

    output_path.write_text("\n".join(lines), encoding="utf-8")
    logging.info("Relatório de resumo gravado em: %s", output_path)


def process_files(input_dir: Path, output_dir: Path, summary_path: Path) -> None:
    """Processa os arquivos do diretório de entrada e organiza por data no diretório de saída."""
    total_files = 0
    success_count = 0
    failures: List[FailureRecord] = []

    for file_path in list_input_files(input_dir):
        total_files += 1
        logging.info("Processando arquivo: %s", file_path.name)

        target_month = extract_target_month(file_path.name)
        if target_month is None:
            reason = "Data não encontrada ou formato inválido"
            failures.append(FailureRecord(source_path=file_path, reason=reason))
            logging.warning("Falha no arquivo %s: %s", file_path.name, reason)
            continue

        try:
            move_file_to_target(file_path, output_dir, target_month)
            success_count += 1
            logging.info("Arquivo movido para: %s", output_dir / target_month)
        except PermissionError as error:
            reason = "Permissão negada"
            failures.append(FailureRecord(source_path=file_path, reason=reason))
            logging.error("Permissão negada ao mover %s: %s", file_path.name, error)
        except Exception as error:
            reason = f"Erro ao mover arquivo: {error}"
            failures.append(FailureRecord(source_path=file_path, reason=reason))
            logging.error("Erro ao mover %s: %s", file_path.name, error)

    generate_summary_report(summary_path, total_files, success_count, failures)


def main() -> None:
    """Entrada principal do script."""
    configure_logging()

    project_root = Path(__file__).resolve().parent
    input_dir = project_root / "input"
    output_dir = project_root / "output"
    summary_path = project_root / "resumo_processamento.txt"

    logging.info("Iniciando processamento de arquivos")
    logging.info("Diretório de entrada: %s", input_dir)
    logging.info("Diretório de saída: %s", output_dir)

    try:
        process_files(input_dir, output_dir, summary_path)
    except Exception as error:
        logging.critical("Processamento interrompido devido a erro inesperado: %s", error)

    logging.info("Processamento concluído")


if __name__ == "__main__":
    main()
