"""
加密工具模块 - 用于生成 MM_1xL8nvQydGCE4 cookie
"""
import random
from Crypto.Cipher import AES
import base64
import time


def generate_mm_cookie():
    """
    生成 MM_1xL8nvQydGCE4 cookie 的加密值

    Returns:
        str: Base64 编码的加密字符串
    """
    # 生成当前时间戳（毫秒级）
    timestamp = int(time.time() * 1000)

    # 使用动态时间戳构建 input_str
    input_str = f"ts={timestamp}&fp=c6471c32eef1f8eff4852bfc19445f50&device=PC&engine=Blink&version=144.0.0.0&browser=Chrome&os=Mac OS 10.15.7&botd=-1&kd=0&mc=0&mv=0"

    # f - 密钥
    J = "ZmE0NTAwNTRlNmQyN2M3YXxBVLm7faCr"
    f = J.encode('utf-8')

    # e - 随机16字符
    char_pool = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    e = ''.join(random.choice(char_pool) for _ in range(16))

    # n - IV (初始化向量)
    n = e.encode('utf-8')

    # d - 原始数据
    d_bytes = input_str.encode('utf-8')

    # PKCS#7 填充
    def pkcs7_padding(data, block_size=16):
        """PKCS#7 填充"""
        padding_len = block_size - (len(data) % block_size)
        padding = bytes([padding_len] * padding_len)
        return data + padding

    d = pkcs7_padding(d_bytes)

    # AES-CBC 加密
    cipher = AES.new(f, AES.MODE_CBC, n)
    a = cipher.encrypt(d)

    # 合并 IV 和密文
    r = bytearray(len(n) + len(d))
    r[0:len(n)] = n
    r[len(n):len(n)+len(a)] = a

    # 转换为字符并 Base64 编码
    e_str = ''.join(chr(byte) for byte in r)
    result = base64.b64encode(e_str.encode('latin1')).decode('ascii')

    return result


if __name__ == '__main__':
    # 测试
    cookie_value = generate_mm_cookie()
    print(f"生成的 cookie 值: {cookie_value}")