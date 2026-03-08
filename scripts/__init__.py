# -*- coding: utf-8 -*-
"""
星火软件商店 Skill
支持星火应用商店 (Spark Store) 和星火 APM (AmberPM)
"""

from .detect_os import is_debian_based, get_system_name
from .spark_store_api import search as spark_search, install as spark_install, remove as spark_remove, update as spark_update, check_command_available as spark_check
from .spark_apm_api import search as apm_search, install as apm_install, remove as apm_remove, update as apm_update, check_command_available as apm_check

__all__ = [
    "is_debian_based",
    "get_system_name",
    "spark_search",
    "spark_install",
    "spark_remove",
    "spark_update",
    "spark_check",
    "apm_search",
    "apm_install",
    "apm_remove",
    "apm_update",
    "apm_check",
]
