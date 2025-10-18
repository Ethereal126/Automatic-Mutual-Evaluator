from pathlib import Path
import re
from typing import List, Dict
from docx import Document
from docx.enum.text import WD_BREAK, WD_LINE_SPACING,WD_ALIGN_PARAGRAPH
from util import generate_review
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path
from docx.shared import Pt
from docx.shared import Pt, RGBColor
from pygments import lex
from pygments.lexers import get_lexer_by_name
from pygments.token import Token  

# 提取问题优化，只需要题干
def extract_problems(docx_path: Path) -> List[Dict[str, str]]:
    """
    从 .docx 文件中提取问题描述，假设每个问题以 "Problem X" 开头。
    """
    document = Document(docx_path)
    problems: List[Dict[str, str]] = []
    current_id = None
    current_lines: List[str] = []

    for para in document.paragraphs:
        text = para.text.strip()
        if not text:
            continue

        match = re.match(r"(problem\s*\d+)", text, re.IGNORECASE)
        if match:
            if current_id:
                problems.append(
                    {"id": current_id, "content": "\n".join(current_lines).strip()}
                )
                current_lines = []

            current_id = match.group(1).title()
            #remainder = text[match.end() :].strip()
            #if remainder:
            #    current_lines.append(remainder)
        elif current_id:
            current_lines.append(text)

    if current_id:
        problems.append({"id": current_id, "content": "\n".join(current_lines).strip()})

    return problems



def find_problem_files(student_folder: Path, problem_number: int) -> List[Path]:
    """
    查找学生文件夹中与指定题号相关的代码文件（支持多种扩展名）。
    """
    files = []
    # 定义支持的文件扩展名
    extensions = ["*.cpp", "*.txt", "*.docx", "*.doc"]
    
    for ext in extensions:
        for file in student_folder.glob(ext):
            # 匹配最后一个数字为题号的文件
            match = re.search(r'(\d+)(?!.*\d)', file.stem)
            if match and int(match.group(1)) == problem_number:
                files.append(file)
    return files


def read_code(file_path: Path) -> str:
    """
    读取代码文件内容，假设为UTF-8编码。
    如果文件不是UTF-8编码，则尝试使用GB2312编码读取。
    """
    try:
        # 尝试使用 utf-8 编码读取
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except UnicodeDecodeError:
        with open(file_path, "r", encoding="gb2312") as f:
            return f.read()
        

def add_table_to_word(word_path, doc, problem_number):
    """
    在 Word 文档中添加一个只有上、下边框的表格，表格内容为题号，并设置字号为 18。
    """
    table = doc.add_table(rows=1, cols=1)
    table.autofit = True
    cell = table.cell(0, 0)
    paragraph = cell.paragraphs[0]
    run = paragraph.add_run(str(problem_number)) 
    run.font.size = Pt(16) 

    # 设置表格边框（去掉左右边框）
    tbl = table._tbl
    tblBorders = OxmlElement('w:tblBorders')
    # 上边框
    top_border = OxmlElement('w:top')
    top_border.set(qn('w:val'), 'single')
    top_border.set(qn('w:sz'), '12')
    top_border.set(qn('w:color'), '000000')
    tblBorders.append(top_border)
    # 下边框
    bottom_border = OxmlElement('w:bottom')
    bottom_border.set(qn('w:val'), 'single')
    bottom_border.set(qn('w:sz'), '12')
    bottom_border.set(qn('w:color'), '000000')
    tblBorders.append(bottom_border)
    # 左右边框设置为无
    left_border = OxmlElement('w:left')
    left_border.set(qn('w:val'), 'nil')
    tblBorders.append(left_border)
    right_border = OxmlElement('w:right')
    right_border.set(qn('w:val'), 'nil')
    tblBorders.append(right_border)
    # 将边框应用到表格
    tbl.tblPr.append(tblBorders)

    doc.save(Path(word_path))

def highlight_code_to_docx(doc: Document, code: str):
    """
    使用 Pygments 将 code 按 token 上色并写入 doc（每行一个段落），
    """

    lexer = get_lexer_by_name("cpp", stripnl=False)

    def token_color(ttype):
        # 返回 RGB 三元组或 None
        if ttype in Token.Comment:
            return (106, 153, 85)   # 注释：绿色
        if ttype in Token.Keyword:
            return (0, 0, 255)      # 关键字：蓝色
        if ttype in Token.Name.Function:
            return (43, 145, 175)   # 函数名：青色
        if ttype in Token.String:
            return (163, 21, 21)    # 字符串：红色
        if ttype in Token.Number:
            return (128, 0, 128)    # 数字：紫色
        # 默认黑色（返回 None 表示使用默认）
        return None

    # 单元格容器
    table = doc.add_table(rows=1, cols=1)
    table.autofit = True
    cell = table.cell(0, 0)

    # 设置单元格背景色（浅灰）
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:fill'), 'F0F0F0')
    tcPr.append(shd)

    # 使用单个段落承载所有代码行（避免每行一个段落）
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

    # 按原始换行保留语义，逐行写入；每个原始换行用单行断 (WD_BREAK.LINE) 表示
    lines = code.splitlines(False)  # 保留换行符以判断原始是否有换行
    for line in lines:
        raw = line.rstrip("\r\n")  # 写入内容不包含换行符
        for ttype, value in lex(raw, lexer):
            run = p.add_run(value)
            run.font.name = "Consolas"
            run.font.size = Pt(10.5)
            col = token_color(ttype)
            if col:
                run.font.color.rgb = RGBColor(col[0], col[1], col[2])
        # 原行如果有换行符，则插入单行断（而非段落断），避免产生空白行
        if line.endswith("\n") or line.endswith("\r\n"):
            p.add_run().add_break(WD_BREAK.LINE)


# 字体颜色大小设置
def write_to_word(word_path: Path, problem: Dict[str, str], code: str, review: str, problem_number: int = None):
    """
    将题目、代码和点评写入 Word 文档。
    """
    doc = Document(word_path)
    # 在下方添加一个表格，显示题号
    add_table_to_word(word_path,doc, problem_number)
    # 写入题目
    doc.add_heading("Problem", level=2)
    doc.add_paragraph(problem["content"])
    # 写入代码
    doc.add_heading("Code", level=2)
    highlight_code_to_docx(doc, code)
    # 写入点评
    doc.add_heading("评价", level=2)
    doc.add_paragraph(review)
    # 添加空行分隔不同问题
    for _ in range(5):
        doc.add_paragraph("")
    # 保存文档
    doc.save(word_path)


# 字体颜色大小设置
def init_word(number:int,word_path: Path):
    """
    初始化 Word 文档，添加标题。
    """
    doc = Document()
    heading = doc.add_heading(f"第{number}次互评", level=1)
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.save(word_path)
    return


def find_problem_docx():
    """
    查找当前目录下的 .docx 问题描述文件，提取文件名中的最后一个数字作为第几次作业。
    """
    current_dir = Path("codes + problem")  
    docx_files = list(current_dir.glob("*.docx"))  

    if not docx_files:
        raise FileNotFoundError("当前目录下未找到任何 .docx 文件！")

    # 遍历文件，提取文件名中的最后一个数字
    for docx_file in docx_files:
        match = re.search(r"(\d+)(?!.*\d)", docx_file.stem)  
        if match:
            number = int(match.group(1))
            print(f"找到问题文件：{docx_file}, 这是第{number}次互评作业")
            return docx_file, number

    raise ValueError("未找到包含数字的 .docx 文件！")


if __name__ == "__main__":
    # 查找问题描述文件
    docx_file, hw_number = find_problem_docx()
    problem_statements = extract_problems(docx_file)

    # 遍历codes + problem目录下的所有学生作业文件夹
    current_dir = Path("codes + problem")
    for student_folder in current_dir.iterdir():
        if student_folder.is_dir():  # 确保是文件夹
            student_name = student_folder.name
            print(f"正在处理学生 {student_name} 的代码...")
            output_word_path = Path(f"result/{student_name}.docx")

            # 初始化 Word 文件
            init_word(hw_number, output_word_path)

            # 逐个处理问题
            for problem in problem_statements:
                # 获取题号
                match = re.search(r'\d+', problem["id"])
                if not match:
                    continue
                problem_number = int(match.group(0))
                print(f"问题 {problem_number} 点评完毕")

                # 查找与题号相关的代码文件
                code_files = find_problem_files(student_folder, problem_number)
                if not code_files:
                    continue

                # 处理每个代码文件
                for code_file in code_files:
                    code = read_code(code_file)
                    review = generate_review(problem, code)
                    write_to_word(output_word_path, problem, code, review, problem_number)