#include <iostream>
#include <vector>
#include <iomanip>
using namespace std;
int main()
{
    vector<float>v(25);//vector<变量类型>数组名(数组大小）//可写可不写
    for (int i = 0; i < 25; i++) {
        v[i] = i + 1;
    }//初始化1~25的动态数组

    cout << left;//让输出左对齐

    cout << "Before squaring:" << endl;//在平方之前
    for (float x : v)//for( 变量类型 形参 ：容器）{循环体}//让 变量名 依次代表容器中的每个元素，执行循环体。//
    {
        cout << setw(5) << x;
    }
    cout << endl;

    for (float &x : v)
    {
        x = x * x;
    }//平方，用引用改变实际值

    cout << "After squaring:" << endl;//在平方之后
    for (float x : v)
    {
        cout << setw(5) << x;
    }
    cout << endl;

    return 0;
}