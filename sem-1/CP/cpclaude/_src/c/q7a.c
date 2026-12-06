#include <stdio.h>

int main(void)
{
    int a = 10, arr[3] = {1, 2, 3};
    int *p = &a;            /* pointer to a variable */
    int *q = arr;           /* array name = address of arr[0] */

    printf("a = %d, *p = %d\n", a, *p);
    *p = 25;                /* changes a through the pointer */
    printf("a after *p = 25 : %d\n", a);
    printf("*q = %d, *(q+1) = %d, *(q+2) = %d\n", *q, *(q + 1), *(q + 2));
    return 0;
}
