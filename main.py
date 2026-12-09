import configparser
import sys
from pathlib import Path
import xspeedhack as xsh
from pynput import keyboard

# ---------- Localiza o config.ini (funciona rodando e empacotado) ----------
def get_config_path() -> Path:
    # 1) Ao lado do executável (ou do script) — preferido, permite editar sem recompilar
    if getattr(sys, 'frozen', False):
        base_exe = Path(sys.executable).parent
    else:
        base_exe = Path(__file__).parent

    candidato = base_exe / 'config.ini'
    if candidato.exists():
        return candidato

    # 2) Dentro do pacote (--onefile extrai para sys._MEIPASS)
    if hasattr(sys, '_MEIPASS'):
        candidato = Path(sys._MEIPASS) / 'config.ini'
        if candidato.exists():
            return candidato

    # 3) Diretório atual
    candidato = Path.cwd() / 'config.ini'
    if candidato.exists():
        return candidato

    print("[✗] config.ini não encontrado. Coloque-o ao lado do executável.")
    sys.exit(1)

CONFIG_PATH = get_config_path()

# ---------- Config ----------
cfg = configparser.ConfigParser()
cfg.read(CONFIG_PATH, encoding='utf-8')

processo    = cfg.get('Speedhack', 'processo')
arquitetura = cfg.get('Speedhack', 'arquitetura')
velocidade  = cfg.getfloat('Speedhack', 'velocidade')
atalho_str  = cfg.get('Speedhack', 'atalho_toggle').strip()

# ---------- Predicados de tecla ----------
CTRL  = {keyboard.Key.ctrl_l, keyboard.Key.ctrl_r}
ALT   = {keyboard.Key.alt_l,  keyboard.Key.alt_r, keyboard.Key.alt_gr}
SHIFT = {keyboard.Key.shift_l, keyboard.Key.shift_r}
CMD   = {keyboard.Key.cmd_l,  keyboard.Key.cmd_r}

def predicado_modificador(conjunto):
    return lambda k: k in conjunto

def predicado_key(kobj):
    return lambda k: k == kobj

def predicado_char_flex(ch: str):
    """
    Aceita a tecla `ch` em qualquer variação:
      - char igual (case-insensitive para letras)
      - vk igual ao de KeyCode.from_char(ch)
      - para '-', aceita também vk do numpad subtract (109) e char '_'
    """
    alvo = ch.lower()
    vk_alvo = keyboard.KeyCode.from_char(ch).vk
    vks_extra = set()
    chars_extra = set()

    if ch == '-':
        vks_extra.add(109)        # numpad subtract
        chars_extra.add('_')      # shift+'-'
    elif ch == '=':
        vks_extra.add(107)        # numpad add
        chars_extra.add('+')
    elif ch == '/':
        vks_extra.add(111)        # numpad divide
    elif ch == '*':
        vks_extra.add(106)        # numpad multiply
        chars_extra.add('*')

    def f(k):
        if not isinstance(k, keyboard.KeyCode):
            return False
        if k.char and (k.char.lower() == alvo or k.char in chars_extra):
            return True
        if k.vk is not None and k.vk == vk_alvo:
            return True
        if k.vk is not None and k.vk in vks_extra:
            return True
        return False
    return f

def parse_atalho(s: str):
    partes = [p.strip() for p in s.lower().split('+') if p.strip()]
    if not partes:
        print(f"[!] Atalho vazio no config: '{s}'")
        sys.exit(1)

    preds = []
    for parte in partes:
        if parte == 'ctrl':
            preds.append(predicado_modificador(CTRL))
        elif parte == 'alt':
            preds.append(predicado_modificador(ALT))
        elif parte == 'shift':
            preds.append(predicado_modificador(SHIFT))
        elif parte in ('cmd', 'win'):
            preds.append(predicado_modificador(CMD))
        elif len(parte) == 1:
            preds.append(predicado_char_flex(parte))
        elif parte.startswith('f') and parte[1:].isdigit():
            preds.append(predicado_key(getattr(keyboard.Key, parte)))
        elif hasattr(keyboard.Key, parte):
            preds.append(predicado_key(getattr(keyboard.Key, parte)))
        else:
            print(f"[!] Tecla desconhecida no atalho: '{parte}'")
            sys.exit(1)
    return preds

atalho = parse_atalho(atalho_str)

# ---------- Estado ----------
hack_ativo    = False
client        = None
pressionadas  = []
toggle_armado = True

def obter_client():
    global client
    if client is None:
        try:
            client = xsh.Client(processo, arch=arquitetura)
            client.set_speed(1.0)
            print(f"[✓] Conectado a '{processo}' ({arquitetura})")
        except Exception as e:
            print(f"[✗] Falha ao conectar: {e}")
            sys.exit(1)
    return client

def toggle():
    global hack_ativo
    c = obter_client()
    if not hack_ativo:
        c.set_speed(velocidade)
        hack_ativo = True
        print(f"[ON]  → {velocidade}x")
    else:
        c.set_speed(1.0)
        hack_ativo = False
        print(f"[OFF] → 1.0x")

def combinacao_pressionada():
    return all(any(pred(k) for k in pressionadas) for pred in atalho)

# ---------- Listener ----------
DEBUG = False

def on_press(key):
    global toggle_armado
    if DEBUG:
        print(f"  [press] {key!r}")
    if key not in pressionadas:
        pressionadas.append(key)

    if toggle_armado and combinacao_pressionada():
        toggle_armado = False
        toggle()

def on_release(key):
    global toggle_armado
    if DEBUG:
        print(f"  [rel]   {key!r}")

    for i, k in enumerate(pressionadas):
        if k == key:
            pressionadas.pop(i)
            break
        if (isinstance(k, keyboard.KeyCode) and isinstance(key, keyboard.KeyCode)
                and k.vk == key.vk and k.char == key.char):
            pressionadas.pop(i)
            break

    if not combinacao_pressionada():
        toggle_armado = True

    if key == keyboard.Key.esc:
        return False

# ---------- Main ----------
print("Speedhack pronto.")
print(f"  Config     : {CONFIG_PATH}")
print(f"  Processo   : {processo}")
print(f"  Arquitetura: {arquitetura}")
print(f"  Velocidade : {velocidade}x")
print(f"  Atalho     : {atalho_str!r}  (toggle)")
print("Pressione ESC para encerrar.\n")

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()

print("Encerrando...")