from base64 import b64encode
from pathlib import Path
from textwrap import dedent

import streamlit as st


ROOT_DIR = Path(__file__).resolve().parents[1]


def asset_uri(*parts: str) -> str:
    asset_path = ROOT_DIR.joinpath(*parts)
    suffix = asset_path.suffix.lower().lstrip(".")
    mime = "jpeg" if suffix in {"jpg", "jpeg"} else suffix
    encoded = b64encode(asset_path.read_bytes()).decode("ascii")
    return f"data:image/{mime};base64,{encoded}"


def render_html(markup: str) -> None:
    st.html(dedent(markup).strip())


def load_css() -> None:
    css = ROOT_DIR.joinpath("styles", "main.css").read_text(encoding="utf-8")
    render_html("<style>\n" + css + "\n</style>")
