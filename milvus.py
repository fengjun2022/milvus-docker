#!/usr/bin/env python3
"""
Milvus 认证使用示例 - 按官方文档简化版
"""

from pymilvus import MilvusClient


def main():
    print("=== Milvus 认证示例 ===")

    # 1. 使用默认的 root 用户连接 (密码是 'Milvus')
    print("1. 使用默认 root 用户连接...")
    client = MilvusClient(
        uri='http://localhost:29530',
        token="root:Milvus"  # 默认用户名:密码
    )
    print("✓ 连接成功")

    # 2. 创建新用户
    print("2. 创建新用户...")
    try:
        client.create_user(
            user_name="admin",
            password="qq3278440884"
        )
        print("✓ 用户 admin 创建成功")
    except Exception as e:
        if "already exists" in str(e):
            print("✓ 用户 admin 已存在")
        else:
            print(f"创建用户失败: {e}")

    # 3. 查看用户信息
    print("3. 查看用户信息...")
    user_info = client.describe_user("admin")
    print(f"用户信息: {user_info}")

    # 4. 列出所有用户
    print("4. 列出所有用户...")
    users = client.list_users()
    print(f"所有用户: {users}")



    # 6. 更新密码示例
    print("6. 更新密码...")
    try:
        client.update_password(
            user_name="root",
            old_password="Milvus",
            new_password="qq3278440884"
        )
        print("✓ 密码更新成功")

        # 用新密码连接
        client_updated = MilvusClient(
            uri="http://localhost:29530",
            token="root:qq3278440884"
        )
        print("✓ 新密码连接成功")

    except Exception as e:
        print(f"更新密码失败: {e}")




def test_connection():
    """测试连接"""
    try:
        print("测试 Milvus 认证连接...")

        # 使用默认 root 用户连接
        client = MilvusClient(
            uri='http://localhost:19530',
            token="admin:qq3278440884"
        )

        print("✓ 连接成功！")

        # 列出所有用户
        users = client.list_users()
        print(f"现有用户: {users}")


    except Exception as e:
        print(f"✗ 连接失败: {e}")
        return False





if __name__ == "__main__":
    main()
    # test_connection()