# Automatic Mutual Evaluator

本项目是专门为同济大学“程序设计范式”课程的互评作业而编写的自动互评程序。   
仅针对本课程场景做了约定，非通用工具。 


## 功能概述
读取题目与学生代码，调用本地 LLM 生成互评，导出每位学生的 Word 评价文档。

## 目录结构
```
Automatic Mutual Evaluator/
├─ main.py                 # 主流程  
├─ util.py                 # 调用LLM生成互评（可单独运行用于测试LLM是否能成功返回message）  
├─ pyproject.toml          # 依赖与构建配置（pip install -e .）  
├─ README.md
├─ .gitignore
├─ code + problem/         # 放置题目文件与学生代码文件
│  ├─ Problem 1.docx       # 题目描述（默认文件名末尾数字=第几次作业），这里的仅是示例文件
│  └─ 张三/                # 以学生名字命名的文件夹，这里的仅是示例文件
│     └─ xxx1.cpp          # 对应代码文件（默认文件名末尾数字=第几道题），这里的仅是示例文件
└─ result/                 # 互评文件放置的目录
   ├─ 张三.docx            # 生成的互评文件，这里的仅是示例文件
   └─ 李四.docx
```

## 安装依赖
推荐使用虚拟环境：
```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -e .
```

## LLM 配置
`util.py` 默认使用 `langchain_ollama.ChatOllama` 调用本地部署模型：
- 模型名需与本地 `ollama run` 一致（例如 `qwen3:8b`）。
- 如需切换到其他 API，请修改 `util.py` 中的 `generate_review`。


## 使用步骤
1) 准备题目
- 将题目 xxxxxx.docx 放在 codes + problem/ 目录，要求文件名末尾数字为作业编号（如：2025Homework01.docx）。
- 默认文档中使用“Problem X”来标记每道题目。

2) 放置学生提交
- 在 codes + problem/ 下为每位学生建立文件夹，文件夹以学生名字命名（不强求，仅是为了方便辨认），将代码文件放入。
- 确保代码文件名最后一个数字与题号一致，例如 problem1.cpp 对应题号 1。同时支持.txt .docx文件

3) 运行LLM测试文件（这一步仅仅是为了测试您的程序是否能正常获取LLM的回答）
```
python .\util.py
```

4) 运行主程序
```
python .\main.py
```
- 运行完成后在 result/ 中得到每位学生的评价文件。



