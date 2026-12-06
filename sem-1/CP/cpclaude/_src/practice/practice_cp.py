import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cplib import *
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(HERE, 'c')
R = json.load(open(os.path.join(C, 'runs.json')))
def src(n): return open(os.path.join(C, n + '.c')).read().rstrip('\n')
Q1 = R['q1'].split('\n')

QS = {
 'i': ('Name the stages a C program passes through from source code to a running program, and state what each does.', None),
 'ii': ('Find the error in the following C code snippet and correct it:', 'int x = 5;\nint *p = &x;\nint *q = &p;'),
 'iii': ('What is the difference between a macro and a function in C?', None),
 'iv': ('What is the difference between a while loop and a do-while loop?', None),
 'v': ('What is dynamic memory allocation? What is the use of free()?', None),
 'vi': ('Convert (25)10 to binary and (1101)2 to decimal.', None),
 'vii': ('What is type casting? Differentiate implicit and explicit conversion with an example.', None),
 'viii': ('Write the output of following code snippet in C:', '#define SQ(x) x * x\nprintf("%d", SQ(2 + 3));'),
 'ix': ('Write the output of following code snippet in C:', 'char s[] = "HELLO";\nprintf("%zu %zu", strlen(s), sizeof(s));'),
 'x': ('Write the output of the following code snippet in C:', 'int a[] = {10, 20, 30, 40};\nint *p = a + 1;\nprintf("%d %d", *p, *(p + 2));'),
 '2a': ('Explain algorithm and flowchart. Write an algorithm and draw a flowchart to find the largest of three numbers. Also write the C program.', None),
 '2b': ('Write a C program to read a sentence, split it into words (tokens) and print each word with a numeric code (the sum of the ASCII values of its letters). Also print the number of tokens. (Example: input: ram reads books)', None),
 '3a': ('Explain break, continue and goto statements with syntax and examples.', None),
 '3b': ('Write a C program to accept two 3 x 3 matrices and print their sum. Also print the transpose of the first matrix.', None),
 '4a': ('What is recursion? Explain the base case and recursive case, and compare recursion with iteration. Define the Ackermann function and evaluate A(2, 2).', None),
 '4b': ('Write a C program to print the first n terms of the Fibonacci series using a recursive function. Draw the recursive calls for fib(4).', None),
 '5a': ('What is the C preprocessor? Explain #include, #define (with and without arguments) and conditional compilation (#ifdef) with examples. Why are brackets needed in macro arguments?', None),
 '5b': ('Write a C program to print the following pattern using loop construct:', '    *\n   ***\n  *****\n *******\n*********'),
 '6a': ('Explain pointer to pointer, array of pointers and pointer to function with syntax and suitable examples.', None),
 '6b': ('Write a C program that swaps two numbers using pointers and finds the largest element of an array using pointer arithmetic.', None),
 '7a': ('What is a structure? Explain how members are accessed, and explain nested structures with an example. How does a union differ from a structure?', None),
 '7b': ('Write a C program to read the details (name, roll number, CGPA) of 3 students using an array of structures, display them and print the topper using a function.', None),
 '8a': ('Explain dynamic memory allocation using malloc(), calloc() and free() with syntax and a suitable example in C.', None),
 '8b': ('Write a C program to write the name and marks of 3 students into a file and then read the file and display its contents.', None),
}
MK = {k: 2 for k in 'i ii iii iv v vi vii viii ix x'.split()}
MK.update({k: 8 for k in QS if k not in MK})
SEC = [('Q1  Short answers', '10 × 2 = 20 marks · answer all', list(MK)[:10]),
       ('Q2  Algorithm and flowchart; tokenisation', '16 marks · any 5 of Q2 to Q8', ['2a', '2b']),
       ('Q3  Jump statements; matrices', '16 marks', ['3a', '3b']),
       ('Q4  Recursion; Fibonacci series', '16 marks', ['4a', '4b']),
       ('Q5  Preprocessor and macros; pattern', '16 marks', ['5a', '5b']),
       ('Q6  Advanced pointers; swap and largest', '16 marks', ['6a', '6b']),
       ('Q7  Structures; array of structures', '16 marks', ['7a', '7b']),
       ('Q8  Dynamic memory; file handling', '16 marks', ['8a', '8b'])]

# ============================================================== question paper only
def paper():
    s = [P('<b>Instructions:</b> 1) Use a ruler to draw flowcharts. 2) Write programs with proper syntax and their expected outputs. 3) Answer all of Q1 and any <b>five</b> of Q2 to Q8. Each of Q2 to Q8 has two parts of 8 marks. <b>Max marks 100 · 3 hours.</b>'), Spacer(1, 4)]
    for title, marks, labels in SEC:
        s += [SECTION(title, marks)]
        for l in labels:
            q, c = QS[l]
            s += [CondPageBreak(30 * mm), Spacer(1, 4), Paragraph(T(f'<b>{l}</b>   ({MK[l]} marks)'), ST('pm', fontName='Sans', fontSize=8.6, textColor=GREY, spaceAfter=2, keepWithNext=1)), QUES(q, c)]
    return s

# ============================================================== solutions
_ITEM = ITEM
def ITEM(label, title, *flow, need=42):
    q, c = QS[label]
    return _ITEM(label, title, QUES(q, c), *flow, need=max(need + 12, 75 if label in ('x',) else 0))
s = []
s += SECTION('Q1  Short answers', '10 × 2 = 20 marks · answer all')
s += ITEM('i', 'Stages from source code to a running program',
    TABLE([['Stage', 'What happens'], ['<b>Preprocessing</b>', '`#include` files are inserted, `#define` macros expanded, comments removed'],
           ['<b>Compilation</b>', 'Syntax is checked and the code is translated to assembly / object code'],
           ['<b>Linking</b>', 'Library code such as `printf` is joined to give one executable (`a.out`)'],
           ['<b>Loading and execution</b>', 'The OS loads the executable into memory and runs it from `main`']], [1.3, 4]))
s += ITEM('ii', 'Error in `int *q = &p;`',
    P('`p` is an `int *`, so `&p` is the address of a pointer: type `int **`. A plain `int *` cannot hold it. `q` must be a <b>pointer to pointer</b>:'),
    SNIP('int x = 5;\nint *p = &x;\nint **q = &p;      /* q holds the address of p */\nprintf("%d", **q); /* 5 */'))
s += ITEM('iii', 'Macro vs function',
    TABLE([['Macro (`#define`)', 'Function'], ['Text is <b>substituted</b> by the preprocessor before compilation', 'Compiled code; <b>called</b> at run time'],
           ['No type checking, no call overhead', 'Type-checked; a call has some overhead'],
           ['Code is copied at every use, so the program grows', 'One copy of the code in memory'],
           ['Can evaluate arguments twice (`MAX(a++, b)`)', 'Arguments are evaluated once']], [1, 1]))
s += ITEM('iv', 'while vs do-while',
    TABLE([['while', 'do-while'], ['Condition is checked <b>before</b> the body (entry-controlled)', 'Condition is checked <b>after</b> the body (exit-controlled)'],
           ['Body may run <b>zero</b> times', 'Body runs <b>at least once</b>'],
           ['`while (c) { ... }`', '`do { ... } while (c);` (note the semicolon)']], [1, 1]))
s += ITEM('v', 'Dynamic memory allocation and `free()`',
    P('<b>Dynamic memory allocation</b> reserves memory <b>at run time</b> from the heap with `malloc()` / `calloc()`, so the size need not be fixed in advance. `free(p)` <b>returns</b> that block to the system. Forgetting it causes a <b>memory leak</b>. Good practice: `free(p); p = NULL;`.'))
s += ITEM('vi', 'Number conversions',
    P('<b>(25)10 to binary:</b> divide by 2 repeatedly and read the remainders upwards.'),
    SNIP('25 / 2 = 12 rem 1\n12 / 2 =  6 rem 0\n 6 / 2 =  3 rem 0\n 3 / 2 =  1 rem 1\n 1 / 2 =  0 rem 1      read upwards: 11001'),
    P('<b>(1101)2 to decimal:</b> 1×8 + 1×4 + 0×2 + 1×1 = 13. So (25)10 = (11001)2 and (1101)2 = (13)10.'))
s += ITEM('vii', 'Type casting; implicit vs explicit',
    P('<b>Type casting</b> converts a value from one data type to another. <b>Implicit</b> conversion is done automatically by the compiler (smaller to larger type, e.g. `int` to `float`). <b>Explicit</b> conversion is forced by the programmer with a cast `(type)`.'),
    CODE('printf("%d ", 7 / 2);         /* integer division */\nprintf("%.1f", (float)7 / 2);  /* explicit cast */', Q1[3]))
s += ITEM('viii', 'Output of the `SQ(2 + 3)` macro',
    P('The macro has no brackets, so the text is replaced as it stands: `2 + 3 * 2 + 3`. Multiplication comes first: 2 + 6 + 3 = 11 (not 25).'),
    CODE('#define SQ(x) x * x\nprintf("%d", SQ(2 + 3));', Q1[0]))
s += ITEM('ix', 'Output of `strlen` and `sizeof` on "HELLO"',
    P('`strlen` counts the characters before `\\0`: 5. `sizeof` gives the array size, which includes the null character: 6.'),
    CODE('char s[] = "HELLO";\nprintf("%zu %zu", strlen(s), sizeof(s));', Q1[1]))
s += ITEM('x', 'Output of the pointer arithmetic program',
    P('`p = a + 1` points to `a[1]` (20). `*(p + 2)` is `a[3]` (40).'),
    CODE('int a[] = {10, 20, 30, 40};\nint *p = a + 1;\nprintf("%d %d", *p, *(p + 2));', Q1[2]))

s += [CondPageBreak(165 * mm)]
s += SECTION('Q2  Algorithm and flowchart; tokenisation', '16 marks · any 5 of Q2 to Q8')
fl = Table([[N(['<b>Start.</b>', 'Read three numbers `a`, `b`, `c`.', 'If `a >= b` and `a >= c`, set `max = a`.', 'Else if `b >= c`, set `max = b`.', 'Else set `max = c`.', 'Print `max`.', '<b>Stop.</b>']),
            IMG(os.path.join(HERE, 'img/largest3_flow.png'), 82)]], colWidths=[CW - 86 * mm, 86 * mm])
fl.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (0, 0), 8)]))
s += ITEM('2a', 'Algorithm, flowchart, largest of three numbers (8)',
    P('An <b>algorithm</b> is a finite, step-by-step list of instructions that solves a problem. A <b>flowchart</b> is the same solution drawn with standard symbols: oval = start / stop, parallelogram = input / output, rectangle = process, diamond = decision, arrows = flow.'),
    fl, CODE(src('p2a'), R['p2a'], side=False), need=150)
s += ITEM('2b', 'Tokenise a sentence and give each word a numeric code (8)',
    P('<b>Logic.</b> `strtok` splits the line at spaces into <b>tokens</b>. For each token the ASCII values of its letters are added to give a numeric code (r + a + m = 114 + 97 + 109 = 320). A counter holds the number of tokens. (Tokenisation is the first step of NLP; mapping words to numbers is how text is made machine-readable.)'),
    CODE(src('p2b'), R['p2b'], side=False))

s += [CondPageBreak(118 * mm)]
s += SECTION('Q3  Jump statements; matrices', '16 marks')
s += ITEM('3a', '`break`, `continue` and `goto` (8)',
    TABLE([['Statement', 'Syntax', 'Effect'],
           ['`break`', '`break;`', 'Leaves the nearest enclosing loop or `switch` immediately'],
           ['`continue`', '`continue;`', 'Skips the rest of the current iteration and goes to the next one'],
           ['`goto`', '`goto label;` ... `label:`', 'Jumps unconditionally to a labelled statement in the same function']], [1, 2, 4]),
    CODE(src('q3a'), R['q3a'], side=False),
    P('`goto` is discouraged because it makes the flow hard to follow (spaghetti code). Its one accepted use is to jump out of deeply nested loops.'), need=100)
s += ITEM('3b', 'Sum of two 3 × 3 matrices and transpose of the first (8)',
    P('<b>Logic.</b> Two nested loops visit every `[i][j]`. Sum: `sum[i][j] = a[i][j] + b[i][j]`. Transpose: print `a[j][i]` in place of `a[i][j]`, which swaps rows and columns.'),
    CODE(src('p3b'), R['p3b'], side=False), need=130)

s += SECTION('Q4  Recursion; Fibonacci series', '16 marks')
s += ITEM('4a', 'Recursion, base case, Ackermann function (8)',
    P('<b>Recursion</b> is a function calling itself to solve a smaller copy of the same problem. Every recursive function needs a <b>base case</b> (stops the calls) and a <b>recursive case</b> (moves towards the base case). Without a base case the calls never end and the stack overflows.'),
    TABLE([['Recursion', 'Iteration'], ['Function calls itself', 'Loop repeats a block'], ['Needs a base case', 'Needs a loop condition'],
           ['Uses stack memory for each call; slower', 'Constant memory; faster'], ['Short, natural code for factorial, Fibonacci, trees', 'Better for simple counting']], [1, 1]),
    P('<b>Ackermann function:</b> A(0, n) = n + 1; A(m, 0) = A(m-1, 1); A(m, n) = A(m-1, A(m, n-1)). Trace of A(2, 2):'),
    SNIP('A(2,2) = A(1, A(2,1))\nA(2,1) = A(1, A(2,0))\nA(2,0) = A(1,1) = A(0, A(1,0)) = A(0, 2) = 3     [A(1,0) = A(0,1) = 2]\nA(2,1) = A(1,3) = 5\nA(2,2) = A(1,5) = 7'),
    CODE(src('p4a'), R['p4a'], side=False), need=130)
s += ITEM('4b', 'Fibonacci series using recursion (8)',
    P('<b>Logic.</b> fib(0) = 0 and fib(1) = 1 are the base cases; every other term is fib(n-1) + fib(n-2). The loop in `main` prints fib(0) to fib(n-1). Fibonacci numbers were first described in Indian prosody (Virahanka, Pingala) while counting metre patterns.'),
    CODE(src('p4b'), R['p4b'], side=False),
    P('<b>Recursive calls for fib(4):</b> fib(2) is evaluated twice, which is why this method is slow for large n.'),
    SNIP('fib(4)\n├── fib(3)\n│   ├── fib(2)\n│   │   ├── fib(1) = 1\n│   │   └── fib(0) = 0       fib(2) = 1\n│   └── fib(1) = 1           fib(3) = 2\n└── fib(2)\n    ├── fib(1) = 1\n    └── fib(0) = 0           fib(2) = 1\nfib(4) = 2 + 1 = 3'), need=110)

s += [CondPageBreak(135 * mm)]
s += SECTION('Q5  Preprocessor and macros; pattern', '16 marks')
s += ITEM('5a', 'The preprocessor, `#define` and conditional compilation (8)',
    P('The <b>preprocessor</b> is a step that runs <b>before</b> compilation. It handles lines starting with `#` by plain text substitution.'),
    TABLE([['Directive', 'Syntax', 'Use'],
           ['`#include`', '`#include <stdio.h>`', 'Inserts the contents of a header file'],
           ['`#define` (constant)', '`#define PI 3.14159`', 'Replaces the name by the value everywhere'],
           ['`#define` (with arguments)', '`#define SQUARE(x) ((x)*(x))`', 'Function-like macro; text is expanded at each use'],
           ['`#ifdef` ... `#endif`', '`#ifdef DEBUG ... #endif`', 'Compiles the block only if the name is defined']], [1.5, 2.4, 3]),
    CODE(src('p5a'), R['p5a'], side=False),
    P('<b>Why brackets:</b> macros only substitute text. `#define SQ(x) x*x` turns `SQ(2+3)` into `2+3*2+3` = 11, while `((x)*(x))` gives `((2+3)*(2+3))` = 25.'), need=110)
s += ITEM('5b', 'Print the pyramid of stars (8)',
    P('<b>Logic.</b> For row `i` (1 to 5): print `5 - i` spaces, then `2i - 1` stars (1, 3, 5, 7, 9).'), CODE(src('p5b'), R['p5b']), need=85)

s += [CondPageBreak(205 * mm)]
s += SECTION('Q6  Advanced pointers; swap and largest', '16 marks')
s += ITEM('6a', 'Pointer to pointer, array of pointers, pointer to function (8)',
    TABLE([['Concept', 'Declaration', 'Meaning'],
           ['<b>Pointer to pointer</b>', '`int **pp = &p;`', 'Holds the address of another pointer; `**pp` is the final value'],
           ['<b>Array of pointers</b>', '`const char *names[3];`', 'An array whose elements are pointers, e.g. a list of strings'],
           ['<b>Pointer to function</b>', '`int (*fp)(int, int) = add;`', 'Holds the address of a function; called as `fp(4, 6)`. Brackets around `*fp` are essential']], [1.4, 2.2, 3.4]),
    CODE(src('p6a'), R['p6a'], side=False), need=150)
s += ITEM('6b', 'Swap with pointers; largest element using pointer arithmetic (8)',
    P('<b>Logic.</b> `swap` receives the <b>addresses</b> (call by reference), so it changes the caller\'s variables. `largest` walks the array with `*(arr + i)`; `arr + i` is the address of `arr[i]`.'),
    CODE(src('p6b'), R['p6b'], side=False), need=100)

s += [CondPageBreak(118 * mm)]
s += SECTION('Q7  Structures; array of structures', '16 marks')
s += ITEM('7a', 'Structure, member access, nested structure; union (8)',
    P('A <b>structure</b> groups variables of different types under one name: `struct Student { char name[20]; float cgpa; };`. Members are accessed with the <b>dot</b> operator (`s.cgpa`), or with the <b>arrow</b> `p->cgpa` through a pointer. In a <b>nested structure</b> one member is itself a structure, accessed with two dots (`s.dob.y`).'),
    CODE(src('p7a'), R['p7a'], side=False),
    P('<b>Union vs structure:</b> in a structure every member has its own memory (size = sum of members). In a `union` all members share one block (size = largest member), so only the last value written is valid.'), need=100)
s += ITEM('7b', 'Array of structures, display and topper (8)',
    P('<b>Logic.</b> `struct Student s[3]` holds three records. A loop reads them, a second loop prints them, and `topper()` returns the index of the highest CGPA.'),
    CODE(src('p7b'), R['p7b'], side=False), need=130)

s += [CondPageBreak(150 * mm)]
s += SECTION('Q8  Dynamic memory; file handling', '16 marks')
s += ITEM('8a', 'malloc, calloc and free with an example (8)',
    TABLE([['Function', 'Syntax', 'Purpose'],
           ['`malloc`', '`ptr = (type *)malloc(bytes);`', 'Allocates one block; contents are <b>garbage</b>. Returns `NULL` if memory is unavailable'],
           ['`calloc`', '`ptr = (type *)calloc(n, size);`', 'Allocates `n` blocks, all set to <b>zero</b>'],
           ['`free`', '`free(ptr);`', 'Releases the block back to the heap'],
           ['`realloc`', '`ptr = realloc(ptr, newbytes);`', 'Changes the size of an existing block']], [1, 2.6, 3.6]),
    CODE(src('p8a'), R['p8a'], side=False), need=130)
s += ITEM('8b', 'Write records to a file, then read them back (8)',
    P('<b>Logic.</b> Open with mode `"w"`, write each record with `fprintf`, close. Reopen with `"r"` and read with `fscanf` until it stops returning 2 (the number of items read). Always check that `fopen` did not return `NULL`.'),
    CODE(src('p8b'), R['p8b'], side=False), need=130)

s += SECTION('Coverage map', 'why these questions')
s += [Spacer(1, 4)] + TABLE([['Unit (weightage)', 'Syllabus topics', 'Questions here'],
    ['1  Basics (15%)', 'Algorithms, flowcharts, machine representation', 'Q1(vi), Q2a'],
    ['2  Features and control (20%)', 'Compilation, type conversion, loops, break / continue / goto', 'Q1(i, iv, vii, viii), Q3a, Q5b'],
    ['3  Arrays, strings, functions (25%)', '2-D arrays, string functions, macros, pre-processing', 'Q1(iii, ix), Q2b, Q3b, Q5a'],
    ['4  Recursion and pointers (20%)', 'Ackermann, Fibonacci, pointer to pointer, array of pointers, function pointers', 'Q1(ii, x), Q4a, Q4b, Q6a, Q6b'],
    ['5  Structures, DMA, files (20%)', 'Nested structures, array of structures, union, malloc / calloc, files', 'Q1(v), Q7a, Q7b, Q8a, Q8b'],
    ['IKS / AI', 'Tokenisation, words to numeric codes, Fibonacci as ancient combinatorics', 'Q2b, Q4b']], [1.6, 3.4, 2]) + \
    [P('This is a <b>prediction</b>, not the real paper. It copies last year\'s layout (Q1 ten short answers, then Q2 to Q8 with two parts each, any five). Topics last year already asked (continue, malloc vs calloc, call by value, `for`, `string.h`, factorial, file functions) are more likely to be re-worded than repeated, so the new syllabus items were weighted higher.')]

out = os.path.join(HERE, '..', '..')
ok = build(os.path.join(out, 'CP_Endsem_Practice_Paper_Solutions.pdf'), 'CP End Semester', 'Practice paper · Solutions',
           'Predicted from the 2025 paper and the 2026-27 syllabus · questions included · every program compiled and run', s, 'CP · practice paper solutions')
ok2 = build(os.path.join(out, 'CP_Endsem_Practice_Paper.pdf'), 'CP End Semester', 'Practice paper',
            'Predicted from the 2025 paper and the 2026-27 syllabus · 100 marks · 3 hours · no answers', paper(), 'CP · practice paper')
print('OK' if ok and ok2 else 'FAILED')
