from lib import *
s = []

# ================================================================= 1
s += H1('1. Structure of a C Program')
s += [P('C is a general-purpose, block-structured, procedural, imperative language. It was invented in the early 1970s at Bell Labs, standardised by ANSI in 1989 (<b>ANSI C / C89</b>) and revised in 1999 (<b>C99</b>). It is small (only 32 keywords in ANSI C, about 20 commonly used), fast (compiles close to the hardware) and portable (a program written on one system runs with little or no modification on another).')]
s += [H2('1.1 Sections of a C program')]
s += TABLE([['Section', 'Description', 'Example'],
            ['1. Documentation', 'Comments giving purpose, author, date', '`/* Author: A. Kumar, 2026 */`'],
            ['2. Preprocessor / link', '`#include` and `#define` lines, processed <i>before</i> compilation', '`#include <stdio.h>`  `#define PI 3.14159`'],
            ['3. Global declarations', 'Global variables and function prototypes, visible to the whole file', '`int global_var = 10;`  `int square(int x);`'],
            ['4. main() function', 'Entry point; every program has exactly one main(); contains local declarations and statements', '`int main(void) { ... return 0; }`'],
            ['5. User-defined functions', 'Other functions written by the programmer, called from main() or each other', '`int square(int x) { return x*x; }`']], [1.5, 3.4, 2.6])
s += CODE('''
/* ----- program to print the square of a number ----- */
#include <stdio.h>              /* preprocessor directive          */
#define PI 3.14159              /* symbolic constant               */
int square(int x);              /* function prototype              */
int global_var = 10;            /* global variable                 */

int main(void) {                /* main() function                 */
    int a = 10;                 /* local variable                  */
    printf("The square of %d is %d\\n", a, square(a));
    return 0;
}

int square(int x) {             /* user-defined function           */
    return x * x;
}
''', run=True, label='Full structure of a C program')
s += [H2('1.2 Comments')]
s += BUL(['`/* ... */` – multi-line comment; everything between the markers is ignored by the compiler.', '`// ...` – single-line comment (C99 onward).', 'Comments <b>cannot be nested</b>: `/* a /* b */ c */` is invalid because the first `*/` ends the comment.', 'Good practice: start every program with a comment giving its purpose, author and date.'])
s += [H2('1.3 Header files')]
s += [P('`#include <file>` includes a standard header (angle brackets – searched in the system directories); `#include "file"` includes a user-defined header (double quotes – searched in the current folder first). Header files end in `.h` and contain <i>declarations</i> of library functions; the actual code is brought in at the link stage.')]
s += TABLE([['Header', 'Purpose', 'Typical functions'],
            ['stdio.h', 'Standard input/output', 'printf, scanf, getchar, putchar, fopen'],
            ['math.h', 'Mathematical functions', 'sqrt, pow, sin, cos, fabs, floor, ceil'],
            ['string.h', 'String handling', 'strlen, strcpy, strcmp, strcat'],
            ['stdlib.h', 'Memory allocation, conversions, exit()', 'malloc, free, atoi, rand, exit'],
            ['ctype.h', 'Character tests', 'isdigit, isalpha, isupper, toupper'],
            ['limits.h / float.h', 'Limits of the integer / float types', 'INT_MAX, FLT_MAX']], [1.4, 2.8, 3.3])
s += NOTE('`main()` returns an `int`. `return 0;` tells the operating system the program finished successfully; a non-zero value signals an error. Every statement ends with a semicolon; `\\n` produces a newline.')
s += RECALL(['5 sections: documentation, link/preprocessor, global declarations, main(), user-defined functions.', 'Comments: `/* multi */` or `// single`; they never nest.', 'Every statement ends with `;`.', '`#include <stdio.h>` is needed for printf/scanf.', 'Exactly one `main()`; `return 0` = success.'])

# ================================================================= 2
s += H1('2. Compiling and Executing C Programs')
s += [P('A C source file (e.g. `prog.c`) is a high-level program. The CPU cannot run it directly; it must be translated into machine instructions by a <b>compiler</b>. The compiler translates the whole program and reports all errors at the end. The file must be saved with the `.c` extension.')]
s += [H2('2.1 The compilation pipeline')]
s += TABLE([['Stage', 'Tool', 'Input → Output', 'What happens'],
            ['1. Preprocessing', 'cpp', '.c → expanded .c (.i)', 'Expands `#include`, `#define`, macros; strips comments'],
            ['2. Compilation', 'cc1', '.i → .s', 'Checks syntax; converts to assembly source'],
            ['3. Assembly', 'as', '.s → .o', 'Converts assembly to machine (object) code'],
            ['4. Linking', 'ld', '.o + libraries → executable', 'Combines object files and library code into `a.out`'],
            ['5. Loading', 'loader / OS', 'executable → RAM', 'Copies the program into memory and starts it']], [1.3, 0.9, 2.2, 3.1])
s += CODE('''
gcc prog.c                 # compile + link; output is a.out by default
./a.out                    # run it
gcc -o prog prog.c         # choose the output name; run with ./prog
gcc -Wall prog.c           # switch on all common warnings (recommended)
gcc -E prog.c -o prog.i    # stop after preprocessing
gcc -S prog.c              # stop after compilation -> prog.s
gcc -c prog.c              # stop after assembling -> prog.o
gcc prog.c -lm             # link the maths library (needed for sqrt, pow)
''', label='GCC commands')
s += [H2('2.2 Kinds of errors')]
s += TABLE([['Error', 'When detected', 'Example'],
            ['Syntax error', 'Compile time – no executable is produced', 'Missing `;`, unbalanced braces, misspelt keyword'],
            ['Linker error', 'Link time', '`undefined reference to sqrt` (forgot `-lm`), misspelt function name'],
            ['Run-time error', 'While running', 'Division by zero, invalid memory access'],
            ['Logical error', 'Never reported – wrong output', 'Using `=` instead of `==`, wrong formula']], [1.4, 2.6, 3.5])
s += NOTE('If compilation fails, no `a.out` is created. Fix the errors and recompile. A program can compile without a single error and still give wrong answers – those are logical errors, found only by testing.')
s += RECALL(['Stages: preprocessing → compilation → assembly → linking → loading.', '`gcc prog.c` produces `a.out`; `./a.out` runs it.', '`gcc -o name prog.c` names the output.', 'Add `-lm` to link math.h functions.', 'The compiler reports all errors together at the end.'])
s += H1('3. Constants, Variables and Data Types')
s += [H2('3.1 Constants (literals)')]
s += [P('<b>Constants</b> (literals) are fixed values that do not change while the program runs; <b>variables</b>, by contrast, are named locations whose value can change.')]
s += TABLE([['Type', 'Examples', 'Notes'],
            ['Integer', '123, −321, 0, +78', 'Digits only – no spaces, commas or `$` (15 750, 20,000 and $1000 are invalid)'],
            ['Octal', '037, 0435', 'Leading 0; digits 0–7 only'],
            ['Hexadecimal', '0x2F, 0X9F, 0xbcd', 'Prefix `0x` or `0X`'],
            ['Real (floating)', '17.548, −0.75, 215., 0.65e4, 12e-2', '`e` means "× 10 to the power"; 0.65e4 = 6500'],
            ['Character', "'A', '5', ';'", 'Single quotes, exactly one character; stored as its ASCII integer'],
            ['String', '"Hello", "1234"', 'Double quotes; stored with a hidden `\\0` terminator']], [1.4, 2.4, 3.7])
s += WARN('A leading zero makes an integer <b>octal</b>: `x = 0042;` stores 4×8 + 2 = <b>34</b>, not 42. Also, `\'A\'` is a character (one byte, value 65) but `"A"` is a string (two bytes: \'A\' and \'\\0\'). `char grade = "A";` is therefore wrong – write `char grade = \'A\';`.')
s += [H3('Escape sequences')]
s += TABLE([['Seq.', 'Meaning', 'Seq.', 'Meaning'], ['\\n', 'newline', '\\t', 'horizontal tab'], ['\\\\', 'backslash', "\\'", 'single quote'], ['\\"', 'double quote', '\\0', 'null character'], ['\\r', 'carriage return', '\\a', 'alert (bell)'], ['\\b', 'backspace', '\\?', 'question mark']], [0.7, 2, 0.7, 2])
s += [H2('3.2 Variables and identifiers')]
s += [P('A <b>variable</b> is a named data location that holds exactly one value at a time, and that value may change during execution. Every variable has a <b>type</b> (what kind of value, how much memory) and must be <b>declared</b> before use.')]
s += TABLE([['Naming rule', 'Valid', 'Invalid'],
            ['Start with a letter or underscore, never a digit', 'A, marks, _temp, sn123', '1A'],
            ['Only letters, digits and underscore', 'stud_1, marks_test_1', 'cp-marks, %age, (test), test,marks'],
            ['No white space', 'studentName', 'student name'],
            ['Case-sensitive', '`Student` and `student` are different', '—'],
            ['Not a keyword; keep under 63 characters', 'count', 'int, while, float']], [3.2, 2.4, 2])
s += CODE('''
auto     break    case     char     const    continue  default  do
double   else     enum     extern   float    for       goto     if
int      long     register return   short    signed    sizeof   static
struct   switch   typedef  union    unsigned void      volatile while
''', label='The 32 keywords of ANSI C (cannot be used as names)')
s += CODE('''
#include <stdio.h>

int main(void) {
    int age;                 /* declaration            */
    int marks = 95;          /* declaration + initial value */
    float pi = 3.14f;
    char grade = 'A';
    int a, b, c;
    a = b = c = 5;           /* assignment is right-to-left: all become 5 */
    age = 19;
    printf("%d %d %.2f %c %d %d %d\\n", age, marks, pi, grade, a, b, c);
    return 0;
}
''', run=True, label='Declaring and initialising variables')
s += [H3('Read-only variables with const')]
s += [P('A variable declared with `const` can be given a value at declaration but cannot be changed afterwards; the compiler rejects any later assignment. This prevents accidental modification.')]
s += [H2('3.3 Data types')]
s += TABLE([['Category', 'Types'], ['Primary (basic)', 'char, int, float, double'], ['Derived', 'array, function, pointer'], ['User-defined', 'struct, union, enum, typedef'], ['Void', '`void` – "no value"; used for functions that return nothing']], [1.6, 5.8])
s += TABLE([['Type', 'Size (bits)', 'Range', 'Format'],
            ['char', '8', '−128 to 127', '%c'], ['int', '16 (old) / 32 (modern)', '−32768 to 32767 (16-bit);  −2³¹ to 2³¹−1 (32-bit)', '%d'],
            ['float', '32', '≈ 1.17×10⁻³⁸ to 3.40×10³⁸', '%f'], ['double', '64', '≈ 2.22×10⁻³⁰⁸ to 1.79×10³⁰⁸', '%lf (scanf), %f (printf)'], ['void', '—', 'valueless', '—']], [1, 1.8, 3.5, 1.7])
s += TABLE([['Modifier', 'Applies to', 'Effect'],
            ['short / long', 'int, double (long double)', 'Smaller / larger range'],
            ['signed / unsigned', 'int, char', 'signed (default) allows negatives; unsigned is non-negative only and doubles the positive maximum'],
            ['const', 'any', 'Value cannot change after initialisation'],
            ['volatile', 'any', 'Value may change outside the program (hardware register)']], [1.6, 2.2, 3.7])
s += FORMULA('n-bit <b>signed</b> integer: −2<super>n−1</super> to 2<super>n−1</super> − 1.  n-bit <b>unsigned</b> integer: 0 to 2<super>n</super> − 1.  (16 bits: −32768…32767 signed, 0…65535 unsigned.)')
s += RECALL(['Constants are fixed literals; variables are named memory locations.', "'A' is a char (65); \"A\" is a string with a hidden '\\0'.", 'A leading 0 means octal (0042 = 34).', 'Variable names: start with letter/underscore, no spaces, no keywords, case-sensitive.', '4 type categories: primary, derived, user-defined, void.', '`const` forbids later changes; modifiers: short/long, signed/unsigned.'])
s += H1('4. Operators and Expressions')
s += [P('<b>Operators</b> are symbols that perform operations on <b>operands</b>. An <b>expression</b> combines operators, variables, constants and function calls to produce a value. C has eight broad groups: arithmetic, relational, logical, assignment, increment/decrement, conditional, bitwise and special operators.')]
s += [H2('4.1 Arithmetic operators')]
s += TABLE([['Operator', 'Meaning', 'a = 13, b = 5', 'Result'], ['+', 'Addition', 'a + b', '18'], ['-', 'Subtraction', 'a - b', '8'], ['*', 'Multiplication', 'a * b', '65'], ['/', 'Division', 'a / b', '2 (integer division truncates)'], ['%', 'Modulo (remainder)', 'a % b', '3']], [1, 2, 2, 2.5])
s += NOTE('Integer division discards the fraction (13/5 = 2). `%` works only with integers, and in C the result takes the sign of the <i>left</i> operand (−13 % 5 = −3). Division or modulo by zero is a run-time error.')
s += [H2('4.2 Relational and logical operators')]
s += [P('Relational operators compare two values and give <b>1 (true)</b> or <b>0 (false)</b>: `<`, `<=`, `>`, `>=`, `==`, `!=`. Logical operators combine conditions: `&&` (AND – true when <i>both</i> are non-zero), `||` (OR – true when <i>at least one</i> is non-zero) and `!` (NOT – inverts). In C any non-zero value counts as true.')]
s += WARN('Never write `=` when you mean `==`. `if (a = 5)` <i>assigns</i> 5 to a and is always true. Also `&&` and `||` use <b>short-circuit evaluation</b>: in `a && b`, if a is false b is never evaluated; in `a || b`, if a is true b is never evaluated.')
s += [H2('4.3 Assignment and shorthand operators')]
s += TABLE([['Shorthand', 'Equivalent', 'a = 10, b = 3 →'], ['a += b', 'a = a + b', 'a = 13'], ['a -= b', 'a = a - b', 'a = 7'], ['a *= b', 'a = a * b', 'a = 30'], ['a /= b', 'a = a / b', 'a = 3'], ['a %= b', 'a = a % b', 'a = 1']], [1.5, 2, 2.5])
s += [H2('4.4 Increment and decrement')]
s += BUL(['<b>Pre</b>-increment/decrement `++i`, `--i`: the variable is changed <i>first</i>, then the new value is used.', '<b>Post</b>-increment/decrement `i++`, `i--`: the old value is used <i>first</i>, then the variable is changed.'])
s += CODE('''
#include <stdio.h>

int main(void) {
    int x, a = 10, b = 20;
    x = 50 + ++a;          /* a becomes 11 first, x = 61 */
    printf("x=%d a=%d\\n", x, a);
    a = 10;
    x = 50 + a++;          /* uses 10, then a becomes 11, x = 60 */
    printf("x=%d a=%d\\n", x, a);
    a = 10;
    x = a++ + --b;         /* 10 + 19 = 29; a = 11, b = 19 */
    printf("x=%d a=%d b=%d\\n", x, a, b);
    return 0;
}
''', run=True)
s += [H2('4.5 Conditional (ternary) operator')]
s += SYNTAX('<b>condition ? expr_if_true : expr_if_false</b> – the only ternary (3-operand) operator in C; a compact form of if-else that yields a value.')
s += CODE('''
#include <stdio.h>

int main(void) {
    int a = 7, b = 12, x = 10, y;
    y = (x > 9) ? 100 : 200;
    int max = (a > b) ? a : b;
    printf("y = %d, max = %d\\n", y, max);
    return 0;
}
''', run=True)
s += [H2('4.6 Bitwise operators')]
s += [P('Bitwise operators work on the individual bits of <i>integer</i> operands. Take a = 5 = 00000101 and b = 9 = 00001001.')]
s += TABLE([['Operator', 'Name', 'Example', 'Result'], ['&', 'AND (1 only if both bits 1)', 'a & b', '00000001 = 1'], ['|', 'OR (1 if either bit 1)', 'a | b', '00001101 = 13'], ['^', 'XOR (1 if bits differ)', 'a ^ b', '00001100 = 12'],
            ['~', "One's complement (flip all bits)", '~a', '…11111010 = −6'], ['<<', 'Left shift', 'b << 1', '00010010 = 18'], ['>>', 'Right shift', 'b >> 1', '00000100 = 4']], [1, 2.8, 1.5, 2.2])
s += FORMULA('Left shift by n multiplies by 2<super>n</super> (b &lt;&lt; 1 = 9 × 2 = 18); right shift by n divides by 2<super>n</super> (9 &gt;&gt; 1 = 4). `n & 1` is 1 for odd numbers and 0 for even numbers.'.replace('&lt;', '<').replace('&gt;', '>'))
s += [H2('4.7 Special operators, L-value and R-value')]
s += TABLE([['Operator', 'Name', 'Usage'], ['`,`', 'Comma', '`val = (x = 10, y = 5, x + y);` evaluates left to right; the rightmost value is the result (15)'], ['`sizeof`', 'Size of', '`sizeof(int)` – size in bytes, computed at compile time'],
            ['`&` `*`', 'Address-of, dereference', '`&var` gives the address; `*ptr` gives the value at that address'], ['`.` `->`', 'Member access', '`s.field`, `p->field` for structures and unions'], ['`[ ]`', 'Array subscript', '`arr[i]`']], [1, 1.8, 4.6])
s += [P('<b>L-value</b>: an expression that refers to a modifiable memory location – it can appear on the <i>left</i> of `=`. <b>R-value</b>: a data value, any expression – it appears on the right.')]
s += TABLE([['Valid', 'Invalid and why'], ['`A = A + 10;`', '`1 = x;` – a constant is not a memory location'], ['`fx = x*x + 2*x;`', '`x + y = a + b;` – an expression cannot be on the left'], ['`x = (a + b) * (c + d);`', '`x + b = 5;` – an expression cannot be on the left']], [3, 4.4])
s += RECALL(['8 operator groups: arithmetic, relational, logical, assignment, inc/dec, conditional, bitwise, special.', 'Pre (`++i`): change, then use. Post (`i++`): use, then change.', 'Ternary: `cond ? a : b`.', '`&&` and `||` short-circuit.', 'Integer division truncates; `%` needs integers.', 'L-value = modifiable location; R-value = value.'])
