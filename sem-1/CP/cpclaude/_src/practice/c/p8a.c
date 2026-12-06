#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int n, i, sum = 0;
    int *a, *z;

    printf("How many numbers? ");
    scanf("%d", &n);

    a = (int *)malloc(n * sizeof(int));          /* uninitialised block */
    if (a == NULL) {
        printf("Memory not available\n");
        return 1;
    }
    for (i = 0; i < n; i++) {
        printf("a[%d] = ", i);
        scanf("%d", &a[i]);
        sum += a[i];
    }
    printf("Sum = %d\n", sum);

    z = (int *)calloc(n, sizeof(int));           /* zero-filled block */
    printf("calloc block: ");
    for (i = 0; i < n; i++)
        printf("%d ", z[i]);
    printf("\n");

    free(a);                                     /* give the memory back */
    free(z);
    return 0;
}
