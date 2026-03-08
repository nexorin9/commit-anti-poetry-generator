#!/usr/bin/env python3
"""
文本随机化引擎
"""

import random
from typing import List, Dict, Optional


class TextRandomizer:
    """文本随机化引擎"""

    # 技术术语替换字典
    TECHNICAL_TERMS = {
        'fix': 'quantum',
        'bug': 'neural',
        'update': 'cyber',
        'add': 'matrix',
        'remove': 'void',
        'refactor': 'flux',
        'optimize': 'hyper',
        'test': 'quantum',
        'deploy': 'neural',
        'merge': 'flux',
        'commit': 'cyber',
        'push': 'matrix',
        'pull': 'void',
        'feature': 'quantum',
        'fix': 'hyper',
        'chore': 'neural',
        'docs': 'cyber',
        'style': 'matrix',
        'refactor': 'flux',
        'perf': 'quantum',
        'test': 'neural',
        'build': 'cyber',
        'ci': 'matrix',
        'revert': 'void',
        'hotfix': 'hyper',
    }

    # 无意义填充词
    FILLERS = [
        'quantum', 'neural', 'cyber', 'matrix', 'flux', 'hyper',
        'void', 'digital', 'virtual', 'augmented', 'synthetic',
        'algorithmic', 'computational', 'data-driven', 'intelligent',
        'automated', 'robotic', 'mechanical', 'electronic', 'digital'
    ]

    def __init__(self, shuffle_probability: float = 0.7, replace_probability: float = 0.5):
        """
        初始化文本随机化引擎

        Args:
            shuffle_probability: 单词打乱概率（0-1）
            replace_probability: 术语替换概率（0-1）
        """
        self.shuffle_probability = shuffle_probability
        self.replace_probability = replace_probability

    def shuffle_words(self, text: str) -> str:
        """
        打乱单词顺序

        Args:
            text: 原始文本

        Returns:
            打乱后的文本
        """
        words = text.split()

        if len(words) < 2:
            return text

        if random.random() < self.shuffle_probability:
            random.shuffle(words)
            return ' '.join(words)

        return text

    def replace_terms(self, text: str) -> str:
        """
        替换技术术语

        Args:
            text: 原始文本

        Returns:
            替换后的文本
        """
        words = text.split()

        for i, word in enumerate(words):
            if random.random() < self.replace_probability:
                # 检查是否是技术术语
                lower_word = word.lower()
                if lower_word in self.TECHNICAL_TERMS:
                    words[i] = self.TECHNICAL_TERMS[lower_word]

        return ' '.join(words)

    def add_fillers(self, text: str, count: int = 3) -> str:
        """
        添加无意义填充词

        Args:
            text: 原始文本
            count: 添加的填充词数量

        Returns:
            添加填充词后的文本
        """
        if count <= 0:
            return text

        filler_words = random.sample(self.FILLERS, min(count, len(self.FILLERS)))

        # 在随机位置插入填充词
        result = []
        for word in text.split():
            result.append(word)
            if random.random() < 0.3:  # 30% 概率在单词后添加填充词
                result.append(random.choice(filler_words))

        return ' '.join(result)

    def randomize(
        self,
        text: str,
        shuffle: bool = True,
        replace: bool = True,
        add_fillers: bool = True,
        filler_count: int = 3
    ) -> str:
        """
        随机化文本

        Args:
            text: 原始文本
            shuffle: 是否打乱单词顺序
            replace: 是否替换技术术语
            add_fillers: 是否添加填充词
            filler_count: 填充词数量

        Returns:
            随机化后的文本
        """
        result = text

        if shuffle:
            result = self.shuffle_words(result)

        if replace:
            result = self.replace_terms(result)

        if add_fillers:
            result = self.add_fillers(result, filler_count)

        return result

    def randomize_multiple(self, texts: List[str], **kwargs) -> List[str]:
        """
        随机化多个文本

        Args:
            texts: 文本列表
            **kwargs: 传递给 randomize 的参数

        Returns:
            随机化后的文本列表
        """
        return [self.randomize(text, **kwargs) for text in texts]

    def get_config(self) -> Dict:
        """
        获取当前配置

        Returns:
            配置字典
        """
        return {
            'shuffle_probability': self.shuffle_probability,
            'replace_probability': self.replace_probability,
            'fillers': self.FILLERS,
            'technical_terms': self.TECHNICAL_TERMS
        }

    def set_config(self, shuffle_probability: Optional[float] = None,
                   replace_probability: Optional[float] = None):
        """
        设置配置

        Args:
            shuffle_probability: 单词打乱概率
            replace_probability: 术语替换概率
        """
        if shuffle_probability is not None:
            self.shuffle_probability = shuffle_probability

        if replace_probability is not None:
            self.replace_probability = replace_probability