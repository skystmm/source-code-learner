#!/usr/bin/env python3
"""
项目结构分析脚本
快速扫描项目目录，生成结构概览
"""

import os
import sys
from pathlib import Path
from collections import Counter
import json

def analyze_project(project_path: str, max_depth: int = 3) -> dict:
    """分析项目结构"""
    project = Path(project_path)
    
    if not project.exists():
        return {"error": f"Project not found: {project_path}"}
    
    result = {
        "path": str(project),
        "name": project.name,
        "structure": {},
        "file_types": Counter(),
        "entry_files": [],
        "core_dirs": [],
        "dependencies": {}
    }
    
    # 扫描目录结构
    for root, dirs, files in os.walk(project):
        depth = Path(root).relative_to(project).parts
        
        if len(depth) > max_depth:
            dirs.clear()  # 停止深入
            continue
        
        # 过滤隐藏目录
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        
        # 统计文件类型
        for f in files:
            ext = Path(f).suffix.lower()
            result["file_types"][ext] += 1
    
    # 识别入口文件
    entry_candidates = ['main.py', 'index.js', 'app.py', 'main.ts', 'index.ts', 'server.py']
    for root, dirs, files in os.walk(project):
        for f in files:
            if f in entry_candidates:
                rel_path = Path(root).relative_to(project) / f
                result["entry_files"].append(str(rel_path))
    
    # 识别核心目录
    core_candidates = ['src', 'core', 'lib', 'app', 'main', 'engine', 'services']
    for root, dirs, files in os.walk(project):
        for d in dirs:
            if d.lower() in core_candidates:
                rel_path = Path(root).relative_to(project) / d
                result["core_dirs"].append(str(rel_path))
    
    # 尝试读取依赖文件
    dep_files = {
        'python': ['requirements.txt', 'pyproject.toml', 'setup.py'],
        'node': ['package.json'],
        'rust': ['Cargo.toml']
    }
    
    for lang, files in dep_files.items():
        for f in files:
            dep_path = project / f
            if dep_path.exists():
                result["dependencies"][lang] = str(dep_path)
    
    return result

def format_output(result: dict) -> str:
    """格式化输出"""
    if "error" in result:
        return f"❌ {result['error']}"
    
    lines = []
    lines.append(f"# 项目结构分析: {result['name']}")
    lines.append(f"\n路径: {result['path']}")
    
    # 文件类型统计
    lines.append("\n## 文件类型分布")
    for ext, count in result["file_types"].most_common(10):
        ext_name = ext if ext else "无扩展名"
        lines.append(f"- {ext_name}: {count} 个")
    
    # 入口文件
    if result["entry_files"]:
        lines.append("\n## 入口文件")
        for f in result["entry_files"]:
            lines.append(f"- `{f}`")
    
    # 核心目录
    if result["core_dirs"]:
        lines.append("\n## 核心目录")
        for d in result["core_dirs"]:
            lines.append(f"- `{d}/`")
    
    # 依赖文件
    if result["dependencies"]:
        lines.append("\n## 依赖配置")
        for lang, path in result["dependencies"].items():
            lines.append(f"- {lang}: `{path}`")
    
    return "\n".join(lines)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_structure.py <project_path>")
        sys.exit(1)
    
    project_path = sys.argv[1]
    result = analyze_project(project_path)
    print(format_output(result))