#!/usr/bin/env python3
"""
GitHub API 客户端
"""

import requests
from typing import List, Dict, Optional
from datetime import datetime


class GitHubClient:
    """GitHub API 客户端"""

    BASE_URL = "https://api.github.com"
    RATE_LIMIT_HEADER = "X-RateLimit-Remaining"
    RATE_LIMIT_RESET_HEADER = "X-RateLimit-Reset"

    def __init__(self, token: Optional[str] = None):
        """
        初始化 GitHub 客户端

        Args:
            token: GitHub API Token（可选）
        """
        self.token = token
        self.session = requests.Session()

        if token:
            self.session.headers.update({
                'Authorization': f'token {token}',
                'Accept': 'application/vnd.github.v3+json'
            })

    def get_repo_commits(
        self,
        owner: str,
        repo: str,
        limit: int = 10
    ) -> List[Dict]:
        """
        获取仓库的提交信息

        Args:
            owner: 仓库所有者
            repo: 仓库名称
            limit: 获取的提交数量限制

        Returns:
            提交信息列表

        Raises:
            ValueError: 参数无效
            requests.RequestException: API 请求失败
        """
        if not owner or not repo:
            raise ValueError("owner 和 repo 参数不能为空")

        if limit < 1:
            raise ValueError("limit 必须大于 0")

        commits = []
        page = 1
        per_page = min(limit, 100)  # GitHub API 最多返回 100 条

        while len(commits) < limit:
            params = {
                'per_page': per_page,
                'page': page
            }

            try:
                url = f"{self.BASE_URL}/repos/{owner}/{repo}/commits"
                response = self.session.get(url, params=params)

                # 检查速率限制
                self._check_rate_limit(response)

                response.raise_for_status()

                data = response.json()
                if not data:
                    break

                commits.extend(data)

                if len(commits) >= limit:
                    commits = commits[:limit]

                page += 1

            except requests.HTTPError as e:
                if e.response.status_code == 404:
                    raise ValueError(f"仓库 {owner}/{repo} 不存在")
                elif e.response.status_code == 403:
                    raise ValueError("API 速率限制已达到，请稍后再试或使用 token")
                else:
                    raise requests.RequestException(f"获取提交信息失败: {e}")

        return commits

    def _check_rate_limit(self, response: requests.Response):
        """
        检查速率限制

        Args:
            response: API 响应对象

        Raises:
            ValueError: 速率限制已达到
        """
        remaining = response.headers.get(self.RATE_LIMIT_HEADER, '0')

        if remaining == '0':
            reset_time = int(response.headers.get(self.RATE_LIMIT_RESET_HEADER, 0))
            reset_datetime = datetime.fromtimestamp(reset_time)
            raise ValueError(
                f"API 速率限制已达到，将在 {reset_datetime} 重置"
            )

    def get_commit_message(self, commit: Dict) -> str:
        """
        从提交信息字典中提取消息

        Args:
            commit: 提交信息字典

        Returns:
            提交消息
        """
        return commit.get('commit', {}).get('message', '').strip()

    def get_commit_author(self, commit: Dict) -> str:
        """
        从提交信息字典中提取作者信息

        Args:
            commit: 提交信息字典

        Returns:
            作者信息
        """
        author = commit.get('commit', {}).get('author', {})
        return author.get('name', 'Unknown')

    def get_commit_date(self, commit: Dict) -> str:
        """
        从提交信息字典中提取提交日期

        Args:
            commit: 提交信息字典

        Returns:
            提交日期
        """
        author = commit.get('commit', {}).get('author', {})
        return author.get('date', '')

    def close(self):
        """关闭会话"""
        self.session.close()

    def __enter__(self):
        """支持上下文管理器"""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """支持上下文管理器"""
        self.close()