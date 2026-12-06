import json, os
from cplib import *
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(HERE, 'c')
R = json.load(open(os.path.join(C, 'runs.json')))
def src(n): return open(os.path.join(C, n + '.c')).read().rstrip('\n')
_ITEM = ITEM
QS = {'i': ('What is the significance of continue statement inside a for loop?', None), 'ii': ('Find the error in the following C code snippet and correct it:', 'int *p, pointer;\n*pointer = 20;'), 'iii': ('What is the difference between call-by-value and call-by-reference in C?', None), 'iv': ('What is the use of the sizeof operator?', None), 'v': ('What is the difference between malloc() and calloc()?', None), 'vi': ('Rewrite the following if-else statement using the ternary operator:', 'if (num % 2 == 0)\n    printf("Even");\nelse\n    printf("Odd");'), 'vii': ('What is the difference between = and == in C? Also write an example.', None), 'viii': ('Write the output of following code snippet in C:', 'printf("%d", 5 && 0 || 3);'), 'ix': ('Write the output of following code snippet in C:', 'int a = 5, b = 2;\nprintf("%d", a++ + ++b);'), 'x': ('Write the output of the following code snippet in C:', 'int x = 10;\nvoid func( ) {\n    int x = 20;\n    printf("%d ", x);\n}\nint main() {\n    func( );\n    printf("%d ", x);\n    return 0;\n}'), '2a': ('What are the different operators in C? Explain any four categories of operators used in C with an example.', None), '2b': ('Write a program in C to remove all characters that appear more than once in the string. (Example: input: programming, output: poain)', None), '3a': ('Explain the use of if, else-if, else and switch statements with their syntax and examples.', None), '3b': ('Write a program to accept 10 integer numbers in an array. Also, calculate and print the sum and average of these numbers.', None), '4a': ('Describe the working of a for loop in C. Explain initialization, condition checking, increment/decrement, and body execution with a flowchart and example.', None), '4b': ('Write a C program that simulates ATM machine using a switch statement. The program should start with an initial balance of Rs 50,000 and shows option to check Total balance, Withdrawal, Deposit and should display balance after withdrawing and deposit.', None), '5a': ('Explain function declaration, function definition, and function call in detail with proper syntax and an example program. Why is function prototype important?', None), '5b': ('Write a C program to print the following triangle pattern using loop construct:', 'E\nDE\nCDE\nBCDE\nABCDE'), '6a': ('Describe the functions of <string.h> library such as strlen(), strcpy(), strcat(), strcmp() with syntax and suitable examples.', None), '6b': ('Discuss the differences between arrays, structures, and unions in C. Provide suitable examples demonstrating the usage of each.', None), '7a': ('Explain pointers in C. Discuss pointer declaration, initialization with variable and array along with suitable examples.', None), '7b': ('Write a C program using a recursive function to compute the factorial of a given positive integer. Also explain execution of recursive flow.', None), '8a': ('Explain the purpose and usage of any four of the following file handling functions with syntax and suitable example in C programming: fopen(), fclose(), fprintf(), fscanf(), fgets(), fseek(), ftell(), and fputs().', None), '8b': ('Write a C program to input and display the following details of at least one student using structure: Student Name, Roll Number, Department, Year of Admission, CGPA.', None)}
def ITEM(label, title, *flow, need=42):
    q, c = QS[label]
    return _ITEM(label, title, QUES(q, c), *flow, need=max(need + 12, 75 if label == 'x' else 0))
s = []

# ---------------------------------------------------------------- Q1
s += SECTION('Q1  Short answers', '10 × 2 = 20 marks · answer all')
s += ITEM('i', 'Significance of `continue` inside a for loop',
    P('`continue` skips the <b>rest of the current iteration</b> and jumps to the update expression (`i++`), then the condition check. The loop itself does not end.'),
    CODE('for (i = 1; i <= 5; i++) {\n    if (i == 3) continue;     /* skip 3 */\n    printf("%d ", i);\n}', '1 2 4 5'))
s += ITEM('ii', 'Error in `int *p, pointer; *pointer = 20;`',
    P('The `*` binds only to `p`, so `pointer` is a plain <b>int</b> and `*pointer` is illegal. A pointer must also hold a valid address before it is dereferenced. Corrected:'),
    SNIP('int value, *p;       /* both declared properly */\np = &value;         /* p holds a valid address */\n*p = 20;            /* value becomes 20 */'))
s += ITEM('iii', 'Call by value vs call by reference',
    TABLE([['Call by value', 'Call by reference'], ['A <b>copy</b> of the argument is passed', 'The <b>address</b> is passed (using pointers)'],
           ['Changes do not affect the caller', 'Changes affect the caller\'s variable'], ['`swap(a, b)` does not swap', '`swap(&a, &b)` swaps the originals']], [1, 1]))
s += ITEM('iv', 'Use of the `sizeof` operator',
    P('A compile-time operator that returns the <b>size in bytes</b> of a type or variable: `sizeof(int)` is 4. Used for array length, `sizeof(a)/sizeof(a[0])`, and with `malloc(n * sizeof(int))`.'))
s += ITEM('v', '`malloc()` vs `calloc()`',
    TABLE([['malloc()', 'calloc()'], ['`malloc(size)`: one argument (total bytes)', '`calloc(n, size)`: two arguments (count, size of each)'],
           ['Memory holds <b>garbage</b> values', 'Memory is <b>zero-initialised</b>']], [1, 1]))
s += ITEM('vi', 'if-else rewritten with the ternary operator', SNIP('printf(num % 2 == 0 ? "Even" : "Odd");'))
s += ITEM('vii', 'Difference between `=` and `==`',
    P('`=` is <b>assignment</b> (stores a value). `==` is <b>comparison</b> (gives 1 if equal, else 0). Example: `a = 5;` stores 5, `if (a == 5)` tests it. Writing `if (a = 5)` is a classic bug: it assigns and is always true.'))
s += ITEM('viii', 'Output of `printf("%d", 5 && 0 || 3);`',
    P('`&&` binds tighter than `||`: `(5 && 0) || 3` is `0 || 3`, which is 1.'), CODE('printf("%d", 5 && 0 || 3);', '1'))
s += ITEM('ix', 'Output of `a++ + ++b` with a = 5, b = 2',
    P('`a++` uses 5 then makes a = 6; `++b` makes b = 3 first and uses 3. So 5 + 3 = 8.'), CODE('int a = 5, b = 2;\nprintf("%d", a++ + ++b);', '8'))
s += ITEM('x', 'Output of the global and local `x` program',
    P('`func()` prints its own local `x` (20); `main` then prints the global `x` (10).'),
    CODE('int x = 10;\nvoid func() {\n    int x = 20;        /* local hides global */\n    printf("%d ", x);\n}\nint main() {\n    func();\n    printf("%d ", x);\n    return 0;\n}', '20 10'))

# ---------------------------------------------------------------- Q2
s += SECTION('Q2  Operators; remove repeated characters', '16 marks · any 5 of Q2 to Q8')
s += ITEM('2a', 'Operators in C; four categories with an example (8)',
    P('An <b>operator</b> is a symbol that tells the compiler to perform an operation on operands. Categories: arithmetic, relational, logical, assignment, increment/decrement, bitwise, conditional (`?:`) and special (`sizeof`, comma, `&`, `*`).'),
    TABLE([['Category', 'Operators', 'Meaning', 'Example (a = 10, b = 3)'],
           ['<b>Arithmetic</b>', '`+ - * / %`', 'Calculations; `%` is the remainder', '`a + b` = 13, `a % b` = 1'],
           ['<b>Relational</b>', '`< > <= >= == !=`', 'Compare; result is 1 (true) or 0 (false)', '`a > b` = 1'],
           ['<b>Logical</b>', '`&& || !`', 'Combine or invert conditions', '`(a > 5 && b < 5)` = 1'],
           ['<b>Assignment</b>', '`= += -= *= /= %=`', 'Store a value; shorthand updates it', '`a += 5` makes a = 15']], [1.2, 1.6, 2.4, 2.2]),
    CODE('int a = 10, b = 3;\nprintf("%d %d\\n", a + b, a % b);\nprintf("%d\\n", a > b);\nprintf("%d\\n", a > 5 && b < 5);\na += 5;\nprintf("%d", a);', '13 1\n1\n1\n15'))
s += ITEM('2b', 'Remove every character that appears more than once (8)',
    P('<b>Logic.</b> Pass 1 counts each character in `count[256]`. Pass 2 prints only characters whose count is exactly 1, in original order. In "programming", r, g and m repeat, leaving `poain`.'),
    CODE(src('q2b'), R['q2b']))

# ---------------------------------------------------------------- Q3
s += SECTION('Q3  Decision statements; sum and average', '16 marks')
s += ITEM('3a', 'if, else-if, else and switch with syntax and examples (8)',
    TABLE([['Statement', 'Syntax', 'Use'],
           ['`if`', '`if (cond) { ... }`', 'Runs the block only when the condition is true'],
           ['`if-else`', '`if (cond) { A } else { B }`', 'Chooses between two blocks'],
           ['`else-if` ladder', '`if (c1) {A} else if (c2) {B} else {C}`', 'One block out of many; first true condition wins, `else` is the default'],
           ['`switch`', '`switch (expr) { case v: ...; break; default: ...; }`', 'Matches an int/char expression against constants; `break` stops fall-through']], [1.2, 2.8, 3]),
    CODE('int marks = 72;\nif (marks >= 90)      printf("Grade A");\nelse if (marks >= 60) printf("Grade B");\nelse                  printf("Grade C");\n\nint day = 3;\nswitch (day) {\n    case 1:  printf("Mon"); break;\n    case 2:  printf("Tue"); break;\n    case 3:  printf("Wed"); break;\n    default: printf("Invalid");\n}', 'Grade B\nWed'),
    P('Use `switch` for fixed menu choices and `if` / `else-if` for ranges. `switch` cannot test ranges or floats.'))
s += ITEM('3b', 'Accept 10 integers; print the sum and average (8)', CODE(src('q3b'), R['q3b']))

# ---------------------------------------------------------------- Q4
s += SECTION('Q4  The for loop; ATM simulator', '16 marks')
fl = Table([[N(['<b>Initialisation</b> (`i = 1`) runs <b>once</b>, first.', '<b>Condition</b> (`i <= 5`) is checked before every iteration; false ends the loop.', '<b>Body</b> runs once when the condition is true.', '<b>Increment / decrement</b> (`i++`) runs after the body, then control returns to step 2.']),
            IMG(os.path.join(HERE, 'img/forloop_flow.png'), 58)]], colWidths=[CW - 62 * mm, 62 * mm])
fl.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (0, 0), 8)]))
s += ITEM('4a', 'Working of a for loop, with flowchart and example (8)',
    SNIP('for (initialisation; condition; update) {\n    body;\n}'), fl,
    CODE('for (i = 1; i <= 5; i++)\n    printf("%d ", i);', '1 2 3 4 5'))
mb = '===== ATM MENU =====\n1. Check Balance\n2. Withdraw\n3. Deposit\n4. Exit'
parts = R['q4b'].split(mb)
atm_out = mb + parts[1].rstrip('\n') + '\n' + '\n'.join('[menu again]' + p.rstrip('\n') for p in parts[2:])
s += ITEM('4b', 'ATM simulator with switch, opening balance Rs 50,000 (8)',
    P('<b>Logic.</b> A `do-while` loop shows the menu until Exit. A `switch` handles each option: balance, withdraw (rejected if more than the balance), deposit, exit.'),
    CODE(src('q4b'), atm_out.strip('\n'), side=False))

# ---------------------------------------------------------------- Q5
s += SECTION('Q5  Functions; triangle pattern', '16 marks')
s += ITEM('5a', 'Declaration, definition and call; why the prototype matters (8)',
    TABLE([['Term', 'Meaning', 'Syntax'],
           ['<b>Declaration</b> (prototype)', 'Tells the compiler the name, return type and parameter types before use', '`type name(param types);`'],
           ['<b>Definition</b>', 'The body: the code that runs', '`type name(params) { ...; return v; }`'],
           ['<b>Call</b>', 'Transfers control with actual arguments; the result can be stored', '`r = name(args);`']], [1.5, 3.2, 2.4]),
    CODE(src('q5a'), 'Sum = 20'),
    P('<b>Why the prototype matters:</b> the compiler can check argument count and types and the return type at the call, a function can be defined <i>after</i> `main`, and implicit-declaration errors are avoided.'))
s += ITEM('5b', 'Print the triangle E / DE / CDE / BCDE / ABCDE (8)',
    P('<b>Logic.</b> Row `i` (1 to 5) prints `i` letters ending at `E`, starting from `\'F\' - i`: row 1 starts at E, row 5 at A.'), CODE(src('q5b'), R['q5b']))

# ---------------------------------------------------------------- Q6
s += SECTION('Q6  string.h; array vs structure vs union', '16 marks')
s += ITEM('6a', 'Functions of string.h: strlen, strcpy, strcat, strcmp (8)',
    TABLE([['Function', 'Syntax', 'Purpose'],
           ['`strlen`', '`size_t strlen(const char *s)`', 'Number of characters before `\\0`'],
           ['`strcpy`', '`char *strcpy(char *dest, const char *src)`', 'Copies `src` into `dest`'],
           ['`strcat`', '`char *strcat(char *dest, const char *src)`', 'Appends `src` to the end of `dest`'],
           ['`strcmp`', '`int strcmp(const char *a, const char *b)`', '0 if equal, negative if the first is smaller, positive if greater']], [1, 3, 2.6]),
    CODE(src('q6a'), R['q6a']))
s += ITEM('6b', 'Arrays vs structures vs unions (8)',
    TABLE([['Feature', 'Array', 'Structure', 'Union'],
           ['Holds', 'Many values of the <b>same</b> type', 'Members of <b>different</b> types', 'Members of different types'],
           ['Memory', 'Contiguous: n × element size', 'Sum of all members (plus padding)', 'Size of the <b>largest</b> member; all share it'],
           ['Access', '`arr[i]`', '`s.roll`', '`d.i`, but only the last written is valid'],
           ['Keyword', 'none', '`struct`', '`union`'],
           ['Use', 'List of marks, matrix', 'Student record', 'Saving memory when one value is needed at a time']], [0.9, 2, 2.2, 2.3]),
    CODE(src('q6b'), R['q6b'], side=False), need=100)

# ---------------------------------------------------------------- Q7
s += SECTION('Q7  Pointers; recursive factorial', '16 marks')
s += ITEM('7a', 'Pointers: declaration and initialisation with a variable and an array (8)',
    P('A <b>pointer</b> stores the <b>address</b> of another variable. `&` gives an address; `*` (dereference) gives the value at that address.'),
    TABLE([['Step', 'Syntax', 'Example'],
           ['Declaration', '`type *name;`', '`int *p;`'],
           ['With a variable', '`p = &variable;`', '`int a = 10; int *p = &a;`'],
           ['With an array', '`p = arr;` (array name is the address of `arr[0]`)', '`int arr[3] = {1,2,3}; int *q = arr;`'],
           ['Use', '`*p` reads / writes the value; `*(q + i)` is `arr[i]`', '`*p = 25;` changes `a`']], [1.2, 3, 2.6]),
    CODE(src('q7a'), R['q7a'], side=False))
s += ITEM('7b', 'Recursive factorial and the recursive flow (8)',
    P('<b>Recursion</b> is a function calling itself. n! = n × (n-1)!, with the <b>base case</b> 0! = 1! = 1 to stop the calls.'),
    CODE(src('q7b'), R['q7b'], side=False),
    P('<b>Flow for factorial(4):</b> the calls go down to the base case, then the values come back up.'),
    SNIP('factorial(4) = 4 * factorial(3)\n   factorial(3) = 3 * factorial(2)\n      factorial(2) = 2 * factorial(1)\n         factorial(1) = 1              /* base case */\n      factorial(2) = 2 * 1 = 2\n   factorial(3) = 3 * 2 = 6\nfactorial(4) = 4 * 6 = 24'.replace('/* base case */', '/* base case */')))

# ---------------------------------------------------------------- Q8
s += SECTION('Q8  File handling; student structure', '16 marks')
s += ITEM('8a', 'Four file-handling functions with syntax and example (8)',
    TABLE([['Function', 'Syntax', 'Purpose'],
           ['`fopen`', '`FILE *fopen(const char *name, const char *mode);`', 'Opens a file. Modes `"r"` read, `"w"` write (overwrites), `"a"` append. Returns `NULL` on failure'],
           ['`fclose`', '`int fclose(FILE *fp);`', 'Closes the file, flushes buffers, frees resources'],
           ['`fprintf`', '`int fprintf(FILE *fp, const char *fmt, ...);`', 'Writes formatted text to a file'],
           ['`fscanf`', '`int fscanf(FILE *fp, const char *fmt, ...);`', 'Reads formatted data from a file']], [1, 3, 3]),
    CODE(src('q8a'), R['q8a']),
    P('Alternatives: `fgets(buf, n, fp)` reads a line, `fputs(str, fp)` writes a string, `fseek(fp, off, origin)` moves the position, `ftell(fp)` returns it.'))
s += ITEM('8b', 'Input and display student details with a structure (8)', CODE(src('q8b'), R['q8b'], side=False), need=110)

ok = build(os.path.join(HERE, '..', 'CP_Endsem_2025_Solutions.pdf'), 'CP End Semester', 'December 2025 · Solutions',
           'ECSBI24101 · Questions included · short answers · every program compiled and run · 8 questions', s, 'CP · End semester solutions')
print('OK' if ok else 'FAILED')
