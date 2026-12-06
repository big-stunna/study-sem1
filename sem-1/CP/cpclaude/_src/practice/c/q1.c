#include <stdio.h>
#include <string.h>
#define SQ(x) x * x
int main(void)
{
    int a[] = {10, 20, 30, 40}, *p = a + 1;
    char s[] = "HELLO";
    printf("%d\n", SQ(2 + 3));
    printf("%zu %zu\n", strlen(s), sizeof(s));
    printf("%d %d\n", *p, *(p + 2));
    printf("%d %.1f\n", 7 / 2, (float)7 / 2);
    return 0;
}
