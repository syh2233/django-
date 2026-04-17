import re

def count_abstract_words(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    # Find abstract content between "# 摘 要" and the next separator
    match = re.search(r'# 摘 要

(.*?)

\*\*关键词', content, re.DOTALL)
    if match:
        abstract = match.group(1)
        chinese_chars = re.findall(r'[\u4e00-\u9fff]', abstract)
        return len(chinese_chars)
    return 0

if __name__ == "__main__":
    print(count_abstract_words("毕业论文.md"))
