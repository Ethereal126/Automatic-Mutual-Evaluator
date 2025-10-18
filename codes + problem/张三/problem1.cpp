#include <iostream>
#include <fstream>//包含ofstream、ifstream、fstream三个读写函数
#include <string>
using namespace std;

int main(){
    ifstream file("txt.file");
    //ifstream 文件名 ("要打开的文件名称") //读取文件(默认为ios:in)
    //ofstream 文件名 ("要写入的文件名称")//写入文件(默认为ios:out)
    // fout<<写入的内容<<endl;
    //fstream fs("file.txt", ios::in | ios::out);//表示既写入也读出
    // 写
    //fs.seekp(0, ios::end);
    //fs << "\nnew line";
    // 读
    //fs.seekg(0, ios::beg);
    //string s;
    //while (getline(fs, s)) cout << s << '\n';

    if (!file)
    {
        cout << "File is not found." << endl;
    }

    string word;
    int count = 0;

    while (file >> word)//将文件输入word，空格，换行分隔读取
    {
        if(word== "that")
			count++;
    }

    file.close();//关闭文件

	cout << "The number of occurrences of 'that' is: " << count << endl;

	return 0;
}