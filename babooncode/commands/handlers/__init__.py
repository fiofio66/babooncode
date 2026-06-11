# 来源：公众号@小林coding
# 后端八股网站：xiaolincoding.com
# Agent网站：xiaolinnote.com
# 简历模版：jianli.xiaolinnote.com

from __future__ import annotations

from babooncode.commands.handlers.clear import CLEAR_COMMAND
from babooncode.commands.handlers.compact import COMPACT_COMMAND
from babooncode.commands.handlers.help import HELP_COMMAND
from babooncode.commands.handlers.mcp import MCP_COMMAND
from babooncode.commands.handlers.memory import MEMORY_COMMAND
from babooncode.commands.handlers.permission import PERMISSION_COMMAND
from babooncode.commands.handlers.plan import PLAN_COMMAND
from babooncode.commands.handlers.session import SESSION_COMMAND
from babooncode.commands.handlers.skill import SKILL_COMMAND
from babooncode.commands.handlers.rewind import REWIND_COMMAND
from babooncode.commands.handlers.status import STATUS_COMMAND
from babooncode.commands.registry import CommandRegistry


ALL_COMMANDS = [
    HELP_COMMAND,
    COMPACT_COMMAND,
    CLEAR_COMMAND,
    PLAN_COMMAND,
    SESSION_COMMAND,
    MCP_COMMAND,
    MEMORY_COMMAND,
    PERMISSION_COMMAND,
    REWIND_COMMAND,
    STATUS_COMMAND,
    SKILL_COMMAND,
]


def register_all_commands(registry: CommandRegistry) -> None:
    for cmd in ALL_COMMANDS:
        registry.register_sync(cmd)

