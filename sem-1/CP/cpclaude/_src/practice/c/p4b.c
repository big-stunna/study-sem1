#include <stdio.h>

int fib(int n)
{
    if (n == 0) return 0;                        /* base cases */
    if (n == 1) return 1;
    return fib(n - 1) + fib(n - 2);              /* recursive case */
}

int main(void)
{
    int n, i;

    printf("Enter number of terms: ");
    scanf("%d", &n);
    printf("Fibonacci series: ");
    for (i = 0; i < n; i++)
        printf("%d ", fib(i));
    printf("\n");
    return 0;
}
