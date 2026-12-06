#include <stdio.h>
#include <string.h>

int main(void)
{
    char line[100], *word;
    int count = 0, i, code;

    printf("Enter a sentence: ");
    fgets(line, sizeof line, stdin);
    line[strcspn(line, "\n")] = '\0';        /* remove the newline */

    for (word = strtok(line, " "); word != NULL; word = strtok(NULL, " ")) {
        code = 0;
        for (i = 0; word[i] != '\0'; i++)    /* numeric code = sum of ASCII values */
            code += word[i];
        printf("%-8s code = %d\n", word, code);
        count++;
    }
    printf("Total tokens = %d\n", count);
    return 0;
}
