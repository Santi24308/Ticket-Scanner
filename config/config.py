from pathlib import Path
import yaml

CONFIG_FILE = Path("config/config.yml")

def load_config():
    with open(CONFIG_FILE, "r" , encoding="utf-8") as f:
        return yaml.safe_load(f)

_cfg_ = load_config()
CATEGORIES = _cfg_["categorias"]