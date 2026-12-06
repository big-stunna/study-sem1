#include <stdio.h>

int ack(int m, int n)
{
    if (m == 0) return n + 1;                    /* A(0,n) = n+1        */
    if (n == 0) return ack(m - 1, 1);            /* A(m,0) = A(m-1,1)   */
    return ack(m - 1, ack(m, n - 1));            /* A(m,n) = A(m-1, A(m,n-1)) */
}

int main(void)
{
    printf("A(0,3) = %d\n", ack(0, 3));
    printf("A(1,2) = %d\n", ack(1, 2));
    printf("A(2,2) = %d\n", ack(2, 2));
    return 0;
}
