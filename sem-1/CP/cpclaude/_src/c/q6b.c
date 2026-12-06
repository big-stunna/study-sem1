#include <stdio.h>

struct Student { int roll; char grade; float marks; };
union  Data    { int i; float f; char c; };

int main(void)
{
    int arr[3] = {10, 20, 30};                 /* array: same type */
    struct Student s = {1, 'A', 88.5f};        /* structure: mixed types */
    union Data d;                              /* union: one member at a time */

    printf("arr[1] = %d\n", arr[1]);
    printf("struct: %d %c %.1f, size = %zu\n", s.roll, s.grade, s.marks, sizeof s);
    d.i = 65;
    printf("union : d.i = %d, size = %zu\n", d.i, sizeof d);
    d.c = 'Z';                                 /* overwrites the shared memory */
    printf("union : d.c = %c (d.i is now overwritten)\n", d.c);
    return 0;
}
