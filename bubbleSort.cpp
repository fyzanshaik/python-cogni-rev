#include <bits/stdc++.h>
using namespace std;

void bubbleSort(vector<int> &arr, int size) {
  for (int i = 0; i < size - 1; i++) {
    for (int j = i + 1; j < size; j++) {
      if (arr[i] > arr[j]) {
        swap(arr[i], arr[j]);
      }
    }
  }
}

void printArr(vector<int> arr) {
  for (int i = 0; i < arr.size(); i++) {
    cout << arr[i] << " ";
  }
  cout << endl;
}

int main() {
  vector<int> arr = {5, 6, 3, 2, 6, 7, 2, 8};
  int n = arr.size();

  // IN MEMORY SELECTION SORT
  // Bubble SORT O(N^2)

  bubbleSort(arr, n);
  printArr(arr);
}
