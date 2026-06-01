# File Organizer

一个用 Python 编写的文件整理小工具。

它可以把指定文件夹中的文件，按照文件后缀名自动分类到不同文件夹中。

## 功能

例如，一个文件夹原来是：

```text
test-files/
├─ a.txt
├─ b.txt
├─ photo.jpg
├─ data.csv
└─ notes.md
```

运行程序后会变成：

```text
test-files/
├─ txt/
│  ├─ a.txt
│  └─ b.txt
├─ jpg/
│  └─ photo.jpg
├─ csv/
│  └─ data.csv
└─ md/
   └─ notes.md
```

## 使用方法

在项目目录中运行：

```powershell
python organize.py test-files
```

也可以整理其他文件夹：

```powershell
python organize.py D:\some-folder
```

建议先用测试文件夹练习，不要一开始就整理真实下载目录。

## 安装依赖

本项目目前只使用 Python 标准库，不需要安装第三方依赖。

如果以后添加了第三方库，可以运行：

```powershell
pip install -r requirements.txt
```

## 查看帮助

```powershell
python organize.py --help
```
## 创建虚拟环境

建议为项目创建独立虚拟环境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

退出虚拟环境：

```powershell
deactivate
```

注意：`.venv/` 不需要提交到 Git，已经写在 `.gitignore` 中。

## 项目结构

```text
file-organizer/
├─ organize.py
├─ README.md
├─ .gitignore
└─ test-files/
```

## 学习目标

这个项目用来练习：

- Python 文件操作
- pathlib 路径处理
- shutil 移动文件
- argparse 命令行参数
- Git 项目管理
- README 文档写作
- .gitignore 忽略规则

## 注意事项

如果目标文件夹中已经存在同名文件，程序会跳过该文件，避免覆盖已有文件。