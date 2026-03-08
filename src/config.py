#!/usr/bin/env python3
"""
配置文件解析器
"""

import yaml
from typing import Dict, Any, Optional
from pathlib import Path


class Config:
    """配置管理器"""

    DEFAULT_CONFIG = {
        'github': {
            'token': '',
            'rate_limit': 100
        },
        'randomization': {
            'shuffle_probability': 0.7,
            'replace_probability': 0.5,
            'add_fillers': True,
            'filler_count': 3,
            'custom_fillers': [
                'quantum', 'neural', 'cyber', 'matrix', 'flux',
                'hyper', 'void', 'digital', 'virtual', 'augmented'
            ],
            'custom_replacements': {
                'fix': 'quantum', 'bug': 'neural', 'update': 'cyber',
                'add': 'matrix', 'remove': 'void', 'refactor': 'flux',
                'optimize': 'hyper', 'test': 'quantum', 'deploy': 'neural',
                'merge': 'flux', 'commit': 'cyber', 'push': 'matrix',
                'pull': 'void', 'feature': 'quantum', 'chore': 'neural',
                'docs': 'cyber', 'style': 'matrix', 'perf': 'quantum',
                'build': 'cyber', 'ci': 'matrix', 'revert': 'void',
                'hotfix': 'hyper'
            }
        },
        'output': {
            'format': 'text',
            'show_original': True,
            'show_author': True,
            'show_date': True,
            'encoding': 'utf-8'
        },
        'general': {
            'default_limit': 10,
            'debug': False
        }
    }

    def __init__(self, config_path: Optional[str] = None):
        """
        初始化配置管理器

        Args:
            config_path: 配置文件路径（可选）
        """
        self.config = self.DEFAULT_CONFIG.copy()

        if config_path:
            self.load_from_file(config_path)

    def load_from_file(self, config_path: str) -> bool:
        """
        从文件加载配置

        Args:
            config_path: 配置文件路径

        Returns:
            是否加载成功
        """
        try:
            path = Path(config_path)

            if not path.exists():
                print(f"警告：配置文件 {config_path} 不存在，使用默认配置")
                return False

            with open(path, 'r', encoding='utf-8') as f:
                file_config = yaml.safe_load(f)

            if file_config:
                self.config = self._merge_config(self.config, file_config)

            return True

        except yaml.YAMLError as e:
            print(f"错误：配置文件解析失败: {e}")
            return False
        except Exception as e:
            print(f"错误：加载配置文件失败: {e}")
            return False

    def _merge_config(self, base: Dict, override: Dict) -> Dict:
        """
        合并配置字典

        Args:
            base: 基础配置
            override: 覆盖配置

        Returns:
            合并后的配置
        """
        result = base.copy()

        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._merge_config(result[key], value)
            else:
                result[key] = value

        return result

    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置值

        Args:
            key: 配置键（支持点号分隔的嵌套键）
            default: 默认值

        Returns:
            配置值
        """
        keys = key.split('.')
        value = self.config

        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default

        return value

    def set(self, key: str, value: Any):
        """
        设置配置值

        Args:
            key: 配置键（支持点号分隔的嵌套键）
            value: 配置值
        """
        keys = key.split('.')
        config = self.config

        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]

        config[keys[-1]] = value

    def get_github_config(self) -> Dict[str, Any]:
        """获取 GitHub 配置"""
        return self.config.get('github', {})

    def get_randomization_config(self) -> Dict[str, Any]:
        """获取随机化配置"""
        return self.config.get('randomization', {})

    def get_output_config(self) -> Dict[str, Any]:
        """获取输出配置"""
        return self.config.get('output', {})

    def get_general_config(self) -> Dict[str, Any]:
        """获取通用配置"""
        return self.config.get('general', {})

    def validate(self) -> bool:
        """
        验证配置

        Returns:
            配置是否有效
        """
        # 验证概率参数
        shuffle_prob = self.get('randomization.shuffle_probability', 0.7)
        replace_prob = self.get('randomization.replace_probability', 0.5)

        if not (0 <= shuffle_prob <= 1):
            print("错误：shuffle_probability 必须在 0-1 之间")
            return False

        if not (0 <= replace_prob <= 1):
            print("错误：replace_probability 必须在 0-1 之间")
            return False

        # 验证填充词数量
        filler_count = self.get('randomization.filler_count', 3)
        if filler_count < 0:
            print("错误：filler_count 不能为负数")
            return False

        # 验证默认限制
        default_limit = self.get('general.default_limit', 10)
        if default_limit < 1:
            print("错误：default_limit 必须大于 0")
            return False

        return True

    def to_dict(self) -> Dict[str, Any]:
        """
        获取配置字典

        Returns:
            配置字典
        """
        return self.config.copy()