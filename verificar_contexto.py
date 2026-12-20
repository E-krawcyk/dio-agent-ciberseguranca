"""Verificação local com o pacote hermes-agent 0.19.0, sem chamar modelo."""
from importlib.metadata import version
from pathlib import Path
from agent.prompt_builder import build_context_files_prompt
import yaml


def verificar():
    raiz = Path(__file__).resolve().parent
    print("Hermes Agent", version("hermes-agent"))
    contexto = build_context_files_prompt(cwd=str(raiz), skip_soul=True)
    caminho = "skills/vulnerability-analysis/SKILL.md"
    if caminho not in contexto:
        raise RuntimeError("Registro da skill ausente no contexto.")
    print("Registro lido no contexto de AGENTS.md:", caminho)
    for arquivo in (caminho, "agent/knowledge/security-basics.md",
                    "agent/persona.md", "skills/vulnerability-analysis/README.md"):
        texto = (raiz / arquivo).read_text(encoding="utf-8")
        if not texto.strip():
            raise ValueError(arquivo)
        if arquivo == caminho:
            meta = yaml.safe_load(texto.split("---", 2)[1])
            if meta.get("name") != "vulnerability-analysis" or not meta.get("description"):
                raise ValueError("Revise o cabeçalho da skill.")
        print("Arquivo verificado:", arquivo)
    print("Verificação estrutural concluída. Nenhum modelo foi consultado.")


if __name__ == "__main__":
    verificar()
