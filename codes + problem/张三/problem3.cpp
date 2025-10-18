#include <iostream>
#include<string>
using namespace std;

void modifyByPointer(string* s)//用字符串指针，传入
{
    *s += " changed by pointer";//在字符串s的地址后面再接上"changed by pointer"这串字符
}

void modifyByReference(string& s)//传引用
{
    s += " changed by reference";//同理
}

int main() {
    string input = "Hello";

    cout << "Original:" << input << endl;

    modifyByPointer(&input);
    cout << "After Pointer:" << input << endl;

    modifyByReference;
    cout << "After Reference:" << input << endl;

    return 0;
}