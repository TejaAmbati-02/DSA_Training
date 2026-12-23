//
// Created by Ambati, Teja Sai Kumar on 18/12/26.
//


#include <bits/stdc++.h>
using namespace std;


void print(){
    cout<<"I am a Print Function"<<endl;
}


void explainPassByValue(int num) {
    num += 10;
}


void explainPassByReference(int &num1) {
    num1 = 900;

}



int main() {
    cout << "Hello World!" << endl;

    int numInt = 10;
    cout << numInt << endl;

    int numIntmin = INT_MIN;
    cout << numIntmin << endl;

    int numIntmax = INT_MAX;
    cout << numIntmax << endl;

    long numLong = LONG_MAX;
    cout << numLong << endl;

    long long numLongLong = LLONG_MAX;
    cout << numLongLong << endl;

    // Upto 7 decimal places
    float numFloat = 3.14;
    cout << numFloat << endl;

    // Upto 15 decimal places
    double numDouble = 3.14;
    cout << numDouble << endl;

    char numChar = 'a';
    cout << numChar << endl;


    string str = "Hello World!";
    cout << str << endl;

    // int bdate, num;
    // cin >> bdate >> num;
    //
    // cout << bdate << endl;
    // cout << num << endl;
    //
    // double date;
    // cin >> date;
    // cout << date << endl;
    //
    //
    // string str1, str2;
    // getline(cin, str1);
    // getline(cin, str2);
    // cout << str1 << endl;
    // cout << str2 << endl;


    int age_i = 12;
    cout << age_i << endl;
    if (age_i >= 18) {
        cout << "Adult" << endl;
    }else {
        cout << "Young" << endl;
    }

    int age = 12;
    cout << age << endl;
    if (age >= 18) {
        cout << "Adult" << endl;
    }else if (age >= 10 && age < 18) {
        cout << "Teen" << endl;
    }else {
        cout << "Young" << endl;
    }

    float marks = 90;
    cout << marks << endl;
    if (marks >= 90) {
        cout<<"Grade A"<<endl;
    }else if (marks >= 70 && marks < 90) {
        cout<<"Grade B"<<endl;
    }else if (marks >= 50 && marks < 70) {
        cout<<"Grade C"<<endl;
    }else if (marks >= 35 && marks < 50) {
        cout<<"Grade D"<<endl;
    }else {
        cout<<"Fail"<<endl;
    }


    int a  = 60;
    int b  = 56;
    int c  = 78;


    if ( a >= b ) {
        if (a >= c) {
            cout<<"A"<<endl;
        }else {
            cout<<"C"<<endl;
        }
    }
    else if (b >= c) {
        cout<<"B"<<endl;
    }else {
        cout<<"C"<<endl;
    }

    int day = 1;

    switch (day) {
        case 1:
            cout<<"Monday"<<endl;
            break;
        case 2:
            cout<<"Tuesday"<<endl;
            break;
        case 3:
            cout<<"Wednesday"<<endl;
            break;
        case 4:
            cout<<"Thursday"<<endl;
            break;
        case 5:
            cout<<"Friday"<<endl;
            break;
        case 6:
            cout<<"Saturday"<<endl;
            break;
        case 7:
            cout<<"Sunday"<<endl;
            break;
        default:
            cout<<"Invalid Input"<<endl;
    }

    //
    // int num;
    // for (int i = 1; i <= 2; i++) {
    //     cin>> num;
    //     cout<<num<<endl;
    // }

    for (int i = 1; i <= 10; i++) {
        cout<< i<<endl;
    }


    for (int i = 10; i >= 1 ; i--) {
        cout<< i<<endl;
    }


    for (int i = 10; i >= 1 ; i--) {
        if (i % 2 == 0) {
            cout<< i<<endl;
        }
    }


    int i = 5;
    while (i<=100) {
        cout<<i<<endl;
        i+=5;

    }


    int j = 60;
    do {
        cout<<j<<endl;
        j+=10;
    }while (j<=100);


    int arr[5] = {5,4,3,2,1};
    for (int i = 0; i < 5; i++) {
        cout<< arr[i]<<endl;
    }

    // int arr1[5];
    // for (int i = 0; i < 5; i++) {
    //     cin>>arr1[i];
    //     cout<< arr1[i]<<endl;
    // }


    string str1 = "Hello World!";
    cout << str1 << endl;
    cout << str1.length() << endl;
    cout << str1.size()<<endl;;


    cout << "Before print function call" << endl;
    print();
    cout << "After print function call" << endl;


    int num = 100;
    explainPassByValue(num);
    cout << num << endl;


    int num1 = 100;
    explainPassByReference(num1);
    cout << num1<<endl; // Output: 100 (It changed!)












    return 0;
}


