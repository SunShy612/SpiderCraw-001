import random
from Crypto.Cipher import AES
import base64
import time

# 生成当前时间戳（毫秒级）
timestamp = int(time.time() * 1000)

# 使用动态时间戳构建 input_str
input_str = f"ts={timestamp}&fp=c6471c32eef1f8eff4852bfc19445f50&device=PC&engine=Blink&version=144.0.0.0&browser=Chrome&os=Mac OS 10.15.7&botd=-1&kd=0&mc=0&mv=0"

# f
J = "ZmE0NTAwNTRlNmQyN2M3YXxBVLm7faCr"
# 将 J 加密字符串转换为字节并输出
f = J.encode('utf-8')

# e
char_pool = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
# 使用random函数随机抽取16个字符拼接在一起
e = ''.join(random.choice(char_pool) for _ in range(16))

# n
n = e.encode('utf-8')

# d
d_bytes = input_str.encode('utf-8')
# PKCS#7 填充函数
def pkcs7_padding(data, block_size=16):
    """
    PKCS#7 填充
    :param data: 需要填充的字节数据
    :param block_size: 块大小，默认为 16 字节
    :return: 填充后的字节数据
    """
    padding_len = block_size - (len(data) % block_size)
    padding = bytes([padding_len] * padding_len)
    return data + padding
# 对 d_bytes 进行 PKCS#7 填充
d = pkcs7_padding(d_bytes)

# AES-CBC 加密
# 创建 AES cipher 对象：f 作为密钥，n 作为 IV，使用 CBC 模式
cipher = AES.new(f, AES.MODE_CBC, n)
# 加密数据 d，生成变量 a
a = cipher.encrypt(d)

# 创建 r：长度为 n.length + d.length 的字节数组
# 对应 JavaScript 的 Uint8Array(n.length + d.length)
r = bytearray(len(n) + len(d))
# 将 n 复制到 r 的开头位置（对应 JavaScript 的 r.set(n, 0)）
r[0:len(n)] = n
# 将 a 复制到 r 的 n.length 位置开始（对应 JavaScript 的 r.set(a, n.length)）
r[len(n):len(n)+len(a)] = a

# 将 r 的每个字节转换为字符（对应 JavaScript 的 String.fromCharCode()）
e_str = ''.join(chr(byte) for byte in r)
# 使用 btoa 进行 Base64 编码（对应 JavaScript 的 btoa()）
result = base64.b64encode(e_str.encode('latin1')).decode('ascii')

print(result)