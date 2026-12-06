#include <stdio.h>
#include <string.h>

int main(void)
{
    char s1[30] = "Hello", s2[30], s3[] = "World";

    printf("strlen(s1)      = %zu\n", strlen(s1));
    strcpy(s2, s1);
    printf("after strcpy s2 = %s\n", s2);
    strcat(s1, s3);
    printf("after strcat s1 = %s\n", s1);
    printf("strcmp(\"abc\",\"abd\") = %d\n", strcmp("abc", "abd") < 0 ? -1 : 1);
    printf("strcmp(\"abc\",\"abc\") = %d\n", strcmp("abc", "abc"));
    return 0;
}
