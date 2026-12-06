#include <stdio.h>

int main(void)
{
    int a[3][3], b[3][3], sum[3][3], i, j;

    printf("Enter matrix A (9 values): ");
    for (i = 0; i < 3; i++)
        for (j = 0; j < 3; j++)
            scanf("%d", &a[i][j]);
    printf("Enter matrix B (9 values): ");
    for (i = 0; i < 3; i++)
        for (j = 0; j < 3; j++)
            scanf("%d", &b[i][j]);

    for (i = 0; i < 3; i++)
        for (j = 0; j < 3; j++)
            sum[i][j] = a[i][j] + b[i][j];

    printf("\nA + B:\n");
    for (i = 0; i < 3; i++) {
        for (j = 0; j < 3; j++)
            printf("%4d", sum[i][j]);
        printf("\n");
    }
    printf("\nTranspose of A:\n");
    for (i = 0; i < 3; i++) {
        for (j = 0; j < 3; j++)
            printf("%4d", a[j][i]);          /* rows and columns swapped */
        printf("\n");
    }
    return 0;
}
