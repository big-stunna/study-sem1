#include <stdio.h>

void swap(int *a, int *b)
{
    int t = *a;
    *a = *b;
    *b = t;
}

int largest(int *arr, int n)
{
    int max = *arr, i;
    for (i = 1; i < n; i++)
        if (*(arr + i) > max)                    /* pointer arithmetic */
            max = *(arr + i);
    return max;
}

int main(void)
{
    int x = 10, y = 20;
    int arr[5] = {12, 45, 7, 89, 33};

    printf("Before swap: x = %d, y = %d\n", x, y);
    swap(&x, &y);
    printf("After swap : x = %d, y = %d\n", x, y);
    printf("Largest in array = %d\n", largest(arr, 5));
    return 0;
}
