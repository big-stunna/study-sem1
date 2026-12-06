#include <stdio.h>

int add(int a, int b) { return a + b; }

int main(void)
{
    int x = 10, *p = &x, **pp = &p;              /* pointer to pointer */
    const char *names[] = {"Ram", "Sita", "Gita"}; /* array of pointers  */
    int (*fp)(int, int) = add;                   /* pointer to function */
    int i;

    printf("x = %d, *p = %d, **pp = %d\n", x, *p, **pp);
    **pp = 99;                                   /* changes x through two levels */
    printf("x after **pp = 99: %d\n", x);
    for (i = 0; i < 3; i++)
        printf("names[%d] = %s\n", i, names[i]);
    printf("fp(4, 6) = %d\n", fp(4, 6));
    return 0;
}
