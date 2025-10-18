from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
from typing import Dict

# 本文件实现了generate_review函数，调用LLM生成代码点评内容
# 目前的实现是通过 Ollama 调用部署在本地的LLM，如果需要调用其他API，请修改此处代码
# 可以单独运行此文件来测试是否能成功调用LLM生成点评内容


def generate_review(problem: Dict[str, str], code: str) -> str:
    """
    调用国内 LLM API，根据题目和代码生成点评内容。
    """
    llm = ChatOllama(
        model="qwen3:8b",  # 必须和 `ollama run` 的模型名完全匹配
        temperature=0.4,  
        max_tokens=200  
    )

    # 构造角色化消息：SystemMessage（全局指令）+ HumanMessage（用户提问）
    messages = [
        SystemMessage(content="""你是一名专业的 C++ 代码审查员，阅读下方题目和对应的实现代码，根据代码质量，用“7==”这样的方式在开头给出评分（5-10分），然后提出评价。
                      若代码中存在错误或时间复杂度太高，需重点指出；审查该 C++ 代码是否符合 Google C++ Style Guide ，无需强调次要问题及吹毛求疵的细节！
                      最重要的是！不需要你给出改正后的代码以及重复题目要求等等！！！只允许你生成一段评价的文字即可！！！其他东西不要出现！！！字数最好在150字左右。请用中文回答。
                      评价示例：
                      8==用file_handle类来封装文件操作和单词查找逻辑，让代码可读性和逻辑性都很不错。同时也实现了基本的错误处理。但是存在下面几个问题：
                      1.cin_file 和 find_word函数的返回值类型是 bool，但它们始终返回 0，并未根据实际情况返回布尔值。建议修改返回值类型为 void，或者根据函数执行结果返回 true 或 false。
                      2.cin_file函数中，如果遇到多个非字母字符连续出现时，vec_会一直插入空字符串。可以在插入前对其进行一个判断。
                      3.根据Google的规范，类名最好改成FileHandle"""),

        HumanMessage(content=f"""题目：
                     {problem['content']}
                     代码实现：
                     {code}""")
    ]

    # 调用 invoke 方法获取模型响应
    try:
        response = llm.invoke(messages)
        return response.content
    except Exception as e:
        print(f"调用 LLM 失败：{e}")
        return "调用 LLM 失败"


if __name__ == "__main__":
    problem = {"content": "请写一个冒泡排序算法的实现。"}
    code = """#include <iostream>
#include <vector>

void bubbleSort(std::vector<int>& arr) {
    int n = arr.size();
    for (int i = 0; i < n - 1; ++i) {
        // 提前退出标志位
        bool swapped = false;
        for (int j = 0; j < n - i - 1; ++j) {
            if (arr[j] > arr[j + 1]) {
                std::swap(arr[j], arr[j + 1]);
                swapped = true;
            }
        }
        // 如果没有发生交换，说明数组已经有序
        if (!swapped) {
            break;
        }
    }
}

int main() {
    std::vector<int> arr = {64, 34, 25, 12, 22, 11, 90};

    std::cout << "原始数组: ";
    for (int num : arr) {
        std::cout << num << " ";
    }
    std::cout << std::endl;

    bubbleSort(arr);

    std::cout << "排序后的数组: ";
    for (int num : arr) {
        std::cout << num << " ";
    }
    std::cout << std::endl;

    return 0;
}"""
    review = generate_review(problem, code)
    print("生成的点评内容：")
    print(review)