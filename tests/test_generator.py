#!/usr/bin/env python3
"""
generator.py 单元测试
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
from src.generator import AntiPoetryGenerator
from src.text_randomizer import TextRandomizer


class TestAntiPoetryGenerator(unittest.TestCase):
    """AntiPoetryGenerator 测试类"""

    def setUp(self):
        """测试前准备"""
        self.generator = AntiPoetryGenerator()

    def tearDown(self):
        """测试后清理"""
        self.generator.close()

    def test_generate(self):
        """测试生成反诗歌"""
        # Mock GitHub API
        mock_commits = [
            {
                'commit': {
                    'message': 'fix bug',
                    'author': {'name': 'Alice', 'date': '2024-01-01'}
                }
            },
            {
                'commit': {
                    'message': 'update add',
                    'author': {'name': 'Bob', 'date': '2024-01-02'}
                }
            }
        ]

        with patch.object(self.generator.github_client, 'get_repo_commits', return_value=mock_commits):
            result = self.generator.generate('owner', 'repo', limit=2)

            # 验证结果数量
            self.assertEqual(len(result), 2)

            # 验证每个结果包含必要字段
            for item in result:
                self.assertIn('original', item)
                self.assertIn('randomized', item)
                self.assertIn('author', item)
                self.assertIn('date', item)

    def test_generate_with_options(self):
        """测试带选项的生成"""
        mock_commits = [
            {
                'commit': {
                    'message': 'fix bug',
                    'author': {'name': 'Alice', 'date': '2024-01-01'}
                }
            }
        ]

        with patch.object(self.generator.github_client, 'get_repo_commits', return_value=mock_commits):
            result = self.generator.generate(
                'owner', 'repo',
                shuffle=True,
                replace=True,
                add_fillers=True,
                filler_count=2
            )

            # 验证结果
            self.assertEqual(len(result), 1)
            self.assertNotEqual(result[0]['original'], result[0]['randomized'])

    def test_generate_to_file(self):
        """测试生成到文件"""
        mock_commits = [
            {
                'commit': {
                    'message': 'fix bug',
                    'author': {'name': 'Alice', 'date': '2024-01-01'}
                }
            }
        ]

        with patch.object(self.generator.github_client, 'get_repo_commits', return_value=mock_commits):
            with patch('src.formatter.Formatter') as mock_formatter:
                mock_formatter_instance = MagicMock()
                mock_formatter.return_value = mock_formatter_instance
                mock_formatter_instance.format.return_value = "test output"

                self.generator.generate_to_file('owner', 'repo', 'output.txt', format='text')

                # 验证格式化器被调用
                mock_formatter_instance.format.assert_called_once()

    def test_context_manager(self):
        """测试上下文管理器"""
        with AntiPoetryGenerator() as gen:
            self.assertIsNotNone(gen.github_client)

        # 退出上下文后，客户端应该被关闭
        gen.github_client.close()


if __name__ == '__main__':
    unittest.main()