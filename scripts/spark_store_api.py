# -*- coding: utf-8 -*-
"""
星火应用商店 (Spark Store) API 模块
通过 HTTP API 获取应用列表并进行本地搜索
"""

import json
import subprocess
from typing import List, Optional, Dict, Any
from dataclasses import dataclass


BASE_URL = "https://d.spark-app.store/store"
CATEGORIES_URL = f"{BASE_URL}/categories.json"


@dataclass
class App:
    """应用信息数据结构"""
    name: str
    package_name: str
    version: str
    size: str
    description: str
    author: str
    website: str
    tags: str
    icon: str
    category: str
    source: str = "spark-store"


def get_categories() -> List[str]:
    """获取所有分类列表"""
    try:
        result = subprocess.run(
            ["curl", "-s", CATEGORIES_URL],
            capture_output=True,
            text=True,
            timeout=30
        )
        if result.returncode != 0:
            return []
        
        categories = json.loads(result.stdout)
        return list(categories.keys())
    except Exception:
        return []


def fetch_category_apps(category: str) -> List[Dict[str, Any]]:
    """获取指定分类的应用列表"""
    url = f"{BASE_URL}/{category}/applist.json"
    try:
        result = subprocess.run(
            ["curl", "-s", url],
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.returncode != 0:
            return []
        
        apps = json.loads(result.stdout)
        return apps if isinstance(apps, list) else []
    except Exception:
        return []


def search_in_apps(apps: List[Dict[str, Any]], keyword: str) -> List[Dict[str, Any]]:
    """在应用列表中进行关键词搜索"""
    keyword_lower = keyword.lower()
    results = []
    
    for app in apps:
        # 搜索匹配字段
        fields_to_search = [
            app.get("Name", ""),
            app.get("Pkgname", ""),
            app.get("More", ""),
            app.get("Tags", ""),
            app.get("Author", "")
        ]
        
        # 检查关键词是否匹配
        matched = any(
            keyword_lower in field.lower() 
            for field in fields_to_search 
            if field
        )
        
        if matched:
            results.append(app)
    
    return results


def parse_app(app_data: Dict[str, Any], category: str) -> App:
    """将 API 返回的数据转换为 App 对象"""
    return App(
        name=app_data.get("Name", "Unknown"),
        package_name=app_data.get("Pkgname", ""),
        version=app_data.get("Version", ""),
        size=app_data.get("Size", ""),
        description=app_data.get("More", ""),
        author=app_data.get("Author", ""),
        website=app_data.get("Website", ""),
        tags=app_data.get("Tags", ""),
        icon=app_data.get("icons", ""),
        category=category,
        source="spark-store"
    )


def search(keyword: str, category: Optional[str] = None) -> List[App]:
    """
    搜索应用
    
    Args:
        keyword: 搜索关键词
        category: 可选，指定分类
    
    Returns:
        List[App]: 匹配的应用列表
    """
    results = []
    
    # 获取分类列表
    categories = get_categories()
    if not categories:
        return results
    
    # 如果指定了分类，只搜索该分类
    if category:
        categories = [category] if category in categories else []
    
    # 遍历分类搜索
    for cat in categories:
        apps = fetch_category_apps(cat)
        matched = search_in_apps(apps, keyword)
        
        for app_data in matched:
            results.append(parse_app(app_data, cat))
    
    return results


def install(package_name: str) -> tuple[bool, str]:
    """
    安装应用
    
    Args:
        package_name: 包名
    
    Returns:
        (成功标志, 消息)
    """
    try:
        result = subprocess.run(
            ["sudo", "aptss", "install", package_name],
            capture_output=True,
            text=True,
            timeout=300
        )
        
        if result.returncode == 0:
            return True, f"成功安装 {package_name}"
        else:
            return False, result.stderr or "安装失败"
    except subprocess.TimeoutExpired:
        return False, "安装超时"
    except FileNotFoundError:
        return False, "aptss 命令未找到，请确保已安装星火应用商店"
    except Exception as e:
        return False, f"安装失败: {str(e)}"


def remove(package_name: str) -> tuple[bool, str]:
    """
    卸载应用
    
    Args:
        package_name: 包名
    
    Returns:
        (成功标志, 消息)
    """
    try:
        result = subprocess.run(
            ["sudo", "aptss", "remove", package_name],
            capture_output=True,
            text=True,
            timeout=300
        )
        
        if result.returncode == 0:
            return True, f"成功卸载 {package_name}"
        else:
            return False, result.stderr or "卸载失败"
    except subprocess.TimeoutExpired:
        return False, "卸载超时"
    except FileNotFoundError:
        return False, "aptss 命令未找到"
    except Exception as e:
        return False, f"卸载失败: {str(e)}"


def update() -> tuple[bool, str]:
    """
    更新应用列表
    
    Returns:
        (成功标志, 消息)
    """
    try:
        result = subprocess.run(
            ["sudo", "aptss", "ssupdate"],
            capture_output=True,
            text=True,
            timeout=120
        )
        
        if result.returncode == 0:
            return True, "更新成功"
        else:
            return False, result.stderr or "更新失败"
    except Exception as e:
        return False, f"更新失败: {str(e)}"


def check_command_available() -> bool:
    """检查 aptss 命令是否可用"""
    return subprocess.run(
        ["command", "-v", "aptss"],
        capture_output=True
    ).returncode == 0
