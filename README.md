# 星火软件商店 Skill

> 支持星火应用商店 (Spark Store) 和星火 APM (AmberPM) 的统一管理

## 功能特性

- 🔍 **智能搜索** - 通过 HTTP API 获取应用列表，本地关键词匹配
- 📦 **应用安装** - 支持 aptss (Debian 系) 和 apm (全平台)
- 🗑️ **应用卸载** - 安全的卸载流程
- 🔄 **软件更新** - 检查并更新应用

## 系统支持

| 系统类型 | 支持的商店 | 安装命令 |
|----------|------------|----------|
| Debian 系 (deepin, Ubuntu, Debian, UOS 等) | Spark Store + APM | aptss / apm |
| 非 Debian 系 (Arch, Fedora, 银河麒麟等) | 仅 APM | apm |

## 目录结构

```
spark-store-skill/
├── SKILL.md                    # Skill 定义
├── README.md                   # 本文件
└── scripts/
    ├── __init__.py
    ├── detect_os.py            # 系统检测模块
    ├── spark_store_api.py      # Spark Store API
    └── spark_apm_api.py        # APM API
```

## API 端点

### Spark Store

- 分类列表：`https://d.spark-app.store/store/categories.json`
- 应用列表：`https://d.spark-app.store/store/{category}/applist.json`

### APM (AmberPM)

- 分类列表：`https://d.spark-app.store/amd64-apm/categories.json`
- 应用列表：`https://d.spark-app.store/amd64-apm/{category}/applist.json`

## 使用方法

### 搜索应用

```python
from scripts.spark_store_api import search as spark_search
from scripts.spark_apm_api import search as apm_search
from scripts.detect_os import is_debian_based

keyword = "微信"

if is_debian_based():
    # Debian 系：搜索两个商店
    results = spark_search(keyword) + apm_search(keyword)
else:
    # 非 Debian 系：仅搜索 APM
    results = apm_search(keyword)

for app in results:
    print(f"{app.name} - {app.package_name} - {app.version}")
```

### 安装应用

```python
from scripts.spark_store_api import install as spark_install
from scripts.spark_apm_api import install as apm_install

package_name = "com.qq.weixin.spark"

# Debian 系使用 aptss
success, message = spark_install(package_name)

# 或使用 apm
success, message = apm_install(package_name)
```

### 卸载应用

```python
from scripts.spark_store_api import remove as spark_remove
from scripts.spark_apm_api import remove as apm_remove

package_name = "com.qq.weixin.spark"
success, message = spark_remove(package_name)
```

## 系统检测

```python
from scripts.detect_os import is_debian_based, get_system_name

print(f"当前系统: {get_system_name()}")
print(f"是否为 Debian 系: {is_debian_based()}")
```

## 依赖要求

- Python 3.6+
- curl
- 系统对应工具：
  - Debian 系：`aptss` (星火应用商店)
  - 全平台：`apm` (APM 琥珀软件包)

## 搜索匹配字段

搜索时会匹配以下字段：

- 应用名称 (Name)
- 包名 (Pkgname)
- 描述 (More)
- 标签 (Tags)
- 作者 (Author)

## 错误处理

所有函数都返回 `(成功标志, 消息)` 元组：

```python
success, message = install("some-package")
if success:
    print(f"成功: {message}")
else:
    print(f"失败: {message}")
```

## 注意事项

1. 安装/卸载操作需要 root 权限（函数会自动使用 sudo）
2. 搜索结果按分类返回，可能包含多个应用
3. 建议在搜索时指定分类以提高性能
4. 网络不稳定时 API 调用可能失败，请做好错误处理
