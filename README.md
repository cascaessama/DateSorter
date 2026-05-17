# DateSorter

Este projeto contém um script Python para organizar arquivos a partir da data presente no nome.

## Objetivo

O script lê todos os arquivos dentro do diretório `input/`, extrai a data no formato `YYYYMMDD_*` do nome de cada arquivo, e move cada arquivo para um subdiretório de destino dentro de `output/` com o padrão `YYYY-MM`.

## Dependências

- Python 3.8+ (apenas biblioteca padrão)

## Estrutura de diretórios

- `input/` - diretório de origem onde os arquivos devem estar.
- `output/` - diretório de destino onde serão criadas as pastas `YYYY-MM/`.
- `sort_files_by_date.py` - script principal.
- `resumo_processamento.txt` - arquivo gerado após a execução contendo o relatório do processamento.

## Uso

1. Coloque seus arquivos em `input/`.
2. Garanta que o nome de cada arquivo comece com uma data no formato `YYYYMMDD_`.
3. Execute o script com o comando:

```bash
python3 sort_files_by_date.py
```

4. Verifique os arquivos movidos em `output/YYYY-MM/` e o relatório `resumo_processamento.txt`.

## Comportamento

- Cria automaticamente o diretório de destino `output/YYYY-MM/` quando necessário.
- Ignora arquivos que não tenham data no nome ou cujo formato seja inválido.
- Registra o motivo da falha para cada arquivo não processado.
- Não interrompe o processamento ao encontrar erros em arquivos individuais.

## Relatório gerado

Após a execução, o script gera `resumo_processamento.txt` com:

- Total de arquivos encontrados em `input/`
- Total de arquivos processados com sucesso
- Total de arquivos não processados
- Lista detalhada dos arquivos não processados com motivo da falha

## Observações

- Usa `pathlib` para manipulação de caminhos.
- Utiliza `logging` para exibir progresso no terminal.
- Código modular, tipado e documentado.
