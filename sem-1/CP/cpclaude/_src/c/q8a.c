#include <stdio.h>

int main(void)
{
    FILE *fp;
    char name[20];
    int marks;

    fp = fopen("data.txt", "w");            /* open for writing */
    if (fp == NULL) { printf("Cannot open file\n"); return 1; }
    fprintf(fp, "Asha 91\n");               /* write formatted text */
    fclose(fp);                             /* close it */

    fp = fopen("data.txt", "r");            /* open for reading */
    fscanf(fp, "%s %d", name, &marks);      /* read formatted text */
    printf("Read from file: %s %d\n", name, marks);
    fclose(fp);
    return 0;
}
