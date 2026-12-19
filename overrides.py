"""Answer overrides edited from the admin page: custom_answers.json  ->  {intent_tag: {language: text}}.
Read at answer time (re-read when the file changes), so no retraining and no restart are needed."""
import json
import store
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "custom_answers.json")
_c = {"m": None, "d": {}}


def load():
    try:
        m = os.path.getmtime(PATH)
    except OSError:
        _c.update(m=None, d={})
        return _c["d"]
    if m != _c["m"]:
        try:
            with open(PATH, encoding="utf-8") as f:
                _c.update(m=m, d=json.load(f))
        except (OSError, ValueError):
            _c.update(m=m, d={})
    return _c["d"]


def get(tag, lang):
    v = load().get(tag, {}).get(lang)
    return v if isinstance(v, str) and v.strip() else None


def save(data):
    tmp = PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, PATH)
    _c["m"] = None
    return store.push("custom_answers.json")
