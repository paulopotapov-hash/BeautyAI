"""
`pesquisa_semantica.py` connects to ChromaDB and downloads a
sentence-transformers model AT IMPORT TIME (module-level code, not
inside a function) — importing `services.catalogo` or `services.servicos`
therefore transitively requires network access and a pre-built vector DB,
even for tests that have nothing to do with the real search behavior.

This is a real design smell worth fixing properly at some point (heavy
I/O belongs behind a function call or a lazy-loaded singleton, not at
import time) — flagged here rather than worked around silently. The stub
below is the pragmatic fix for testing today: it satisfies the import so
`catalogo.py`/`servicos.py` can be imported and unit-tested on their own
logic, with individual tests still patching `pesquisar` itself to control
what it returns.
"""
import sys
from unittest.mock import MagicMock

sys.modules.setdefault("pesquisa_semantica", MagicMock())
