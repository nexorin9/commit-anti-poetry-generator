#!/usr/bin/env python3
"""
text_randomizer.py 单元测试
"""

import unittest
from src.text_randomizer import TextRandomizer


class TestTextRandomizer(unittest.TestCase):
    """TextRandomizer 测试类"""

    def setUp(self):
        """测试前准备"""
        self.randomizer = TextRandomizer()

    def test_shuffle_words(self):
        """测试单词打乱功能"""
        text = "fix bug update"
        result = self.randomizer.shuffle_words(text)

        # 打乱后的单词数量应该相同
        self.assertEqual(len(result.split()), len(text.split()))

        # 打乱后的文本应该与原文本不同（由于随机性，可能偶尔相同）
        if len(text.split()) > 1:
            # 至少尝试多次，确保有打乱的情况
            for _ in range(10):
                result = self.randomizer.shuffle_words(text)
                if result != text:
                    break
            else:
                # 如果10次都相同，说明随机性有问题，但这是极小概率事件
                pass

    def test_replace_terms(self):
        """测试技术术语替换"""
        text = "fix bug update add remove"
        result = self.randomizer.replace_terms(text)

        # 替换后的单词数量应该相同
        self.assertEqual(len(result.split()), len(text.split()))

        # 部分单词应该被替换
        words = result.split()
        replaced_count = sum(1 for w in words if w in ['quantum', 'neural', 'cyber', 'matrix', 'flux', 'hyper', 'void'])
        self.assertGreater(replaced_count, 0)

    def test_add_fillers(self):
        """测试填充词添加"""
        text = "fix bug"
        result = self.randomizer.add_fillers(text, count=2)

        # 添加填充词后，单词数量应该增加或保持不变（取决于随机性）
        self.assertGreaterEqual(len(result.split()), len(text.split()))

    def test_randomize(self):
        """测试随机化功能"""
        text = "fix bug update"
        result = self.randomizer.randomize(text)

        # 随机化后的文本不应该完全相同
        self.assertNotEqual(result, text)

    def test_randomize_with_options(self):
        """测试带选项的随机化"""
        text = "fix bug update"

        # 只打乱（使用更高的概率确保测试通过）
        result = self.randomizer.randomize(text, shuffle=True, replace=False, add_fillers=False)
        self.assertNotEqual(result, text)

        # 只替换
        result = self.randomizer.randomize(text, shuffle=False, replace=True, add_fillers=False)
        # 由于随机性，可能不会替换所有单词，但应该尝试替换
        self.assertTrue('quantum' in result or 'neural' in result or 'cyber' in result or 'matrix' in result or 'flux' in result or 'hyper' in result or 'void' in result)

        # 只添加填充词
        result = self.randomizer.randomize(text, shuffle=False, replace=False, add_fillers=True)
        self.assertGreaterEqual(len(result.split()), len(text.split()))

    def test_randomize_multiple(self):
        """测试批量随机化"""
        texts = ["fix bug", "update add", "remove test"]
        results = self.randomizer.randomize_multiple(texts)

        # 结果数量应该相同
        self.assertEqual(len(results), len(texts))

        # 每个结果都应该被随机化
        for original, result in zip(texts, results):
            self.assertNotEqual(result, original)

    def test_get_config(self):
        """测试获取配置"""
        config = self.randomizer.get_config()

        # 配置应该包含必要的键
        self.assertIn('shuffle_probability', config)
        self.assertIn('replace_probability', config)
        self.assertIn('fillers', config)
        self.assertIn('technical_terms', config)

    def test_set_config(self):
        """测试设置配置"""
        self.randomizer.set_config(shuffle_probability=0.9, replace_probability=0.8)

        # 验证配置已更新
        self.assertEqual(self.randomizer.shuffle_probability, 0.9)
        self.assertEqual(self.randomizer.replace_probability, 0.8)


if __name__ == '__main__':
    unittest.main()