#include <stdio.h>

struct Date { int d, m, y; };

struct Student {
    char name[20];
    struct Date dob;                             /* nested structure */
    float cgpa;
};

void show(struct Student s)                      /* structure passed to a function */
{
    printf("%s, born %02d/%02d/%d, CGPA %.1f\n", s.name, s.dob.d, s.dob.m, s.dob.y, s.cgpa);
}

int main(void)
{
    struct Student s = {"Asha", {14, 8, 2007}, 8.6f};
    show(s);
    return 0;
}
