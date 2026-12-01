from sollib import *

s = []
s += SEC('Theory')
s += Q(1, 'Structure of a C program',
  ('b', ['<b>Documentation</b>: comments about the program.', '<b>Link / preprocessor</b>: `#include <stdio.h>`, `#define PI 3.14`.',
         '<b>Global declarations</b>: global variables and function prototypes.', '<b>`main()`</b>: execution starts here; declarations then statements.',
         '<b>User-defined functions</b>: written after (or before) `main`.']),
  code('''
#include <stdio.h>              /* link section */
#define PI 3.14                 /* definition */
int total = 0;                  /* global declaration */

int main(void) {                /* main function */
    int r = 2;                  /* local declaration */
    printf("%.2f", PI * r * r); /* executable statement */
    return 0;
}
''', run=True))
s += Q(2, 'Identifiers and keywords',
  '<b>Keywords</b> are reserved words with a fixed meaning (32 in C89: `int`, `if`, `while`, `return`...). They cannot be used as names. <b>Identifiers</b> are names the programmer gives to variables, functions and arrays.',
  tbl([['Keyword', 'Identifier'], ['Predefined, fixed meaning', 'Chosen by the programmer'], ['Always lowercase', 'Any mix of case'], ['32 of them', 'Unlimited']], [1, 1]),
  'Identifier rules: letters, digits and `_` only; cannot start with a digit; no spaces; not a keyword; case-sensitive.')
s += Q(3, 'Operators in C (short note)',
  'An <b>operator</b> is a symbol that acts on operands. By operand count: unary (`++`), binary (`+`), ternary (`?:`).',
  tbl([['Type', 'Operators'], ['Arithmetic', '`+ - * / %`'], ['Relational', '`< > <= >= == !=`'], ['Logical', '`&& || !`'], ['Assignment', '`= += -= *= /= %=`'],
       ['Increment / decrement', '`++ --`'], ['Bitwise', '`& | ^ ~ << >>`'], ['Conditional', '`?:`'], ['Special', '`sizeof , & * . ->`']], [1.3, 3]))
s += Q(4, 'Type casting vs type conversion',
  tbl([['Type conversion (implicit)', 'Type casting (explicit)'], ['Done automatically by the compiler', 'Done by the programmer with `(type)`'],
       ['Smaller type promoted to larger (`int` to `float`)', 'Can go either way, even narrowing'], ['No syntax needed', '`(float)a / b`'],
       ['Safe in general', 'May lose data (`(int)3.9` gives 3)']], [1, 1]),
  code('''
#include <stdio.h>
int main(void) {
    int a = 7, b = 2;
    float x = a / b;            /* conversion after int division */
    float y = (float)a / b;     /* cast first */
    printf("%.1f %.1f", x, y);
    return 0;
}
''', run=True))
s += Q(5, 'Variables and constants. How many types of variables?',
  'A <b>variable</b> is a named memory location whose value can change. A <b>constant</b> is a fixed value (`10`, `3.14`, `\'A\'`, `"hi"`) or a named one made with `const` / `#define`.',
  'By scope and storage, C supports <b>4 kinds</b>: <b>local</b> (inside a function), <b>global</b> (outside all functions), <b>static</b> (keeps value between calls) and <b>register</b> (hint to keep in a CPU register). `extern` refers to a global defined elsewhere.')
s += Q(6, 'Why include &lt;stdio.h&gt;?',
  'It holds the declarations of standard input/output functions (`printf`, `scanf`, `getchar`, `fopen`...) and macros like `NULL`. Without it the compiler does not know their prototypes and warns or fails.')
s += Q(7, 'Header files and their significance',
  'A <b>header file</b> (`.h`) holds declarations (prototypes, macros, types) that are pasted into a program by `#include`. Significance: reuse of library code, a single place for declarations, shorter programs, easier maintenance.',
  tbl([['Header', 'Provides'], ['`stdio.h`', 'I/O'], ['`math.h`', '`sqrt`, `pow`, `sin`'], ['`string.h`', '`strlen`, `strcpy`'], ['`stdlib.h`', '`malloc`, `exit`, `atoi`'], ['`ctype.h`', '`isdigit`, `toupper`']], [1, 3]),
  '`#include <x.h>` searches system folders; `#include "x.h"` searches the current folder first (own headers).')
s += Q(8, 'Program: simple interest and compound interest',
  code('''
#include <stdio.h>
#include <math.h>
int main(void) {
    float p, r, t;
    scanf("%f %f %f", &p, &r, &t);
    float si = p * r * t / 100;
    float ci = p * pow(1 + r / 100, t) - p;
    printf("SI = %.2f\\nCI = %.2f", si, ci);
    return 0;
}
''', run=True, stdin='1000 10 2\n'))
s += Q(9, 'Variables: rules for declaring',
  ('b', ['Letters, digits and underscore only; first character a letter or `_`.', 'No spaces or special symbols; not a keyword.', 'Case-sensitive (`Sum` and `sum` differ).',
         'Declare before use, with a type: `int age;` Initialise optionally: `int age = 18;`']))
s += Q(10, 'Pre- vs post-increment. Output for k=5: i=++k, j=k++, k++, ++k',
  '<b>Pre</b> (`++k`): increment, then use the value. <b>Post</b> (`k++`): use the value, then increment.',
  work('''
k = 5
i = ++k   k becomes 6, i = 6
j = k++   j = 6, then k becomes 7
k++       k = 8
++k       k = 9
'''), ('a', 'Result: <b>i = 6, j = 6, k = 9</b>'))
s += Q(11, 'Input and output statements',
  tbl([['Function', 'Use', 'Example'], ['`scanf`', 'formatted input (needs `&`)', '`scanf("%d", &n);`'], ['`printf`', 'formatted output', '`printf("%d", n);`'],
       ['`getchar` / `putchar`', 'one character in / out', '`c = getchar();`'], ['`gets` / `puts`', 'string in / out (`gets` is unsafe, use `fgets`)', '`puts(s);`']], [1.2, 2, 1.6]))
s += Q(12, 'Bitwise, increment/decrement and logical operators',
  tbl([['Group', 'Operators', 'Example (a=5, b=3)'], ['Bitwise', '`& | ^ ~ << >>`', '`a & b` = 1, `a | b` = 7, `a ^ b` = 6, `a << 1` = 10, `a >> 1` = 2'],
       ['Inc / dec', '`++ --`', '`a++` gives 5 then a=6; `--b` gives 2'], ['Logical', '`&& || !`', '`(a>2 && b>2)` = 1, `(a<2 || b<2)` = 0, `!a` = 0']], [0.9, 1.4, 3.4]))
s += Q(13, 'Point out the errors',
  tbl([['', 'Error', 'Correct'], ['(a)', '`**` is not an operator', '`area = 3.14 * r * r;`'], ['(b)', 'missing operator between the two brackets', '`k = ((a*b)+c) * (2.5*a+b);`'],
       ['(c)', 'none, valid', ''], ['(d)', 'left side of `=` must be a variable', '`vol_of_cyl = 3.14*r*r*h;`'],
       ['(e)', 'spaces in names are not allowed', '`m_inst = rate_of_interest * amount_in_rs;`']], [0.3, 2.4, 2.8]))
s += Q(14, 'Distance in km to metres, feet, inches, centimetres',
  code('''
#include <stdio.h>
int main(void) {
    float km;
    scanf("%f", &km);
    printf("m = %.1f\\nft = %.1f\\nin = %.1f\\ncm = %.1f",
           km * 1000, km * 3280.84, km * 39370.1, km * 100000);
    return 0;
}
''', run=True, stdin='2\n'))
s += Q(15, 'Aggregate and percentage of 5 subjects (max 100 each)',
  code('''
#include <stdio.h>
int main(void) {
    int m1, m2, m3, m4, m5;
    scanf("%d %d %d %d %d", &m1, &m2, &m3, &m4, &m5);
    int total = m1 + m2 + m3 + m4 + m5;
    printf("Aggregate = %d\\nPercentage = %.2f%%", total, total / 5.0);
    return 0;
}
''', run=True, stdin='80 70 90 60 75\n'))
s += Q(16, 'Area and perimeter of a rectangle; area and circumference of a circle',
  code('''
#include <stdio.h>
int main(void) {
    float l, b, r;
    scanf("%f %f %f", &l, &b, &r);
    printf("Rect: area = %.2f, perimeter = %.2f\\n", l * b, 2 * (l + b));
    printf("Circle: area = %.2f, circumference = %.2f",
           3.14159 * r * r, 2 * 3.14159 * r);
    return 0;
}
''', run=True, stdin='4 3 2\n'))
s += Q(17, 'Interchange C and D',
  code('''
#include <stdio.h>
int main(void) {
    int c, d, t;
    scanf("%d %d", &c, &d);
    t = c; c = d; d = t;                  /* use a temporary */
    printf("C = %d, D = %d", c, d);
    return 0;
}
''', run=True, stdin='10 20\n'))
s += Q(18, 'Sum of digits of a five-digit number',
  code('''
#include <stdio.h>
int main(void) {
    int n, sum = 0;
    scanf("%d", &n);
    sum += n % 10;  n /= 10;              /* % gives the last digit, / drops it */
    sum += n % 10;  n /= 10;
    sum += n % 10;  n /= 10;
    sum += n % 10;  n /= 10;
    sum += n;
    printf("Sum = %d", sum);
    return 0;
}
''', run=True, stdin='12345\n'))
s += Q(19, 'Fahrenheit to Centigrade',
  code('''
#include <stdio.h>
int main(void) {
    float f;
    scanf("%f", &f);
    printf("%.2f C", (f - 32) * 5 / 9);
    return 0;
}
''', run=True, stdin='98.6\n'))
s += Q(20, 'Gross salary: DA = 40%, HRA = 20% of basic',
  code('''
#include <stdio.h>
int main(void) {
    float basic;
    scanf("%f", &basic);
    float gross = basic + 0.40 * basic + 0.20 * basic;
    printf("Gross salary = %.2f", gross);
    return 0;
}
''', run=True, stdin='10000\n'))
s += Q(21, '5 escape sequences with a code snippet',
  tbl([['Escape', 'Meaning'], ['`\\n`', 'new line'], ['`\\t`', 'horizontal tab'], ['`\\\\`', 'backslash'], ['`\\"`', 'double quote'], ['`\\a`', 'alert (beep)']], [1, 3]),
  code('''
#include <stdio.h>
int main(void) {
    printf("Name:\\tRam\\n\\"Hello\\" \\\\ C\\n");
    return 0;
}
''', run=True))
s += Q(22, '5 format specifiers with a code snippet',
  tbl([['Spec', 'Meaning'], ['`%d`', 'int'], ['`%f`', 'float / double'], ['`%c`', 'char'], ['`%s`', 'string'], ['`%x`', 'hexadecimal int']], [1, 3]),
  code('''
#include <stdio.h>
int main(void) {
    printf("%d %.1f %c %s %x", 25, 3.5, 'A', "C", 255);
    return 0;
}
''', run=True))
s += Q(23, 'Syntax of comments',
  code('''
// single-line comment (C99)
/* multi-line comment
   spans many lines */
''', ))
s += Q(24, 'Operator precedence with an example',
  'Precedence decides which operator is applied first when an expression has several; higher precedence binds tighter, and associativity breaks ties. Order (high to low): `()`, unary `! ++ --`, `* / %`, `+ -`, relational, `== !=`, `&&`, `||`, `?:`, `=`.',
  work('''
x = 10 + 2 * 3 - 4 / 2
  = 10 + 6 - 2      (* and / first)
  = 14              (then + and - left to right)
'''))
s += Q(25, 'Evaluate x = a + b * c for a=2, b=3, c=4',
  work('''
b * c = 3 * 4 = 12     (* has higher precedence)
a + 12 = 2 + 12 = 14   (+ next)
x = 14                 (= last)
'''))
s += Q(26, 'Decision-making statements',
  tbl([['Statement', 'Use'], ['`if`', 'run a block only if the condition is true'], ['`if-else`', 'choose between two blocks'], ['`else-if` ladder', 'choose among many conditions, first true wins'],
       ['nested `if`', 'an `if` inside another'], ['`switch`', 'choose by the value of one integer / char expression']], [1.2, 3.5]),
  code('''
#include <stdio.h>
int main(void) {
    int n = 7;
    if (n % 2 == 0) printf("even");
    else            printf("odd");
    return 0;
}
''', run=True))
s += Q(27, 'When to prefer a switch?',
  'When one integer or char variable is compared against many <b>constant</b> values (menus, grades, days). It is faster to read than a long else-if ladder. It cannot test ranges, floats or strings.')
s += Q(28, 'Declaration vs definition',
  tbl([['Declaration', 'Definition'], ['Tells the compiler the name and type', 'Creates it: allocates memory / gives the body'], ['No memory allocated', 'Memory allocated'],
       ['Can occur many times', 'Only once'], ['`extern int x;`  `int add(int,int);`', '`int x = 5;`  `int add(int a,int b){...}`']], [1, 1]))
s += Q(29, 'break vs continue',
  tbl([['break', 'continue'], ['Exits the loop (or switch) completely', 'Skips the rest of this iteration only'], ['Control goes to the statement after the loop', 'Control goes to the next iteration'],
       ['Used in loops and switch', 'Used only in loops']], [1, 1]))
s += Q(30, 'printf vs scanf',
  tbl([['printf', 'scanf'], ['Output to screen', 'Input from keyboard'], ['Takes values: `printf("%d", n)`', 'Takes addresses: `scanf("%d", &n)`'], ['Can print text only', 'Needs format specifiers']], [1, 1]))
s += Q(31, 'while vs do-while',
  ('b', ['<b>Same</b>: both repeat while a condition is true.', '<b>while</b>: condition checked first, so body may run 0 times (entry-controlled).',
         '<b>do-while</b>: body runs first, so at least once; ends with `;` (exit-controlled).']))
s += Q(32, 'Leap year',
  'Leap if divisible by 400, or divisible by 4 but not by 100.',
  code('''
#include <stdio.h>
int main(void) {
    int y;
    scanf("%d", &y);
    if ((y % 400 == 0) || (y % 4 == 0 && y % 100 != 0)) printf("%d is a leap year", y);
    else printf("%d is not a leap year", y);
    return 0;
}
''', run=True, stdin='2024\n'))
s += Q(33, 'Sum of even numbers using a loop (up to n)',
  code('''
#include <stdio.h>
int main(void) {
    int n, sum = 0;
    scanf("%d", &n);
    for (int i = 2; i <= n; i += 2) sum += i;
    printf("Sum = %d", sum);
    return 0;
}
''', run=True, stdin='10\n'))
s += Q(34, 'Iterative statements',
  tbl([['Loop', 'Syntax', 'Checks'], ['`for`', '`for (init; cond; update) stmt;`', 'before each pass, count known'], ['`while`', '`while (cond) stmt;`', 'before each pass'],
       ['`do-while`', '`do stmt; while (cond);`', 'after each pass, runs at least once']], [0.8, 2.6, 2.2]),
  code('''
#include <stdio.h>
int main(void) {
    for (int i = 1; i <= 5; i++) printf("%d ", i);
    return 0;
}
''', run=True))
s += Q(35, 'Sum of numbers 1 to n: algorithm, flowchart, program',
  flowbox(['1. Start', '2. Read n', '3. sum = 0, i = 1', '4. While i ≤ n:', '    sum = sum + i', '    i = i + 1', '5. Print sum', '6. Stop'],
          [('start', 'Start'), ('io', 'Read n'), ('proc', 'sum = 0, i = 1'), ('loop', 'i <= n ?', [('proc', 'sum = sum + i'), ('proc', 'i = i + 1')]), ('io', 'Print sum'), ('stop', 'Stop')]),
  code('''
#include <stdio.h>
int main(void) {
    int n, sum = 0;
    scanf("%d", &n);
    for (int i = 1; i <= n; i++) sum += i;
    printf("Sum = %d", sum);
    return 0;
}
''', run=True, stdin='5\n'))
s += Q(36, 'Fibonacci series up to n terms: algorithm and flowchart',
  flowbox(['1. Start', '2. Read n', '3. a = 0, b = 1, i = 1', '4. While i ≤ n:', '    Print a', '    c = a + b', '    a = b, b = c', '    i = i + 1', '5. Stop'],
          [('start', 'Start'), ('io', 'Read n'), ('proc', 'a=0, b=1, i=1'), ('loop', 'i <= n ?', [('io', 'Print a'), ('proc', 'c = a + b'), ('proc', 'a = b, b = c'), ('proc', 'i = i + 1')]), ('stop', 'Stop')]))
s += Q(37, 'Syntax of nested if and else-if ladder',
  code('''
/* nested if */                     /* else-if ladder */
if (cond1) {                        if (cond1)
    if (cond2) { ... }                  stmt1;
    else       { ... }              else if (cond2)
}                                       stmt2;
else { ... }                        else
                                        stmt3;
'''))
s += Q(38, 'How does switch work without break?',
  'Control jumps to the matching `case` and then <b>falls through</b>: every following case runs until a `break` or the end of the switch.',
  code('''
#include <stdio.h>
int main(void) {
    int n = 2;
    switch (n) {
        case 1: printf("one ");
        case 2: printf("two ");
        case 3: printf("three ");
        default: printf("end");
    }
    return 0;
}
''', run=True, warn_ok=True))
s += Q(39, 'Even or odd using goto',
  code('''
#include <stdio.h>
int main(void) {
    int n;
    scanf("%d", &n);
    if (n % 2 == 0) goto even;
    printf("%d is odd", n);
    goto end;
even:
    printf("%d is even", n);
end:
    return 0;
}
''', run=True, stdin='8\n'))
s += Q(40, 'Else-if ladder: flowchart and program (grade from marks)',
  flowbox(['1. Start', '2. Read m', '3. If m ≥ 75 print A', '4. Else if m ≥ 50 print B', '5. Else print C', '6. Stop'],
          [('start', 'Start'), ('io', 'Read m'), ('if', 'm >= 75 ?', 'Print A', 'next test'), ('if', 'm >= 50 ?', 'Print B', 'Print C'), ('stop', 'Stop')]),
  code('''
#include <stdio.h>
int main(void) {
    int m;
    scanf("%d", &m);
    if (m >= 75)      printf("A");
    else if (m >= 50) printf("B");
    else              printf("C");
    return 0;
}
''', run=True, stdin='62\n'))

s += SEC('Predict the output')
OUT = [
 (1, 'int i=2, j=3, k, l; float a, b;\nk=i/j*j; l=j/i*i; a=i/j*j; b=j/i*i;\nprintf("%d %d %f %f", k, l, a, b);', '0 2 0.000000 2.000000',
  '`i/j` = 2/3 = 0 (integer division), 0×3 = 0. `j/i` = 3/2 = 1, 1×2 = 2. The float variables just store these ints.'),
 (2, 'float a=5, b=2; int c;\nc = a % b;', None, '<b>Error</b>: `%` works only on integers, not floats. Compile-time error.'),
 (3, 'int a, b;\nscanf(" %d %d ", &a, &b);\nprintf("a = %d b = %d", a, b);', None,
  'The trailing space in the format makes `scanf` skip whitespace and keep waiting until a non-blank character is typed, so the program seems stuck. After extra input it prints `a = .. b = ..`. Remove the spaces in the format.'),
 (4, 'int p, q;\nscanf(" %d %d ", p, q);\nprintf("p = %d q =%d", p, q);', None,
  '<b>Error</b>: `&` is missing, so `scanf` writes to the garbage addresses held in `p` and `q`: undefined behaviour, usually a crash. Must be `&p, &q`.'),
 (5, 'int a=300, b, c;\nif (a >= 400) b = 300;\nc = 200;\nprintf("\\n%d %d", b, c);', None,
  'Condition is false, so `b` is never set: it prints a <b>garbage value</b> for `b` and `200` for `c`. `c = 200` is outside the if.'),
 (6, 'int x=10, y=20;\nif (x == y) ;\nprintf("\\n%d %d", x, y);', '10 20', 'The `;` after the condition is an empty statement, so the `if` does nothing and `printf` always runs.'),
 (7, 'int x=3, y=5;\nif (x == 3) printf("\\n%d", x);\nelse ;\nprintf("\\n%d", y);', '3\n5', '`else ;` is empty, so the last `printf` runs in every case: prints 3, then 5.'),
 (8, 'int x=3; float y=3.0;\nif (x == y) printf("x and y are equal");\nelse printf("x and y are not equal");', 'x and y are equal', '`x` is converted to float (3.0) before comparing, and 3.0 is exactly representable.'),
 (9, 'int a=5, b, c;\nb = a = 15;\nc = a < 15;\nprintf("\\na = %d b = %d c = %d", a, b, c);', 'a = 15 b = 15 c = 0', '`b = a = 15` assigns right to left. `a < 15` is false, so `c = 0`.'),
 (10, 'int k = 35;\nprintf("\\n%d %d %d", k==35, k=50, k>40);', '0 50 0',
  'Argument evaluation order is unspecified in C; most compilers (gcc) evaluate right to left: `k>40` = 0 (k is still 35), then `k=50`, then `k==35` = 0. Left to right would give `1 50 1`. Never write code like this.'),
]
for n, src, o, why in OUT:
    s += Q(n, 'Output?', code(src, out=o), why)

s += SEC('Find the errors')
s += Q(1, 'if (\'X\' < \'x\') printf("ascii value of X is smaller than that of x");', 'No error. It compares ASCII values 88 and 120, so it prints the message.')
s += Q(2, 'if (x >= 2) then printf("%d", x);', '<b>Error</b>: `then` does not exist in C. Remove it.')
s += Q(3, 'if x >= 2 printf("%d", x);', '<b>Error</b>: the condition must be inside parentheses: `if (x >= 2)`.')
s += Q(4, 'scanf("%d %d", a, b); if (a > b) ; printf("This is a game"); else printf("You have to play it");',
  ('b', ['`&` missing in `scanf`: should be `&a, &b`.', 'The `;` after `if (a > b)` ends the if, so the following `else` has no matching `if`: compile error. Remove the `;`.']))

if __name__ == '__main__':
    ok = build_sheet('../Assignment2_Solutions.pdf', 2, 'Unit 2 · C Features and Control Structures', '#1f3a5f', s, '40 theory/programs + 10 outputs + 4 errors')
    print('OK' if ok else 'FAILED')
