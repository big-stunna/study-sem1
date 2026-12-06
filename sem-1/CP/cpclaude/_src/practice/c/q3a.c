#include <stdio.h>

int main(void)
{
    int i;

    for (i = 1; i <= 5; i++) {                   /* break: leave the loop */
        if (i == 4) break;
        printf("%d ", i);
    }
    printf("\n");

    for (i = 1; i <= 5; i++) {                   /* continue: skip one pass */
        if (i == 3) continue;
        printf("%d ", i);
    }
    printf("\n");

    i = 1;
again:                                           /* goto: jump to a label */
    printf("%d ", i);
    i++;
    if (i <= 3) goto again;
    printf("\n");
    return 0;
}
