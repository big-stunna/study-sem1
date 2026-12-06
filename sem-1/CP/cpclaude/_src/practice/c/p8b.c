#include <stdio.h>

int main(void)
{
    FILE *fp;
    char name[30];
    int marks, i;

    fp = fopen("students.txt", "w");             /* write mode */
    if (fp == NULL) {
        printf("Cannot open file\n");
        return 1;
    }
    for (i = 0; i < 3; i++) {
        printf("Enter name and marks: ");
        scanf("%29s %d", name, &marks);
        fprintf(fp, "%s %d\n", name, marks);
    }
    fclose(fp);

    fp = fopen("students.txt", "r");             /* read it back */
    if (fp == NULL) {
        printf("Cannot open file\n");
        return 1;
    }
    printf("\nFile contents:\n");
    while (fscanf(fp, "%29s %d", name, &marks) == 2)
        printf("%-8s %d\n", name, marks);
    fclose(fp);
    return 0;
}
