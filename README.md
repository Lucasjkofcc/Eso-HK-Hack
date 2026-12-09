# ESO HK Hack

> **Projeto em desenvolvimento.** No momento, o projeto oferece um speedhack com ativação por atalho configurável.

## Requisitos

- Windows
- [uv](https://docs.astral.sh/uv/)

## Instalação e uso

1. Clone o repositório e entre na pasta:

   ```powershell
   git clone https://github.com/Lucasjkofcc/Eso-HK-Hack.git
   cd Eso-HK-Hack
   ```

2. Edite o `config.ini` conforme necessário:

   ```ini
   [Speedhack]
   processo = elementclient.exe
   arquitetura = x86
   velocidade = 5.0
   atalho_toggle = -
   ```

   | Campo | Descrição |
   | --- | --- |
   | `processo` | Nome do executável do processo alvo. O processo deve estar aberto quando o atalho for usado. |
   | `arquitetura` | `x86` para `elementclient.exe` ou `x64` para `elementclient_64.exe`. |
   | `velocidade` | Multiplicador de velocidade. `2.5` representa 2,5×; `0.5`, metade da velocidade. |
   | `atalho_toggle` | Tecla ou combinação, como `-`, `f8` ou `ctrl+alt+s`. |

   O atalho aceita modificadores `ctrl`, `alt`, `shift` e `cmd`/`win`; letras, números e `-`, `=`, `/`, `*`; e teclas especiais como `f1`–`f12`, `space`, `tab`, `enter` e `esc`. Combine as teclas com `+`, por exemplo `ctrl+alt+s`.

3. Gere o executável:

   ```powershell
   .\build.bat
   ```

   O script executa `uv sync` e empacota o programa com PyInstaller. Para fazer o build manualmente:

   ```powershell
   uv sync
   uv run pyinstaller --onefile --name speedhack --collect-all xspeedhack --add-data "config.ini;." main.py
   ```

4. (Opcional) Copie o `config.ini` para `dist` para poder editar a configuração sem recompilar:

   ```powershell
   Copy-Item .\config.ini .\dist\
   ```

   O build também inclui uma cópia padrão da configuração. Se houver um `config.ini` ao lado do executável, ele tem preferência sobre a cópia incluída.

5. Inicie `dist\speedhack.exe` com o processo alvo aberto.

## Ativação e encerramento

- Pressione o atalho configurado para alternar entre a velocidade definida e a velocidade normal (`1.0×`).
- O atalho pode ser usado enquanto outras teclas estão pressionadas.
- Pressione `Esc` para encerrar o programa.

## Solução de problemas

| Problema | Causa provável | Solução |
| --- | --- | --- |
| Configuração não encontrada | `config.ini` não está ao lado do executável e não há cópia incluída disponível. | Coloque `config.ini` ao lado de `speedhack.exe`. |
| `ModuleNotFoundError: No module named 'xspeedhack.bin'` | Os arquivos do pacote não foram incluídos no build. | Gere novamente com `--collect-all xspeedhack` ou execute `build.bat`. |
| Falha ao conectar ao processo | O executável configurado não está aberto ou não corresponde ao nome informado. | Abra o processo e confira o valor de `processo` no `config.ini`. |
| Erro de arquitetura | `arquitetura` não corresponde à arquitetura do processo. | Use `x86` para `elementclient.exe` ou `x64` para `elementclient_64.exe`. |
| Atalho não funciona | A combinação está incorreta ou o aplicativo alvo captura a tecla. | Confira `atalho_toggle`; para depuração, altere `DEBUG = False` para `DEBUG = True` em `main.py` e veja as teclas registradas. |

## Estrutura do projeto

```text
Eso-HK-Hack/
├── main.py
├── config.ini
├── build.bat
├── pyproject.toml
├── uv.lock
├── speedhack.spec
├── src/
├── build/             # Arquivos gerados pelo PyInstaller
└── dist/              # Executável gerado pelo PyInstaller
```

## Aviso

Use somente em programas e ambientes nos quais você tenha autorização para testar. Alterar o comportamento de processos de terceiros pode violar os termos de serviço do jogo e resultar em banimento. O autor não se responsabiliza pelo uso indevido.
