#!/usr/bin/env python3
"""
Commit Anti-Poetry Generator - CLI 入口
"""

import argparse
import sys
from pathlib import Path


def parse_arguments():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(
        description='将代码提交信息转化为"反诗歌"（无意义、混乱的文本）',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
示例:
  python -m src.main --repo user/repo --owner user
  python -m src.main --repo user/repo --output anti-poetry.txt
  python -m src.main --repo user/repo --format json
        '''
    )

    parser.add_argument(
        '--repo',
        required=True,
        help='仓库名称（格式：owner/repo）'
    )

    parser.add_argument(
        '--owner',
        help='仓库所有者（可选，如果 --repo 包含所有者则不需要）'
    )

    parser.add_argument(
        '--output',
        help='输出文件路径（可选，默认输出到标准输出）'
    )

    parser.add_argument(
        '--format',
        choices=['text', 'json', 'html'],
        default='text',
        help='输出格式（默认：text）'
    )

    parser.add_argument(
        '--token',
        help='GitHub API Token（可选，用于提高速率限制）'
    )

    parser.add_argument(
        '--config',
        help='配置文件路径（可选）'
    )

    parser.add_argument(
        '--limit',
        type=int,
        default=10,
        help='获取的提交数量限制（默认：10）'
    )

    return parser.parse_args()


def validate_arguments(args):
    """验证命令行参数"""
    if not args.repo and not args.owner:
        print("错误：必须提供 --repo 或 --owner 参数", file=sys.stderr)
        return False

    if args.repo and '/' not in args.repo:
        print("错误：--repo 参数格式应为 owner/repo", file=sys.stderr)
        return False

    if args.limit < 1:
        print("错误：--limit 必须大于 0", file=sys.stderr)
        return False

    return True


def main():
    """主函数"""
    args = parse_arguments()

    if not validate_arguments(args):
        sys.exit(1)

    print(f"参数解析成功：")
    print(f"  仓库: {args.repo or args.owner}")
    print(f"  输出: {args.output or '标准输出'}")
    print(f"  格式: {args.format}")
    print(f"  Token: {'已提供' if args.token else '未提供'}")
    print(f"  限制: {args.limit} 条提交")

    # TODO: 实现实际的生成逻辑
    print("\n提示：当前版本仅实现 CLI 框架，实际生成功能将在后续任务中实现。")

    return 0


if __name__ == '__main__':
    sys.exit(main())