import requests
from lxml import etree
import csv
import time
from crypto_utils import generate_mm_cookie

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'zh-CN,zh;q=0.9',
    'cache-control': 'max-age=0',
    'origin': 'https://www.cfdi.org.cn',
    'priority': 'u=0, i',
    'sec-ch-ua': '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
}


type_dict = {
    "化学药品研制、生产现场检查核查": {
        "fid": 4,
        "last_page": 227,
        "iTotal_length": 1133
    },
    # "中药研制、生产现场检查核查": {
    #     "fid": 5,
    #     "last_page": 52,
    #     "iTotal_length": 257
    # },
}


def build_files(page_no, cur_page, fid, total_pages, iTotal_length):
    """构建动态files参数"""
    return [
        ('nty', (None, 'STA024')),
        ('wd', (None, '')),
        ('name', (None, 'default')),
        ('pageNo', (None, str(page_no))),
        ('cur_page', (None, str(cur_page))),
        ('total_pages', (None, str(total_pages))),
        ('iTotal_length', (None, str(iTotal_length))),
        ('module', (None, 'A004')),
        ('flid', (None, str(fid))),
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


def parse_html(html_content, category):
    """解析HTML内容，提取数据"""
    tree = etree.HTML(html_content)
    data_list = []

    # 查找所有的page-rep-list
    rep_lists = tree.xpath('//div[@class="page-rep-list"]')

    for rep in rep_lists:
        item = {
            'category': category,
            'title': '',
            'date': '',
            'consultation': '',
            'reply': ''
        }

        # 提取标题
        title_node = rep.xpath('.//div[@class="que-info"]//a')
        if title_node:
            item['title'] = title_node[0].text.strip() if title_node[0].text else ''

        # 提取日期
        date_node = rep.xpath('.//div[@class="que-info"]//span[last()]')
        if date_node:
            item['date'] = date_node[0].text.strip() if date_node[0].text else ''

        # 提取咨询内容和回复
        que_titles = rep.xpath('.//div[@class="que-title"]')
        for que_title in que_titles:
            text = que_title.text.strip() if que_title.text else ''
            # 获取完整文本内容（包括子节点的文本）
            full_text = ''.join(que_title.itertext()).strip()

            if text.startswith('咨询内容：'):
                item['consultation'] = full_text.replace('咨询内容：', '', 1).strip()
            elif text.startswith('回复：'):
                item['reply'] = full_text.replace('回复：', '', 1).strip()

        data_list.append(item)

    return data_list


def save_to_csv(data_list, filename):
    """保存数据到CSV文件"""
    if not data_list:
        return

    # 判断文件是否存在，决定是否写入表头
    file_exists = False
    try:
        with open(filename, 'r', encoding='utf-8-sig') as f:
            file_exists = True
    except:
        pass

    with open(filename, 'a', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['category', 'title', 'date', 'consultation', 'reply'])

        if not file_exists:
            writer.writeheader()

        writer.writerows(data_list)


def crawl_category(category_name, category_info):
    """爬取单个类别的所有数据"""
    fid = category_info['fid']
    last_page = category_info['last_page']
    iTotal_length = category_info['iTotal_length']

    print(f'\n开始爬取类别: {category_name}, fid={fid}, 共{last_page}页')

    all_data = []

    for page in range(69, last_page + 1):
        try:
            print(f'正在爬取第 {page}/{last_page} 页...')

            # 构建参数
            params = {
                'module': 'A004',
                'm1': '10',
                'm2': '',
                'nty': 'STA024',
                'tcode': 'STA026',
                'flid': str(fid),
            }

            # 构建files数据
            files = build_files(
                page_no=page,
                cur_page=page,
                fid=fid,
                total_pages=last_page,
                iTotal_length=iTotal_length
            )
            print(files)
            # 动态生成 MM_1xL8nvQydGCE4 cookie
            mm_cookie_value = generate_mm_cookie()

            cookies = {
                'MM_mq4qQammP3BA4': 'ZmE0NTAwNTRlNmQyN2M3YXxBVLm7faCrByHcExaBZAEDkjxLCHrRrFa4pfRd0tkP7mjt6Asm8iuxMTSreHLa6A',
                'session': "eyJWYWxpZGF0ZU51bSI6eyIgYiI6Ik56QXpaVGRtTmpFdFptTm1NQzB4TVdZd0xXSmxPV1V0TURnNU5HVm1ZbVJpTkRsbSJ9fQ.HFyyTQ.fxETKNWffHnNZSl9FV_oZrMHj14;",
                'MM_1xL8nvQydGCE4': mm_cookie_value,
            }
            # 发送请求
            response = requests.post(
                'https://www.cfdi.org.cn/cfdi/index',
                params=params,
                headers=headers,
                cookies=cookies,
                files=files,
                timeout=30
            )
            if response.status_code == 200:
                # 解析HTML
                data_list = parse_html(response.text, category_name)

                if data_list:
                    all_data.extend(data_list)
                    print(f'  本页提取到 {len(data_list)} 条数据')

                    # 每页都保存一次，防止数据丢失
                    save_to_csv(data_list, '药品监管数据.csv')
                else:
                    print(f'  本页没有数据，可能已经到达最后一页')
                    break
            else:
                print(f'  请求失败，状态码: {response.status_code}')
                break

            # 延迟，避免请求过快
            time.sleep(1)

        except Exception as e:
            print(f'  第{page}页爬取出错: {str(e)}')
            continue

    print(f'类别 {category_name} 爬取完成，共获取 {len(all_data)} 条数据')
    return all_data


def main():
    """主函数"""
    csv_filename = '药品监管数据.csv'

    # # 清空或创建新的CSV文件
    # with open(csv_filename, 'w', encoding='utf-8-sig', newline='') as f:
    #     writer = csv.DictWriter(f, fieldnames=['category', 'title', 'date', 'consultation', 'reply'])
    #     writer.writeheader()

    print('='*60)
    print('开始爬取药品监管数据')
    print('='*60)

    total_data = []

    # 循环处理每个类别
    for category_name, category_info in type_dict.items():
        try:
            data = crawl_category(category_name, category_info)
            total_data.extend(data)
        except Exception as e:
            print(f'爬取类别 {category_name} 时出错: {str(e)}')
            continue

    print('\n' + '='*60)
    print(f'所有数据爬取完成！共获取 {len(total_data)} 条数据')
    print(f'数据已保存到: {csv_filename}')
    print('='*60)


if __name__ == '__main__':
    main()