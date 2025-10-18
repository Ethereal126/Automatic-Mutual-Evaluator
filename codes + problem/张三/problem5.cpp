#include<iostream>
#include<vector>
#include<algorithm>//用来实现max,,min,swap,sort,find等函数
using namespace std;

int MaxProfit(vector<int>& prices)
{
    if (prices.empty())//判断输入数组是否为空
    {
        return 0;
    }

    int max_profit = 0;
    int min_price = prices[0];

    for (int x : prices) {
        max_profit = max(max_profit, x - min_price);//更新最大利润
        min_price = min(min_price, x);//更新最小价格
    }

    return max_profit;
}

int main() {
    int n;
    cout << "Enter number of days" << endl;
    cin >> n;

    if (n < 1 || n>(100000)) {
        cout << "Error number" << endl;
        return 0;
    }

    vector<int>prices(n); 
    cout << "Enter prices for each days" << endl;
    for (int i = 0; i < n; i++)
    {
        cin >> prices[i];
        if (prices[i]<0 || prices[i]>(10000)) {
            cout << "Error prices" << endl;
            return 0;
        }
    }//动态数组的赋值

    cout << "The Max_Profit is " << MaxProfit(prices) << endl;
    
    return 0;
}
