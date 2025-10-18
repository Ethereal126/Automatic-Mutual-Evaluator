#include<iostream>
#include<string>
using namespace std;

typedef struct {
    string name;
    string major;
    int age;
}Student;
//typedef 来定义一个结构体的别名，给已有的类型定义一个别名。
//typedef 已有类型 别名
//或者//
//struct Student{
//string name;
//string major;
//int age;
//};
//typedef struct Student Stu; 这时Stu就是struct Student 的别名。



int main() {
    Student stu = { "Jack","Computer Science",20 };

    Student* p = &stu;//结构体指针

    cout << "Name:" << p->name << endl;//用箭头表示指针指向的结构体元素
    cout << "Major:" << p->major << endl;
    cout << "Age:" << p->age << endl;

    return 0;
}