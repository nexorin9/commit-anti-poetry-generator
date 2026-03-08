#!/usr/bin/env python3
"""
反诗歌生成器
"""

from typing import List, Dict, Optional
from .github_client import GitHubClient
from .text_randomizer import TextRandomizer


class AntiPoetryGenerator:
    """反诗歌生成器"""

    def __init__(
        self,
        github_token: Optional[str] = None,
        shuffle_probability: float = 0.7,
        replace_probability: float = 0.5
    ):
        """
        初始化反诗歌生成器

        Args:
            github_token: GitHub API Token
            shuffle_probability: 单词打乱概率
            replace_probability: 术语替换概率
        """
        self.github_client = GitHubClient(github_token)
        self.text_randomizer = TextRandomizer(
            shuffle_probability,
            replace_probability
        )

    def generate(
        self,
        owner: str,
        repo: str,
        limit: int = 10,
        shuffle: bool = True,
        replace: bool = True,
        add_fillers: bool = True,
        filler_count: int = 3
    ) -> List[Dict]:
        """
        生成反诗歌

        Args:
            owner: 仓库所有者
            repo: 仓库名称
            limit: 提交数量限制
            shuffle: 是否打乱单词顺序
            replace: 是否替换技术术语
            add_fillers: 是否添加填充词
            filler_count: 填充词数量

        Returns:
            反诗歌列表
        """
        # 获取提交信息
        commits = self.github_client.get_repo_commits(owner, repo, limit)

        # 随机化提交信息
        anti_poetry = []
        for commit in commits:
            original_message = self.github_client.get_commit_message(commit)
            author = self.github_client.get_commit_author(commit)
            date = self.github_client.get_commit_date(commit)

            # 随机化消息
            randomized_message = self.text_randomizer.randomize(
                original_message,
                shuffle=shuffle,
                replace=replace,
                add_fillers=add_fillers,
                filler_count=filler_count
            )

            anti_poetry.append({
                'original': original_message,
                'randomized': randomized_message,
                'author': author,
                'date': date
            })

        return anti_poetry

    def generate_to_file(
        self,
        owner: str,
        repo: str,
        output_path: str,
        format: str = 'text',
        **kwargs
    ):
        """
        生成反诗歌并输出到文件

        Args:
            owner: 仓库所有者
            repo: 仓库名称
            output_path: 输出文件路径
            format: 输出格式（text、json、html）
            **kwargs: 传递给 generate 的参数
        """
        from .formatter import Formatter

        # 生成反诗歌
        anti_poetry = self.generate(owner, repo, **kwargs)

        # 格式化输出
        formatter = Formatter()
        content = formatter.format(anti_poetry, format)

        # 写入文件
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)

    def close(self):
        """关闭 GitHub 客户端"""
        self.github_client.close()

    def __enter__(self):
        """支持上下文管理器"""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """支持上下文管理器"""
        self.close()