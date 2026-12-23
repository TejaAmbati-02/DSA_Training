//
// Created by Ambati, Teja Sai Kumar on 19/12/26.
//

#include <bits/stdc++.h>
using namespace std;


void explainPair() {
    pair<int, int> pr1 = {2, 8};
    pair<int, int> pr2 = make_pair(2, 8);
    cout << pr1.first << " " << pr1.second << endl;
    cout << pr2.first << " " << pr2.second << endl;

    pair<int, char> pr3 = make_pair(2, 'b');
    cout << pr3.first << " " << pr3.second << endl;


    pair<pair<int, char>, int> pr4 = {{4, 'h'}, 8};
    cout << pr4.first.first << " " << pr4.first.second << " " <<pr4.second<< endl;


}


// Only we can insert in middle or at the end
// Underline(internally) uses Dynamic Arrays
void explainVector() {

    vector<int> vec;

    // push_back
    vec.push_back(1);
    vec.push_back(2);
    vec.push_back(0);
    vec.emplace_back(3);

    // size
    cout<<vec.size()<<endl;

    // access
    for(int i = 0; i < vec.size(); i++) {
        cout<<vec[i]<<" ";
    }
    cout<<endl;

    // iterator
    vector<int>::iterator beginItr = vec.begin();
    auto endItr = vec.end();
    cout<<*beginItr<<endl;
    cout<<*endItr<<endl;

    for (vector<int>::iterator it = beginItr; it < endItr; it++) {
        cout<<*it<<" ";
    }
    cout<<endl;



    endItr = endItr - 1;
    for (vector<int>::iterator it = beginItr; it <= endItr; it++) {
        cout<<*it<<" ";
    }
    cout<<endl;


    for (auto i : vec) {
        cout<<i<<" ";
    }
    cout<<endl;

    // reverse iterator
    auto reverseBegin = vec.rbegin();
    auto reverseEnd = vec.rend();
    for (auto i = reverseBegin; i < reverseEnd; i++) {
        cout<<*i<<" ";
    }
    cout<<endl;

    cout<<"======";
    cout<<endl;

    vector<int> vec1;
    for (auto index:vec1) {
        cout<<index<<"|";
    }
    cout<<endl;

    cout<<"======";
    cout<<endl;

    vector<int> vec2(5, 8);
    for (auto index:vec2) {
        cout<<index<<" ";
    }
    cout<<endl;

    cout<<"======";
    cout<<endl;

    vector<int> vec3 = {7, 8};
    for (auto index:vec3) {
        cout<<index<<" ";
    }
    cout<<endl;

    cout<<"======";
    cout<<endl;


    vector<int> duplicateVec(vec3);
    for (auto index:duplicateVec) {
        cout<<index<<" ";
    }
    cout<<endl;

    cout<<"======";
    cout<<endl;

    vector<int> vec4 = {7, 8};
    vec4.push_back(1);
    vec4.push_back(2);
    vec4.push_back(0);

    vector<int> dupVector(vec4.begin() + 1, vec4.end() - 1);

    for (auto value:dupVector) {
        cout<<value<<" ";
    }
    cout<<endl;

    cout<<"======";
    cout<<endl;

    for (auto value:vec4) {
        cout<<value<<" ";
    }
    cout<<endl;

    cout<<"======";
    cout<<endl;

    for (auto value:vec) {
        cout<<value<<" ";
    }
    cout<<endl;

    cout<<"======";
    cout<<endl;

    cout<<"Vector 1st element is "<<vec.front()<<endl;
    cout<<"Vector last element is "<<vec.back()<<endl;

    vec.pop_back();
    for (auto value:vec) {
        cout<<value<<" ";
    }
    cout<<endl;

    cout<<"======";
    cout<<endl;

    vec.erase(vec.begin());
    for (auto value:vec) {
        cout<<value<<" ";
    }
    cout<<endl;

    cout<<"======";
    cout<<endl;


    for (auto value:vec4) {
        cout<<value<<" ";
    }
    cout<<endl;

    cout<<"======";
    cout<<endl;
    cout<<vec4.at(3);
    cout<<endl;

    cout<<"======";
    cout<<endl;
    vec4.erase(vec4.begin()+1, vec4.end()-1);
    for (auto value:vec4) {
        cout<<value<<" ";
    }
    cout<<endl;

    cout<<"======";
    cout<<endl;

    vec4.clear();
    for (auto value:vec4) {
        cout<<value<<" ";
    }
    cout<<endl;

    cout<<"======";
    cout<<endl;


    vector<int> vec11 = {7, 8};
    vector<int> vec12 = {6, 4};
    swap(vec11, vec12);
    for (auto value:vec11) {
        cout<<value<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;
    for (auto value:vec12) {
        cout<<value<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;

    vector<int> vec21 = { 7, 8, 8, 6, 7};

    for (auto value:vec21) {
        cout<<value<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;

    vec21.insert(vec21.begin(), 4);

    for (auto value:vec21) {
        cout<<value<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;

    vec21.insert(vec21.begin()+2, 1);

    for (auto value:vec21) {
        cout<<value<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;

    vector<int> vec31 = { 7, 8, 8, 6, 7};
    vector<int> vec32 = {27, 1, 8, 9, 7};

    vec31.swap(vec32);
    for (auto value:vec31) {
        cout<<value<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;
    for (auto value:vec32) {
        cout<<value<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;































}


// Allows to insert at front also
// Underline(internally) uses Linked List
void explainList() {
    list<int> ls = { 6, 7};
    ls.push_front(1);
    for (auto value:ls) {
        cout<<value<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;
}

// Allows to insert at front also
// Remaining all are same as List and Vector
// Underline(internally) uses Linked List
void explainDeque() {



}


void explainStack() {
    // LIFO
    stack<int> st;
    st.push(1);
    st.push(7);

    cout<<st.size()<<endl;

    cout<<st.top()<<" ";  // 7
    cout<<st.top()<<endl; // 7
    st.pop();
    cout<<st.top()<<endl; // 1
    st.pop();
    // cout<<st.top()<<endl; // RunTime Error
    cout<<"======";
    cout<<endl;
    st.push(1);
    st.push(7);
    st.push(71);
    st.push(73);
    st.push(17);
    st.push(27);

    while (!st.empty()) {
        cout<<st.top()<<" ";
        st.pop();
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;




}

void explainQueue() {
    queue<int> q;
    q.push(2);
    q.push(22);
    q.push(23);
    q.push(24);
    while (!q.empty()) {
        cout<<q.front()<<" ";
        q.pop();
    }



}

void explainPriorityqueue() {
    priority_queue<int> pq;

    pq.push(5);
    pq.push(2);
    pq.push(10);
    pq.push(8);

    // cout<< pq.top()<<" ";
    // pq.pop();
    // cout<< pq.top()<<" ";

    while (!pq.empty()) {
        cout<<pq.top()<<" ";
        pq.pop();
    }

    cout<<endl;
    cout<<"======";
    cout<<endl;

    // Stores the smallest element at the top
    // min heap
    priority_queue<int, vector<int>, greater<int>> small_pq;
    small_pq.push(5);
    small_pq.push(2);
    small_pq.push(10);
    small_pq.push(8);

    while (!small_pq.empty()) {
        cout<<small_pq.top()<<" ";
        small_pq.pop();
    }

}


void explainSet() {
    set<int> st;
    st.insert(2);
    st.insert(2);
    st.insert(21);
    st.insert(21);
    st.insert(12);
    st.insert(211);
    st.insert(213);

    for (auto value:st) {
        cout<<value<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;


    auto it = st.find(12);

    if (it != st.end()) {
        cout<<*it;
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;


    cout<<st.count(21)<<endl;
    cout<<st.count(111)<<endl;
    cout<<"======";
    cout<<endl;
    st.erase(21);

    for (auto it : st) {
        cout<<it<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;

    auto iter = st.end();
    iter--;
    st.erase(iter);
    for (auto it : st) {
        cout<<it<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;


    auto iter1 = st.end();
    iter1--;
    iter1--;
    st.erase(iter1);
    for (auto it : st) {
        cout<<it<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;


    set<int> st1;
    st1.insert(2);
    st1.insert(2);
    st1.insert(21);
    st1.insert(21);
    st1.insert(12);
    st1.insert(211);
    st1.insert(213);

    for (auto it : st1) {
        cout<<it<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;

    auto it12 = st1.begin();
    it12++;

    auto it22 = st1.end();
    it22--;


    st1.erase(it12, it22);
    for (auto it : st1) {
        cout<<it<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;



    set<int> st2;
    st2.insert(2);
    st2.insert(2);
    st2.insert(21);
    st2.insert(21);
    st2.insert(12);
    st2.insert(211);
    st2.insert(213);

    auto it3 = st2.lower_bound(11);
    auto it4 = st2.lower_bound(1111);
    if (it3 == st2.end()) {
        cout<<"end";
    }
    cout<<*it3<<endl;
    if (it4 == st2.end()) {
        cout<<"end";
    }
    cout<<*it4<<endl;



    auto it5 = st2.upper_bound(11);
    auto it6 = st2.upper_bound(1111);
    if (it5 == st2.end()) {
        cout<<"end"<<endl;
    }
    cout<<*it5<<endl;
    if (it6 == st2.end()) {
        cout<<"end"<<endl;
    }
    cout<<*it6<<endl;




}



void explainMultiSet() {
    multiset<int> ms;
    ms.insert(1);
    ms.insert(1);
    ms.insert(1);
    ms.insert(1);
    ms.insert(2);
    ms.insert(0);
    ms.insert(21);
    ms.insert(21);
    ms.insert(12);

    for (auto it : ms) {
        cout<<it<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;

    auto it = ms.find(1);
    if (it != ms.end()) {
        cout<<*it;
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;

    auto it2 = ms.erase(1);
    for (auto it : ms) {
        cout<<it<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;

    cout<<ms.count(21)<<endl;
    cout<<ms.count(111)<<endl;




}


void explainUnorderedSet() {
    unordered_set<int> st;
    st.insert(1);
    st.insert(2);
    st.insert(1);
    st.insert(11);
    st.insert(11);
    st.insert(12);
    st.insert(12);
    st.insert(12);

    for (auto it:st) {
        cout<<it<<" ";
    }
    cout<<endl;
    cout<<"======";
    cout<<endl;

    auto it = st.find(11);





}

void explainMap() {
    map<int, string> mpp;
    mpp[1] = "abc";
    mpp[2] = "bcd";
    mpp[3] = "cat";
    mpp[4] = "teja";
    mpp.insert({5,"Sai"});

    for (auto it : mpp) {
        cout<<it.first<<" -> "<<it.second<<endl;
    }

    auto it = mpp.find(4);
    cout<<(*it).first<<" -> "<<(*it).second<<endl;
    auto it2 = mpp.find(5);
    if (it == mpp.end()) {
        cout<<"end"<<endl;
    }








}


void explainUnorderedMap() {
    unordered_map<int, string> mpp;
    mpp[1] = "abc";
    mpp[2] = "bcd";
    mpp[3] = "cat";
    mpp[4] = "teja";
    mpp.insert({5,"Sai"});

    for (auto it:mpp) {
        cout<<it.first<<" -> "<<it.second<<endl;
    }

}

void explainMultiMap() {
    multimap<int, char> mpp;
    mpp.insert({3, 'b'});
    mpp.insert({1, 'a'});
    mpp.insert({1, 'b'});
    mpp.insert({1, 'a'});
    mpp.insert({2, 'a'});
    mpp.insert({2, 'a'});
    mpp.insert({2, 'b'});


    for (auto it : mpp) {
        cout<<it.first<<" -> "<<it.second<<endl;
    }
    cout<<endl;
    cout<<"==========";
    cout<<endl;

    auto it1 = mpp.equal_range(2);

    for (auto i = it1.first; i != it1.second;i++) {
        cout<<(*i).first<<" -> "<<(*i).second<<endl;
    }







}

void explainSort() {
    int arr[5] = { 6, 2, 1, 7, 8};
    sort(arr, arr + 5);

    for (auto it : arr) {
        cout<<it<<" ";
    }
    cout<<endl;
    cout<<"=========";
    cout<<endl;


    int arr1[5] = { 6, 2, 1, 7, 0};
    sort(arr1 + 1, arr1 + 4);

    for (auto it : arr1) {
        cout<<it<<" ";
    }
    cout<<endl;
    cout<<"=========";
    cout<<endl;


    vector<int> vec = { 5, 7, 8, 6, 1};
    sort(vec.begin(), vec.end());

    for (auto it : vec) {
        cout<<it<<" ";
    }
    cout<<endl;
    cout<<"=========";
    cout<<endl;




}

void explainAccumulate() {

    int arr[5] = { 6, 2, 1, 7, 0};

    cout<<accumulate(arr, arr+5, 0)<<endl;
    cout<<accumulate(arr, arr+5, 1)<<endl;


}

void explainCount() {

    int arr[5] = { 6, 2, 1, 1, 0};
    cout<<count(arr, arr+5, 1)<<endl;
}

void explainFind() {
    int arr[5] = { 6, 2, 1, 1, 0};
    cout<<find(arr, arr+5, 1)<<endl;
}


void explainNextPermutation() {
    string str = "abc";

    do {
        cout<<str<<" ";

    }while (next_permutation(str.begin(), str.end()));
    cout<<endl;
    cout<<"=========";
    cout<<endl;




    string str1 = "abc";

    do {
        cout<<str1<<" ";

    }while (next_permutation(str.begin(), str.begin()+2));
    cout<<endl;
    cout<<"=========";
    cout<<endl;
}

void explainMaxElement() {
    int arr[5] = { 7, 6, 5, 10, 9};

    auto it = max_element(arr, arr+5);
    cout<<*it<<endl;
}


void explainReverse() {
    int arr[5] = { 7, 6, 5, 10, 9};
    reverse(arr, arr+5);
    for (auto x: arr) {
        cout<<x<<" ";
    }
    cout<<endl;
    cout<<"=========";
    cout<<endl;
}


bool internalComparator(int el1, int el2) {
    if (el1 < el2) return false;
    return true;
}

void exlainComparator() {
    int arr[5] = {5, 6, 1, 2};
    sort(arr, arr+4, internalComparator);
    for (auto x: arr) {
        cout<<x<<" ";
    }
}



bool internalComplexComparator(pair<int, int> e1, pair<int, int> e2) {
    if (e1.second == e2.second) {
        return e1.first < e2.first;  // First element ascending
    }

    return e1.second > e2.second;    // Second element descending
}

void exlainComplexComparator() {
    pair<int, int> arr[] = {{1,6}, {1,5}, {2,6}, {2,9}, {3,9}};
    sort(arr , arr+5,internalComplexComparator);
    for (auto x : arr) {
        cout << "(" << x.first << ", " << x.second << ") ";
    }
}



int main() {

    // explainPair();
    // explainVector();
    // explainList();
    // explainDeque();
    // explainStack();
    // explainQueue();
    // explainPriorityqueue();
    // explainSet();
    // explainMultiSet();
    // explainUnorderedSet();
    // explainMap();
    // explainUnorderedMap();
    // explainMultiMap();
    // explainSort();
    // explainAccumulate();
    // explainCount();
    // explainNextPermutation();
    // explainMaxElement();
    // explainReverse();
    // exlainComparator();
    exlainComplexComparator();




    return 0;
}