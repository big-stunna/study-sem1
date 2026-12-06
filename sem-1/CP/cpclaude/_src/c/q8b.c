#include <stdio.h>

struct Student {
    char  name[50];
    int   roll;
    char  dept[30];
    int   year;
    float cgpa;
};

int main(void)
{
    struct Student s;

    printf("Enter name: ");
    scanf(" %49[^\n]", s.name);
    printf("Enter roll number: ");
    scanf("%d", &s.roll);
    printf("Enter department: ");
    scanf(" %29[^\n]", s.dept);
    printf("Enter year of admission: ");
    scanf("%d", &s.year);
    printf("Enter CGPA: ");
    scanf("%f", &s.cgpa);

    printf("\n--- Student Details ---\n");
    printf("Name       : %s\n", s.name);
    printf("Roll No.   : %d\n", s.roll);
    printf("Department : %s\n", s.dept);
    printf("Admission  : %d\n", s.year);
    printf("CGPA       : %.2f\n", s.cgpa);
    return 0;
}
