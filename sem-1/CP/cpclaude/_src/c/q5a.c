#include <stdio.h>

int add(int, int);                  /* function declaration (prototype) */

int main(void)
{
    int x = 12, y = 8, result;
    result = add(x, y);             /* function call */
    printf("Sum = %d\n", result);
    return 0;
}

int add(int a, int b)               /* function definition */
{
    return a + b;
}
