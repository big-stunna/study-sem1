from sollib import *

s = []
s += Q(1, 'Define a recursive function',
  'A function that <b>calls itself</b> to solve a smaller version of the same problem. It needs (1) a <b>base case</b> that stops the calls and (2) a <b>recursive case</b> that moves towards it. Without a base case it recurses forever and the stack overflows.')
s += Q(2, 'Factorial using recursion',
  work('fact(n) = n * fact(n-1),   fact(0) = fact(1) = 1'),
  code('''
#include <stdio.h>
long fact(int n) {
    if (n <= 1) return 1;               /* base case */
    return n * fact(n - 1);             /* recursive case */
}
int main(void) {
    printf("5! = %ld", fact(5));
    return 0;
}
''', run=True))
s += Q(3, 'Features of pointers. Print the address of a variable',
  ('b', ['A pointer stores the <b>address</b> of another variable.', 'Allows call by reference, so a function can change the caller\'s variables.', 'Enables dynamic memory (`malloc`) and data structures (linked lists, trees).',
         'Fast access to array elements; efficient passing of large data.', 'Size of every pointer is the same (8 bytes on 64-bit) whatever it points to.']),
  code('''
#include <stdio.h>
int main(void) {
    int x = 10;
    printf("value = %d\\naddress = %p", x, (void *)&x);   /* &x is the address */
    return 0;
}
''', run=True))
s += Q(4, 'Define a pointer. Declare and initialise it',
  'A <b>pointer</b> is a variable that holds the memory address of another variable. Syntax: `type *name;`',
  code('''
int a = 5;
int *p;          /* declaration: p can hold the address of an int */
p = &a;          /* initialisation: p now points to a */
int *q = &a;     /* declare and initialise together */
int *n = NULL;   /* points to nothing; always initialise */
'''))
s += Q(5, 'Pointers and pointers to pointers',
  'A pointer to pointer (double pointer) stores the address of another <b>pointer</b>: `type **pp;`',
  code('''
#include <stdio.h>
int main(void) {
    int a = 7;
    int *p = &a;        /* p -> a */
    int **pp = &p;      /* pp -> p -> a */
    printf("%d %d %d", a, *p, **pp);
    return 0;
}
''', run=True))
s += Q(6, 'What is pointer arithmetic?',
  'Arithmetic on pointers moves by <b>whole elements</b>, not bytes: `p + n` adds `n × sizeof(*p)` bytes. Allowed: `p + n`, `p - n`, `p++`, `p--`, `p2 - p1` (number of elements between). Not allowed: adding two pointers, multiplying or dividing.',
  code('''
#include <stdio.h>
int main(void) {
    int a[3] = {10, 20, 30};
    int *p = a;                          /* points to a[0] */
    printf("%d %d %d", *p, *(p + 1), *(p + 2));
    p++;                                 /* moves 4 bytes to a[1] */
    printf(" | %d", *p);
    return 0;
}
''', run=True))
s += Q(7, 'Usage of * and & operators',
  tbl([['Operator', 'Name', 'Meaning'], ['`&x`', 'address-of', 'gives the address of variable `x`'], ['`*p`', 'indirection (dereference)', 'gives the value stored at the address in `p`'],
       ['`int *p`', '(in a declaration)', '`*` only says "p is a pointer"']], [0.8, 1.6, 2.6]),
  code('''
#include <stdio.h>
int main(void) {
    int x = 10, *p = &x;
    *p = *p + 5;                         /* changes x through the pointer */
    printf("x = %d, *p = %d", x, *p);
    return 0;
}
''', run=True))
s += Q(8, 'Add two numbers using pointers',
  code('''
#include <stdio.h>
int main(void) {
    int a, b, sum;
    int *pa = &a, *pb = &b;
    scanf("%d %d", pa, pb);              /* pa already holds &a */
    sum = *pa + *pb;
    printf("Sum = %d", sum);
    return 0;
}
''', run=True, stdin='12 30\n'))
s += Q(9, 'What is a pointer? Uses. Factorial using a pointer',
  'A pointer holds an address. Uses: call by reference, dynamic memory, arrays and strings, data structures, function pointers.',
  code('''
#include <stdio.h>
void fact(int n, long *result) {
    *result = 1;
    for (int i = 2; i <= n; i++) *result *= i;   /* result written via pointer */
}
int main(void) {
    long f;
    fact(5, &f);
    printf("5! = %ld", f);
    return 0;
}
''', run=True))
s += Q(10, 'Pointer to pointer (double pointer) example',
  code('''
#include <stdio.h>
int main(void) {
    int x = 5;
    int *p = &x;
    int **pp = &p;
    **pp = 50;                           /* changes x through two levels */
    printf("x = %d, *p = %d, **pp = %d", x, *p, **pp);
    return 0;
}
''', run=True))
s += Q(11, 'Fibonacci series using recursion',
  work('fib(n) = fib(n-1) + fib(n-2),   fib(0) = 0, fib(1) = 1'),
  code('''
#include <stdio.h>
int fib(int n) {
    if (n < 2) return n;                 /* base cases */
    return fib(n - 1) + fib(n - 2);
}
int main(void) {
    for (int i = 0; i < 8; i++) printf("%d ", fib(i));
    return 0;
}
''', run=True))

if __name__ == '__main__':
    ok = build_sheet('../Assignment4_Solutions.pdf', 4, 'Unit 4 · Recursion and Pointers', '#1f3a5f', s, '11 questions')
    print('OK' if ok else 'FAILED')
