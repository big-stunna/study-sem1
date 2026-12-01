from sollib import *

s = []
s += SEC('Structures and unions')
s += Q(1, 'Arrays vs structures',
  tbl([['Array', 'Structure'], ['Elements of the <b>same</b> type', 'Members of <b>different</b> types'], ['Accessed by index `a[i]`', 'Accessed by name `s.mark`'], ['Derived type', 'User-defined type'],
       ['Name is the base address', 'Name is not an address'], ['Cannot be assigned as a whole', 'Whole structure can be assigned `s1 = s2`']], [1, 1]))
s += Q(2, 'Store and print name, USN, subject and IA marks of students',
  code('''
#include <stdio.h>
struct Student { char name[30]; char usn[15]; char subject[20]; int ia; };
int main(void) {
    struct Student s[2];
    for (int i = 0; i < 2; i++)
        scanf("%s %s %s %d", s[i].name, s[i].usn, s[i].subject, &s[i].ia);
    printf("%-8s %-8s %-8s %s\\n", "Name", "USN", "Subject", "IA");
    for (int i = 0; i < 2; i++)
        printf("%-8s %-8s %-8s %d\\n", s[i].name, s[i].usn, s[i].subject, s[i].ia);
    return 0;
}
''', run=True, stdin='Asha 1AB01 CP 45\nRavi 1AB02 CP 38\n'))
s += Q(3, 'Create a structure using typedef',
  '`typedef` gives a structure a shorter name so `struct` need not be repeated.',
  code('''
#include <stdio.h>
typedef struct { int x, y; } Point;      /* Point is now a type */
int main(void) {
    Point p = {3, 4};
    printf("(%d, %d)", p.x, p.y);
    return 0;
}
''', run=True))
s += Q(4, 'Structure: definition, syntax, declaring and accessing members (also Q5, Q6)',
  'A <b>structure</b> groups variables of different types under one name.',
  ('s', ['Define with `struct tag { members; };` (members listed with their types, ends with `;`).', 'Declare variables: `struct tag v;`', 'Initialise: `struct tag v = {values};`',
         'Access with the dot operator `v.member`; through a pointer use `p->member`.']),
  code('''
#include <stdio.h>
struct Book { char title[20]; float price; };      /* steps 1 */
int main(void) {
    struct Book b = {"C Basics", 350.5};           /* steps 2, 3 */
    struct Book *p = &b;
    printf("%s %.1f %.1f", b.title, b.price, p->price);   /* step 4 */
    return 0;
}
''', run=True))
s += Q(7, 'Display book details using a structure',
  code('''
#include <stdio.h>
struct Book { int id; char title[30]; char author[20]; float price; };
int main(void) {
    struct Book b;
    scanf("%d %s %s %f", &b.id, b.title, b.author, &b.price);
    printf("ID: %d\\nTitle: %s\\n", b.id, b.title);
    printf("Author: %s\\nPrice: %.2f", b.author, b.price);
    return 0;
}
''', run=True, stdin='101 Let_Us_C Kanetkar 399.5\n'))
s += Q(8, 'Union: declare, initialise. Structure vs union (also Q9)',
  'A <b>union</b> holds several members that <b>share the same memory</b>; only one is valid at a time. Declared like a structure with `union`. Only the <b>first</b> member can be initialised in the declaration.',
  tbl([['Structure', 'Union'], ['Keyword `struct`', 'Keyword `union`'], ['Each member has its own memory', 'All members share one memory'], ['Size = sum of members (plus padding)', 'Size = largest member'],
       ['All members usable together', 'Only the last written member is valid'], ['Use: records', 'Use: save memory, one of several forms']], [1, 1]),
  code('''
#include <stdio.h>
struct S { int i; float f; char c; };
union  U { int i; float f; char c; };
int main(void) {
    union U u = {65};                    /* initialises first member */
    printf("struct %zu, union %zu, u.i = %d", sizeof(struct S), sizeof(union U), u.i);
    return 0;
}
''', run=True))
s += Q(10, 'Student structure with Roll, name, marks: input and display',
  code('''
#include <stdio.h>
struct Student { int roll; char name[30]; float marks; };
int main(void) {
    struct Student s;
    scanf("%d %s %f", &s.roll, s.name, &s.marks);
    printf("Roll: %d, Name: %s, Marks: %.1f", s.roll, s.name, s.marks);
    return 0;
}
''', run=True, stdin='7 Meera 88.5\n'))
s += Q(11, 'Five students: result table and highest mark',
  code('''
#include <stdio.h>
struct Student { int roll; char name[20]; int marks; };
int main(void) {
    struct Student s[5];
    int top = 0;
    for (int i = 0; i < 5; i++) {
        scanf("%d %s %d", &s[i].roll, s[i].name, &s[i].marks);
        if (s[i].marks > s[top].marks) top = i;
    }
    printf("Roll Name   Marks\\n");
    for (int i = 0; i < 5; i++)
        printf("%-4d %-6s %d\\n", s[i].roll, s[i].name, s[i].marks);
    printf("Highest: %s (%d)", s[top].name, s[top].marks);
    return 0;
}
''', run=True, stdin='1 Asha 78\n2 Ravi 91\n3 Meera 85\n4 Kiran 62\n5 Neha 88\n'))

s += SEC('Dynamic memory')
s += Q(12, 'malloc(), calloc(), free(), realloc()',
  tbl([['Function', 'Purpose', 'Syntax'], ['`malloc`', 'allocate n bytes, <b>uninitialised</b>', '`p = (int*)malloc(n * sizeof(int));`'], ['`calloc`', 'allocate n items, <b>set to 0</b>', '`p = (int*)calloc(n, sizeof(int));`'],
       ['`realloc`', 'resize an earlier block, contents kept', '`p = realloc(p, new_size);`'], ['`free`', 'release the block back to the system', '`free(p);`']], [0.8, 2, 2.6]),
  'All are in `stdlib.h`. `malloc`, `calloc` and `realloc` return `NULL` on failure, so check it.',
  code('''
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    int *p = malloc(3 * sizeof(int));
    if (p == NULL) return 1;
    for (int i = 0; i < 3; i++) p[i] = i + 1;
    p = realloc(p, 5 * sizeof(int));              /* grow to 5 */
    p[3] = 4; p[4] = 5;
    for (int i = 0; i < 5; i++) printf("%d ", p[i]);
    free(p);
    return 0;
}
''', run=True))
s += Q(13, 'malloc() vs calloc()',
  tbl([['malloc', 'calloc'], ['One argument: total bytes', 'Two arguments: count and size'], ['Memory holds <b>garbage</b>', 'Memory set to <b>zero</b>'], ['Slightly faster', 'Slightly slower (zeroing)'],
       ['`malloc(5 * sizeof(int))`', '`calloc(5, sizeof(int))`']], [1, 1]))
s += Q(14, 'Dynamic memory allocation: what and why',
  'Allocating memory <b>at run time</b> from the heap with `malloc`/`calloc` instead of fixing sizes at compile time.',
  ('b', ['Array size is often unknown until the program runs.', 'No waste: allocate exactly what is needed; resize with `realloc`.', 'Memory outlives the function that created it.',
         'Needed for linked lists and trees. Must be released with `free` to avoid leaks.']))

s += SEC('File handling')
s += Q(15, 'File operations (also Q18)',
  'Declare `FILE *fp;` (from `stdio.h`). Basic operations and their functions:',
  tbl([['Operation', 'Function'], ['Open / create', '`fopen(name, mode)`'], ['Close', '`fclose(fp)`'], ['Read a char / write a char', '`fgetc` / `fputc`'], ['Read / write a line', '`fgets` / `fputs`'],
       ['Formatted read / write', '`fscanf` / `fprintf`'], ['Binary read / write', '`fread` / `fwrite`'], ['Move position', '`fseek`, `ftell`, `rewind`'], ['Test end of file', '`feof`']], [1.6, 2.6]))
s += Q(16, 'fprintf() and fscanf()',
  '`fprintf(fp, "format", args)` writes formatted text to a file; `fscanf(fp, "format", &args)` reads formatted data from a file. They work like `printf`/`scanf` with an extra file pointer.',
  code('''
#include <stdio.h>
int main(void) {
    FILE *fp = fopen("data.txt", "w");
    if (fp == NULL) return 1;
    fprintf(fp, "%d %s", 101, "Asha");         /* write */
    fclose(fp);

    int id; char name[20];
    fp = fopen("data.txt", "r");
    if (fp == NULL) return 1;
    fscanf(fp, "%d %s", &id, name);            /* read */
    fclose(fp);
    printf("%d %s", id, name);
    return 0;
}
''', run=True))
s += Q(17, 'Syntax to declare a file',
  code('''
FILE *fp;                            /* file pointer; FILE is defined in stdio.h */
fp = fopen("data.txt", "r");         /* returns NULL if the file cannot be opened */
'''))
s += Q('19, 20', 'File opening modes',
  tbl([['Mode', 'Meaning', 'If file missing', 'Existing data'], ['`"r"`', 'read', 'fails (NULL)', 'kept'], ['`"w"`', 'write', 'created', '<b>erased</b>'], ['`"a"`', 'append at end', 'created', 'kept'],
       ['`"r+"`', 'read and write', 'fails', 'kept'], ['`"w+"`', 'read and write', 'created', '<b>erased</b>'], ['`"a+"`', 'read and append', 'created', 'kept']], [0.7, 1.6, 1.4, 1]),
  'Add `b` for binary files: `"rb"`, `"wb"`, `"ab"`.')

if __name__ == '__main__':
    ok = build_sheet('../Assignment5_Solutions.pdf', 5, 'Unit 5 · Structures, Dynamic Memory and Files', '#1f3a5f', s, '20 questions')
    print('OK' if ok else 'FAILED')
