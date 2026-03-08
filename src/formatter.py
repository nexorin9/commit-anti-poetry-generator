#!/usr/bin/env python3
"""
输出格式化器
"""

import json
from typing import List, Dict
from datetime import datetime


class Formatter:
    """输出格式化器"""

    def format(self, anti_poetry: List[Dict], format: str = 'text') -> str:
        """
        格式化反诗歌输出

        Args:
            anti_poetry: 反诗歌列表
            format: 输出格式（text、json、html）

        Returns:
            格式化后的字符串
        """
        if format == 'json':
            return self.format_json(anti_poetry)
        elif format == 'html':
            return self.format_html(anti_poetry)
        else:
            return self.format_text(anti_poetry)

    def format_text(self, anti_poetry: List[Dict]) -> str:
        """
        格式化为文本输出

        Args:
            anti_poetry: 反诗歌列表

        Returns:
            文本格式的字符串
        """
        lines = []
        lines.append("=" * 80)
        lines.append("COMMIT ANTI-POETRY GENERATOR")
        lines.append("=" * 80)
        lines.append("")

        for i, item in enumerate(anti_poetry, 1):
            lines.append(f"[{i}] Author: {item['author']}")
            lines.append(f"Date: {item['date']}")
            lines.append("-" * 80)
            lines.append(f"Original: {item['original']}")
            lines.append(f"Anti-Poetry: {item['randomized']}")
            lines.append("")

        lines.append("=" * 80)
        lines.append(f"Total: {len(anti_poetry)} commits")
        lines.append("=" * 80)

        return '\n'.join(lines)

    def format_json(self, anti_poetry: List[Dict]) -> str:
        """
        格式化为 JSON 输出

        Args:
            anti_poetry: 反诗歌列表

        Returns:
            JSON 格式的字符串
        """
        return json.dumps(anti_poetry, ensure_ascii=False, indent=2)

    def format_html(self, anti_poetry: List[Dict]) -> str:
        """
        格式化为 HTML 输出

        Args:
            anti_poetry: 反诗歌列表

        Returns:
            HTML 格式的字符串
        """
        html = []
        html.append("<!DOCTYPE html>")
        html.append("<html lang='en'>")
        html.append("<head>")
        html.append("<meta charset='UTF-8'>")
        html.append("<title>Commit Anti-Poetry Generator</title>")
        html.append("<style>")
        html.append("body { font-family: Arial, sans-serif; max-width: 800px; margin: 50px auto; padding: 20px; }")
        html.append("h1 { color: #333; }")
        html.append(".commit { border: 1px solid #ddd; padding: 15px; margin-bottom: 20px; border-radius: 5px; }")
        html.append(".author { color: #666; font-size: 0.9em; }")
        html.append(".date { color: #999; font-size: 0.8em; }")
        html.append(".original { color: #888; }")
        html.append(".anti-poetry { color: #333; font-weight: bold; }")
        html.append("</style>")
        html.append("</head>")
        html.append("<body>")
        html.append("<h1>Commit Anti-Poetry Generator</h1>")
        html.append(f"<p>Total: {len(anti_poetry)} commits</p>")

        for i, item in enumerate(anti_poetry, 1):
            html.append("<div class='commit'>")
            html.append(f"<div class='author'>Author: {item['author']}</div>")
            html.append(f"<div class='date'>Date: {item['date']}</div>")
            html.append("<hr>")
            html.append(f"<div class='original'>Original: {item['original']}</div>")
            html.append(f"<div class='anti-poetry'>Anti-Poetry: {item['randomized']}</div>")
            html.append("</div>")

        html.append("</body>")
        html.append("</html>")

        return '\n'.join(html)

    def format_to_file(
        self,
        anti_poetry: List[Dict],
        output_path: str,
        format: str = 'text'
    ):
        """
        格式化并写入文件

        Args:
            anti_poetry: 反诗歌列表
            output_path: 输出文件路径
            format: 输出格式
        """
        content = self.format(anti_poetry, format)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)