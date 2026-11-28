from comfy_api.latest import ComfyExtension, io

from .slarti_prompt.node import SlartiPrompt, ensure_wildcard_dir

WEB_DIRECTORY = "./web/js"


class SlartiPromptExtension(ComfyExtension):
    async def on_load(self) -> None:
        ensure_wildcard_dir()

    async def get_node_list(self) -> list[type[io.ComfyNode]]:
        return [SlartiPrompt]


async def comfy_entrypoint() -> SlartiPromptExtension:
    return SlartiPromptExtension()
