from sollib import *

s = []
s += SEC('Arrays')
s += Q(1, 'What are arrays and why are they needed?',
  'An <b>array</b> is a collection of elements of the <b>same type</b> stored in contiguous memory under one name, accessed by index (starting at 0).',
  'Needed because storing 100 marks in 100 separate variables is impractical. An array lets you declare once (`int m[100];`) and process everything with a loop.')
s += Q(2, 'How is a 1-D array stored in memory?',
  'Elements sit one after another. Address of `a[i]` = base + i × size of element.',
  work('''
int a[4] = {10, 20, 30, 40};   base = 1000, int = 4 bytes
index    0     1     2     3
value   10    20    30    40
address 1000  1004  1008  1012
'''))
s += Q(3, 'How is a 2-D array stored in memory?',
  'Memory is linear, so C stores it <b>row by row</b> (row-major). Address of `a[i][j]` = base + (i × COLS + j) × size.',
  work('''
int a[2][3] = {{1,2,3},{4,5,6}};   stored as: 1 2 3 | 4 5 6
a[1][2] = base + (1*3 + 2) * 4 = base + 20
'''))
s += Q(4, 'Declare a two-dimensional array',
  code('''
int matrix[3][4];                       /* 3 rows, 4 columns */
int m[2][3] = {{1, 2, 3}, {4, 5, 6}};   /* with initial values */
'''))
s += Q(5, 'Read and display elements of a 1-D array (also Q11: n numbers)',
  code('''
#include <stdio.h>
int main(void) {
    int n, a[50];
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    return 0;
}
''', run=True, stdin='5\n4 8 15 16 23\n'))
s += Q(6, 'Array vs ordinary variable. Rules for declaring a 1-D array',
  tbl([['Ordinary variable', 'Array'], ['Holds one value', 'Holds many values of the same type'], ['One name, one location', 'One name, many consecutive locations'], ['No index', 'Accessed as `a[i]`']], [1, 1]),
  'Syntax: `type name[size];` Rules: size must be a positive constant (or known at compile time); all elements have one type; index runs 0 to size−1; C does not check bounds; the name must follow identifier rules.')
s += Q(7, 'Function; user-defined vs library',
  'A <b>function</b> is a named block of code that does one task and can be called many times.',
  tbl([['User-defined', 'Library'], ['Written by the programmer', 'Already written, provided with the compiler'], ['Needs declaration + definition', 'Only needs `#include`'], ['`int add(int a, int b)`', '`printf`, `sqrt`, `strlen`']], [1, 1]))
s += Q(8, 'Sum of the diagonal elements of a 2-D matrix',
  code('''
#include <stdio.h>
int main(void) {
    int a[3][3] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, sum = 0;
    for (int i = 0; i < 3; i++) sum += a[i][i];   /* main diagonal */
    printf("Sum = %d", sum);
    return 0;
}
''', run=True))
s += Q(9, 'Declaration and initialisation of 1-D and 2-D arrays',
  code('''
#include <stdio.h>
int main(void) {
    int a[5] = {1, 2, 3, 4, 5};        /* 1-D, full */
    int b[] = {7, 8, 9};               /* size taken from list: 3 */
    int c[5] = {1, 2};                 /* rest become 0 */
    int d[2][3] = {{1, 2, 3}, {4, 5, 6}};
    printf("%d %zu %d %d", a[4], sizeof b / sizeof b[0], c[4], d[1][2]);
    return 0;
}
''', run=True))
s += Q(10, '2-D vs 1-D array',
  tbl([['1-D', '2-D'], ['One index: `a[i]`', 'Two indices: `a[i][j]`'], ['A list', 'A table of rows and columns'], ['`int a[5];`', '`int a[3][4];`'], ['One loop', 'Nested loops'],
       ['Size = n × size of type', 'Size = rows × cols × size of type']], [1, 1]))
s += Q(12, 'Smallest number in an array',
  code('''
#include <stdio.h>
int main(void) {
    int n, a[50];
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    int min = a[0];
    for (int i = 1; i < n; i++) if (a[i] < min) min = a[i];
    printf("Smallest = %d", min);
    return 0;
}
''', run=True, stdin='5\n9 4 7 2 8\n'))
s += Q('12b', 'Read and display a 3 × 3 matrix',
  code('''
#include <stdio.h>
int main(void) {
    int a[3][3];
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) scanf("%d", &a[i][j]);
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) printf("%d ", a[i][j]);
        printf("\\n");
    }
    return 0;
}
''', run=True, stdin='1 2 3 4 5 6 7 8 9\n'))
s += Q(13, 'MARKS[20][5]: subject averages, student averages, count below 50, display',
  code('''
#include <stdio.h>
#define ST 20
#define SUB 5
int main(void) {
    int m[ST][SUB], below = 0;
    for (int i = 0; i < ST; i++) for (int j = 0; j < SUB; j++) scanf("%d", &m[i][j]);

    for (int j = 0; j < SUB; j++) {                  /* (a) column averages */
        int t = 0;
        for (int i = 0; i < ST; i++) t += m[i][j];
        printf("Subject %d avg = %.2f\\n", j + 1, (float)t / ST);
    }
    for (int i = 0; i < ST; i++) {            /* (b) row avg, (c) count, (d) display */
        int t = 0;
        printf("Student %d:", i + 1);
        for (int j = 0; j < SUB; j++) { t += m[i][j]; printf(" %d", m[i][j]); }
        float avg = (float)t / SUB;
        if (avg < 50) below++;
        printf("  avg = %.1f\\n", avg);
    }
    printf("Students below 50 = %d", below);
    return 0;
}
''', run=True, stdin=' '.join(str(40 + (i * 7 + j * 13) % 50) for i in range(20) for j in range(5)) + '\n', maxout=9, instr='100 marks (20 students × 5 subjects)'))

s += SEC('Strings')
s += Q(14, 'String: declaration, initialisation and I/O',
  'A <b>string</b> is a char array ended by the null character `\\0`. Size must include it.',
  code('''
#include <stdio.h>
int main(void) {
    char a[10] = "Hello";               /* stored as H e l l o \\0 */
    char b[] = {'H', 'i', '\\0'};
    char name[30], line[50];
    scanf("%s", name);                  /* reads up to first space, no & */
    getchar();                          /* consume the newline */
    fgets(line, sizeof line, stdin);    /* reads a whole line with spaces */
    printf("%s %s | %s| ", a, b, name);
    puts(line);
    return 0;
}
''', run=True, stdin='Asha\nI like C\n'))
s += Q(15, 'Four string library functions (string.h)',
  tbl([['Function', 'Purpose', 'Example → result'], ['`strlen(s)`', 'length, without `\\0`', '`strlen("hello")` → 5'], ['`strcpy(d, s)`', 'copy s into d', '`strcpy(d, "hi")` → d is "hi"'],
       ['`strcat(d, s)`', 'append s to d', '`"ab"` + `"cd"` → "abcd"'], ['`strcmp(a, b)`', '0 if equal, &lt;0 if a&lt;b, &gt;0 if a&gt;b', '`strcmp("a","b")` → negative']], [1, 1.6, 2]),
  code('''
#include <stdio.h>
#include <string.h>
int main(void) {
    char d[20] = "ab";
    strcat(d, "cd");
    printf("%s %zu %d", d, strlen(d), strcmp("a", "b") < 0);
    return 0;
}
''', run=True))
s += Q(16, 'Palindrome check without built-ins',
  code('''
#include <stdio.h>
int main(void) {
    char s[50];
    int len = 0, ok = 1;
    scanf("%s", s);
    while (s[len] != '\\0') len++;                /* own strlen */
    for (int i = 0; i < len / 2; i++)
        if (s[i] != s[len - 1 - i]) { ok = 0; break; }
    printf("%s", ok ? "Palindrome" : "Not a palindrome");
    return 0;
}
''', run=True, stdin='madam\n'))
s += Q(17, 'Functions for reading and writing strings',
  tbl([['Function', 'Use', 'Note'], ['`scanf("%s", s)`', 'read a word', 'stops at whitespace; no `&`'], ['`fgets(s, n, stdin)`', 'read a line', 'safe, keeps `\\n`'], ['`gets(s)`', 'read a line', '<b>unsafe</b>, removed in C11'],
       ['`printf("%s", s)`', 'write a string', 'no newline added'], ['`puts(s)`', 'write a string', 'adds newline'], ['`getchar` / `putchar`', 'one char at a time', '']], [1.4, 1, 1.8]))

s += SEC('Functions')
s += Q(18, 'Advantages of functions',
  ('b', ['<b>Reuse</b>: write once, call many times.', '<b>Modularity</b>: big problem split into small parts.', '<b>Less code</b>, no repetition.', '<b>Easy debugging</b> and testing of each part.', '<b>Readability</b> and teamwork.']))
s += Q(19, 'Call by value vs call by reference',
  tbl([['Call by value', 'Call by reference'], ['A <b>copy</b> of the value is passed', 'The <b>address</b> is passed (pointers)'], ['Changes do not affect the caller', 'Changes affect the caller'],
       ['`f(x)`, `void f(int a)`', '`f(&x)`, `void f(int *a)`'], ['More memory (copy)', 'Direct access, can return many results']], [1, 1]))
s += Q(20, 'Call by value program',
  code('''
#include <stdio.h>
void change(int x) { x = 99; printf("inside: %d\\n", x); }   /* x is a copy */
int main(void) {
    int a = 5;
    change(a);
    printf("a = %d", a);                /* unchanged */
    return 0;
}
''', run=True))
s += Q(21, 'Call by reference program',
  code('''
#include <stdio.h>
void change(int *x) { *x = 99; }        /* x holds the address of a */
int main(void) {
    int a = 5;
    change(&a);
    printf("a = %d", a);                /* changed */
    return 0;
}
''', run=True))
s += Q(22, 'Prime number using a function',
  code('''
#include <stdio.h>
int isPrime(int n) {
    if (n < 2) return 0;
    for (int i = 2; i * i <= n; i++)
        if (n % i == 0) return 0;
    return 1;
}
int main(void) {
    int n;
    scanf("%d", &n);
    printf("%d is %s", n, isPrime(n) ? "prime" : "not prime");
    return 0;
}
''', run=True, stdin='29\n'))
s += Q(23, 'Swap two numbers using a function',
  code('''
#include <stdio.h>
void swap(int *a, int *b) { int t = *a; *a = *b; *b = t; }
int main(void) {
    int x = 10, y = 20;
    swap(&x, &y);
    printf("x = %d, y = %d", x, y);
    return 0;
}
''', run=True))
s += Q(24, 'Length of a string',
  code('''
#include <stdio.h>
int main(void) {
    char s[50];
    int n = 0;
    scanf("%s", s);
    while (s[n] != '\\0') n++;
    printf("Length = %d", n);
    return 0;
}
''', run=True, stdin='computer\n'))
s += Q(25, 'Compare two strings',
  code('''
#include <stdio.h>
int main(void) {
    char a[50], b[50];
    int i = 0;
    scanf("%s %s", a, b);
    while (a[i] != '\\0' && a[i] == b[i]) i++;
    if (a[i] == b[i]) printf("Equal");     /* both ended together */
    else printf("Not equal");
    return 0;
}
''', run=True, stdin='apple apply\n'))
s += Q(26, 'Actual vs formal parameters',
  tbl([['Actual (arguments)', 'Formal (parameters)'], ['In the function <b>call</b>', 'In the function <b>definition</b>'], ['Values / expressions: `add(x, 5)`', 'Variables: `int add(int a, int b)`'],
       ['Supply the data', 'Receive the data (copies)']], [1, 1]),
  code('''
#include <stdio.h>
int add(int a, int b) { return a + b; }   /* a, b formal */
int main(void) {
    int x = 3;
    printf("%d", add(x, 5));              /* x, 5 actual */
    return 0;
}
''', run=True))
s += Q(27, 'Factorial using a function',
  code('''
#include <stdio.h>
long fact(int n) {
    long f = 1;
    for (int i = 2; i <= n; i++) f *= i;
    return f;
}
int main(void) {
    printf("5! = %ld", fact(5));
    return 0;
}
''', run=True))
s += Q(28, 'Fibonacci series using a function',
  code('''
#include <stdio.h>
void fib(int n) {
    int a = 0, b = 1;
    for (int i = 0; i < n; i++) {
        printf("%d ", a);
        int c = a + b; a = b; b = c;
    }
}
int main(void) { fib(8); return 0; }
''', run=True))
s += Q(29, 'Own strlen, strcpy, strcat and strcmp',
  code('''
#include <stdio.h>
int mylen(const char *s) { int n = 0; while (s[n]) n++; return n; }
void mycpy(char *d, const char *s) { int i = 0; while ((d[i] = s[i]) != '\\0') i++; }
void mycat(char *d, const char *s) {
    int n = mylen(d), i = 0;
    while ((d[n + i] = s[i]) != '\\0') i++;
}
int mycmp(const char *a, const char *b) {
    int i = 0;
    while (a[i] && a[i] == b[i]) i++;
    return a[i] - b[i];                   /* 0 if equal */
}
int main(void) {
    char a[30] = "Hello", b[30];
    mycpy(b, "World");
    mycat(a, b);
    printf("%s %d %d", a, mylen(a), mycmp("abc", "abd") < 0);
    return 0;
}
''', run=True))

s += SEC('Predict the output')
s += Q(1, 'int n[3][3] = {2,4,3, 6,8,5, 3,5,1};\nprintf("%d %d %d", *n, n[3][3], n[2][2]);',
  ('b', ['`*n` is the address of `n[0]` (an `int *`), printed with `%d`: a <b>garbage number</b> (address). Wrong specifier.',
         '`n[3][3]` is outside the array (valid 0 to 2): <b>garbage</b>, undefined behaviour.', '`n[2][2]` = <b>1</b>.']))
s += Q(2, 'for i, j: printf("\\n%d %d", n[i][j], *(*(n + i) + j));',
  '`*(*(n+i)+j)` is the same as `n[i][j]`, so every element prints twice, row by row.',
  code('x', out='2 2\n4 4\n3 3\n6 6\n8 8\n5 5\n3 3\n5 5\n1 1', show='(rows)  2 2 | 4 4 | 3 3\n        6 6 | 8 8 | 5 5\n        3 3 | 5 5 | 1 1'))
s += Q(3, 'char c[2] = "A"; printf("\\n%c", c[0]); printf("\\n%s", c);', code('x', out='A\nA', show='c = { \'A\', \'\\0\' }'), 'Both lines print `A`: `"A"` fits exactly in 2 bytes (`A` and `\\0`).')
s += Q(4, 'char s[] = "Get organised! learn C!!";\nprintf("\\n%s", &s[2]); printf("\\n%s", s); printf("\\n%s", &s); printf("\\n%c", s[2]);',
  code('x', out='t organised! learn C!!\nGet organised! learn C!!\nGet organised! learn C!!\nt', show='(4 lines)'),
  '`&s[2]` starts from index 2. `s` and `&s` both point to the start (same address), so the full string prints. `s[2]` is the character `t`.')
s += Q(5, 'char str1[] = {\'H\',\'e\',\'l\',\'l\',\'o\'}; char str2[] = "Hello";\nprintf("\\n%s", str1); printf("\\n%s", str2);',
  '`str2` prints <b>Hello</b>. `str1` has <b>no `\\0`</b>, so `%s` prints `Hello` and keeps reading memory until it hits a zero byte: garbage may follow (undefined behaviour).')
s += Q(6, 'printf("%c", "abcdefgh"[4]);', 'A string literal is an array, so `"abcdefgh"[4]` is its 5th character: <b>e</b>.')

s += SEC('Find the errors')
s += Q(1, 'int twod[ ][ ] = {2,4,6,8};', '<b>Error</b>: only the <b>first</b> dimension may be omitted. Write `twod[][2]` or `twod[2][2]`.')
s += Q(2, 'int three[3][ ] = {2,4,3, 6,8,2, 2,3,1};', '<b>Error</b>: the column size is missing. Write `three[3][3]` (or `three[][3]`).')
s += Q(3, 'char arr[8] = "Rhombus"; for (i=0; i<=7; i++) printf("\\n%d", *arr); arr++;',
  ('b', ['`arr++` is an <b>error</b>: an array name is a constant address and cannot be modified. Use a pointer (`char *p = arr; p++`).',
         'Also, `*arr` never changes, so the loop prints 82 (ASCII of `R`) eight times; use `arr[i]` to print each character.']))
s += Q(4, 'char *str1 = "United"; char *str2 = "Front"; char *str3; str3 = strcat(str1, str2);',
  ('b', ['`strcat` writes into `str1`, which points to a <b>read-only string literal</b> with no spare space: crash / undefined behaviour.',
         'Use an array big enough: `char str1[20] = "United";`', '`#include <string.h>` is also missing.']))

if __name__ == '__main__':
    ok = build_sheet('../Assignment3_Solutions.pdf', 3, 'Unit 3 · Arrays, Strings and Functions', '#1f3a5f', s, '29 questions + 6 outputs + 4 errors')
    print('OK' if ok else 'FAILED')
