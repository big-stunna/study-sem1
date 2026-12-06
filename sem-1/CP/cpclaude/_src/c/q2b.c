#include <stdio.h>

int main(void)
{
    char str[100];
    int count[256] = {0};
    int i;

    printf("Enter a string: ");
    scanf("%99s", str);

    for (i = 0; str[i] != '\0'; i++)          /* pass 1: count every character */
        count[(unsigned char)str[i]]++;

    printf("Output: ");
    for (i = 0; str[i] != '\0'; i++)          /* pass 2: print the ones seen once */
        if (count[(unsigned char)str[i]] == 1)
            putchar(str[i]);
    printf("\n");
    return 0;
}
