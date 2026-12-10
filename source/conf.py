"""Sphinx configuration for the JLU-TADF-AI user documentation."""

from datetime import date
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))

project = "JLU-TADF-AI"
copyright = f"{date.today().year}, Jilin University"
author = "JLU-TADF-AI"
release = "1.0.0"
version = "1.0"

extensions = [
    "sphinx_copybutton",
    "sphinx.ext.mathjax",
    "search_zh",
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

language = "zh_CN"
html_search_language = "zh"
html_theme = "sphinx_rtd_theme"
html_theme_options = {
    "logo_only": False,
    "navigation_depth": 4,
    "collapse_navigation": False,
    "sticky_navigation": True,
    "includehidden": True,
    "titles_only": False,
}
html_title = "JLU-TADF-AI 软件使用说明书"
html_short_title = "JLU-TADF-AI"
html_static_path = ["_static"]
html_logo = "_static/jilin-university-logo.png"
html_favicon = "_static/jilin-university-logo.png"
html_css_files = ["custom.css"]
numfig = True
numfig_secnum_depth = 0
numfig_format = {"figure": "\u56fe %s", "table": "\u8868 %s"}
html_js_files = ["custom.js"]
html_show_sourcelink = False
html_show_sphinx = False
html_last_updated_fmt = "%Y-%m-%d"

copybutton_prompt_text = r">>> |\.\.\. |\$ |PS> "
copybutton_prompt_is_regexp = True

rst_prolog = """
.. role:: ui
   :class: ui-label

.. role:: file
   :class: file-label
"""
