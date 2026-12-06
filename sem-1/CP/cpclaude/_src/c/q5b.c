#include <stdio.h>

int main(void)
{
    int i, j;

    for (i = 1; i <= 5; i++) {                /* row i prints i letters */
        for (j = 'F' - i; j <= 'E'; j++)      /* start letter moves back one per row */
            printf("%c", j);
        printf("\n");
    }
    return 0;
}
