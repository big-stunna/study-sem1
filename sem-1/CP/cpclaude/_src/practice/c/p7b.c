#include <stdio.h>

#define N 3

struct Student {
    char  name[30];
    int   roll;
    float cgpa;
};

int topper(struct Student s[], int n)            /* returns index of highest CGPA */
{
    int i, best = 0;
    for (i = 1; i < n; i++)
        if (s[i].cgpa > s[best].cgpa)
            best = i;
    return best;
}

int main(void)
{
    struct Student s[N];
    int i, t;

    for (i = 0; i < N; i++) {
        printf("Student %d (name roll cgpa): ", i + 1);
        scanf("%29s %d %f", s[i].name, &s[i].roll, &s[i].cgpa);
    }

    printf("\n%-10s %-6s %s\n", "Name", "Roll", "CGPA");
    for (i = 0; i < N; i++)
        printf("%-10s %-6d %.2f\n", s[i].name, s[i].roll, s[i].cgpa);

    t = topper(s, N);
    printf("\nTopper: %s (%.2f)\n", s[t].name, s[t].cgpa);
    return 0;
}
