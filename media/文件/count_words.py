import re

def count_chinese_characters(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    chinese_chars = re.findall(r'[\u4e00-\u9fff]', content)
    return len(chinese_chars)

if __name__ == "__main__":
    print(count_chinese_characters("毕业论文.md"))
