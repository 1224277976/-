import re

# 读取文件内容
with open('c:\\Users\\LJQY\\Desktop\\房地产管理系统\\sql\\ruoyi.sql', 'r', encoding='utf-8') as f:
    content = f.read()

# 替换"若依"为"公司"，"ry@163.com"为"company@163.com"
content = content.replace('若依', '公司')
content = content.replace('ry@163.com', 'company@163.com')

# 写回文件
with open('c:\\Users\\LJQY\\Desktop\\房地产管理系统\\sql\\ruoyi.sql', 'w', encoding='utf-8') as f:
    f.write(content)

print("文件修改完成！")