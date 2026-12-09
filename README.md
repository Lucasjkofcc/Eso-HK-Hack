# ESO HK Hack (em desenvolvimento)

Por enquanto tem:
- Speedhack funcional com toggle e hotkey configurável

## Requisitos

- Windows
- uv instalado

## Como usar

1. Clone o repositório:

git clone https://github.com/Lucasjkofcc/Eso-HK-Hack.git
cd "Eso HK Hack"

2. Edite o config.ini conforme desejado:

[Speedhack]
processo = elementclient.exe
arquitetura = x86
velocidade = 5.0
atalho_toggle = -

| Campo | Descrição |
|---|---|
| processo | Nome do executável alvo. Deve estar rodando antes de usar o atalho. |
| arquitetura | x86 para elementclient.exe, x64 para elementclient_64.exe. |
| velocidade | Multiplicador. 2.5 = 2,5x mais rápido, 0.5 = metade da velocidade. |
| atalho_toggle | Tecla ou combinação. Ex.: -, f8, ctrl+alt+s. |

Formatos aceitos no atalho_toggle:

- Modificadores: ctrl, alt, shift, cmd/win
- Teclas normais: a–z, 0–9, -, =, /, *
- Teclas especiais: f1–f12, space, tab, enter, esc
- Combine com +, ex.: ctrl+alt+s

3. Gere o executável:

build.bat

Ou manualmente:

uv run pyinstaller --onefile --name speedhack --collect-all xspeedhack main.py

4. Copie o config.ini para a pasta dist:

copy config.ini dist\

5. Execute dist\speedhack.exe.

## Como funciona o toggle

- Aperte o atalho uma vez → ativa a velocidade configurada (ON)
- Aperte novamente → volta para velocidade normal 1.0x (OFF)
- O atalho funciona mesmo enquanto outras teclas estão pressionadas (ex.: segurando W)
- ESC encerra o script

## Erro: "faltando config" / config.ini não encontrado

O config.ini não é empacotado no exe por padrão — isso é intencional, para permitir editar a velocidade e o atalho sem recompilar.

Copie o config.ini para a pasta dist ao lado do speedhack.exe e rode novamente:

copy config.ini dist\

## Erro: ModuleNotFoundError: No module named 'xspeedhack.bin'

O PyInstaller não empacotou os binários do xspeedhack (injector e DLLs). Certifique-se de que o build.bat usa --collect-all xspeedhack:

uv run pyinstaller --onefile --name speedhack --collect-all xspeedhack main.py

## Solução de problemas

| Problema | Causa provável | Solução |
|---|---|---|
| Não conecta ao processo | elementclient.exe não está rodando | Abra o jogo primeiro e rode o exe novamente |
| Architecture mismatch | arquitetura no config não corresponde ao processo | Use x86 para elementclient.exe, x64 para elementclient_64.exe |
| Atalho não dispara | Combinação errada, ou o jogo está capturando a tecla | Ative DEBUG = True no main.py e veja quais teclas o pynput captura |
| Atalho dispara várias vezes | Flag toggle_armado não está rearmando | Verifique se o on_release está removendo a tecla corretamente (veja o log com DEBUG = True) |

## Estrutura do projeto

Eso HK Hack/
├── main.py          # Script principal
├── config.ini       # Configuração (editável)
├── build.bat        # Script de build
├── pyproject.toml   # Dependências (uv)
├── .venv/           # Ambiente virtual (uv)
├── build/           # Gerado pelo PyInstaller (ignorar)
└── dist/
    ├── speedhack.exe
    └── config.ini   # Copie manualmente para cá

## Aviso

Uso apenas para fins educacionais e em programas que você tem autorização para testar. Modificar a memória/tempo de processos de terceiros pode violar os Termos de Serviço do jogo e resultar em banimento. O autor não se responsabiliza pelo uso indevido.