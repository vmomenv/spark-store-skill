# -*- coding: utf-8 -*-
"""
星火软件商店 Skill - 系统检测模块
用于判断当前系统是否为 Debian 系
"""

import os
from typing import Optional


def get_os_info() -> dict:
    """获取系统信息"""
    os_release_path = "/etc/os-release"
    info = {
        "id": "",
        "id_like": "",
        "name": ""
    }
    
    if not os.path.exists(os_release_path):
        return info
    
    try:
        with open(os_release_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        for line in content.splitlines():
            if line.startswith("ID="):
                info["id"] = line.split("=", 1)[1].strip().strip('"')
            elif line.startswith("ID_LIKE="):
                info["id_like"] = line.split("=", 1)[1].strip().strip('"')
            elif line.startswith("NAME="):
                info["name"] = line.split("=", 1)[1].strip().strip('"')
    except Exception:
        pass
    
    return info


def is_debian_based() -> bool:
    """
    检测当前系统是否为 Debian 系
    
    Debian 系包括:
    - debian, ubuntu, deepin, linuxmint, pop, kde neon
    - elementary, kali, parrot, zorin, mx, etc.
    
    Returns:
        bool: True 表示是 Debian 系，False 表示不是
    """
    info = get_os_info()
    
    id_value = info.get("id", "").lower()
    id_like = info.get("id_like", "").lower()
    
    if "debian" in id_value or "debian" in id_like:
        return True
    
    debian_derivatives = [
        "ubuntu", "deepin", "linuxmint", "pop", "neon", 
        "elementary", "kali", "parrot", "zorin", "mx",
        "antix", "pureos", "tails", "亲os", "统信", "uos"
    ]
    
    id_combined = (id_value + " " + id_like).lower()
    
    for distro in debian_derivatives:
        if distro.lower() in id_combined:
            return True
    
    return False


def get_system_name() -> str:
    """获取系统名称"""
    info = get_os_info()
    return info.get("name", "Unknown")
