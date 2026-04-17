import re

def count_abstract_chars(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    counting = False
    count = 0
    for line in lines:
        if line.startswith("# \u6458 \u8981"): # "# 摘 要"
            counting = True
            continue
        if line.startswith("**\u5173\u952e\u8bcd\uff1a**"): # "**关键词：**"
            counting = False
            break
        if counting:
            count += len(re.findall(r'[\u4e00-\u9fff]', line))
    return count

if __name__ == "__main__":
    print(count_abstract_chars("毕业论文.md"))
