import requests
from crypto_utils import generate_mm_cookie

cookies = {
    'MM_mq4qQammP3BA4': 'ZmE0NTAwNTRlNmQyN2M3YXxBVLm7faCrByHcExaBZAEDkjxLCHrRrFa4pfRd0tkP7mjt6Asm8iuxMTSreHLa6A',
    'session': "eyJWYWxpZGF0ZU51bSI6eyIgYiI6Ik56QXpaVGRtTmpFdFptTm1NQzB4TVdZd0xXSmxPV1V0TURnNU5HVm1ZbVJpTkRsbSJ9fQ.HFyyTQ.fxETKNWffHnNZSl9FV_oZrMHj14;",
    'MM_1xL8nvQydGCE4': generate_mm_cookie(),
}
headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'zh-CN,zh;q=0.9',
    'cache-control': 'max-age=0',
    'origin': 'https://www.cfdi.org.cn',
    'priority': 'u=0, i',
    'referer': 'https://www.cfdi.org.cn/cfdi/index?module=A004&m1=10&m2=&nty=STA024&tcode=STA026&flid=4',
    'sec-ch-ua': '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
    # 'cookie': 'MM_mq4qQammP3BA4=ZmE0NTAwNTRlNmQyN2M3YXxBVLm7faCrByHcExaBZAEDkjxLCHrRrFa4pfRd0tkP7mjt6Asm8iuxMTSreHLa6A; session=eyJWYWxpZGF0ZU51bSI6eyIgYiI6Ik56QXpaVGRtTmpFdFptTm1NQzB4TVdZd0xXSmxPV1V0TURnNU5HVm1ZbVJpTkRsbSJ9fQ.HFyyTQ.fxETKNWffHnNZSl9FV_oZrMHj14; MM_1xL8nvQydGCE4=MnE0Zlg2Z0prVDA5dDk2MX8pSvSuFU2MrY92Ack3mi3Zdv5bfAL/ngiZPYseW91sz5Hwya3xWKliXePe0B7qU2pNFpeOL6ES61YdQ9JB2n9zAJSzPF9W4l0Pyhanza3giBhC8w9/NUW5lwknPbd1pWRGeaphoNxwvVdeKP2PZtPD6JqhGOWJYUQFMlD894+Fo7dvNn2qWdeF/7AWJh46idpI7WZ3wzEDyCSF9T7ywfc=',
}

params = {
    'module': 'A004',
    'm1': '10',
    'm2': '',
    'nty': 'STA024',
    'tcode': 'STA026',
    'flid': '4',
}

files = [
    ('nty', (None, 'STA024')),
    ('wd', (None, '')),
    ('name', (None, 'default')),
    ('pageNo', (None, '1')),
    ('cur_page', (None, '1')),
    ('total_pages', (None, '227')),
    ('iTotal_length', (None, '1133')),
    ('module', (None, 'A004')),
    ('flid', (None, '4')),
    ('part', (None, 'default')),
    ('m1', (None, '10')),
    ('tcode', (None, 'STA026')),
    ('m2', (None, '')),
    ('pk', (None, '')),
    ('wdqu', (None, '')),
    ('module', (None, 'A004')),
    ('nty', (None, 'STA024')),
    ('tcode', (None, 'STA026')),
]

response = requests.post('https://www.cfdi.org.cn/cfdi/index', params=params, headers=headers, cookies=cookies,files=files).content.decode('utf-8')
with open("response.html", "w", encoding="utf-8") as f:
    f.write(response)
