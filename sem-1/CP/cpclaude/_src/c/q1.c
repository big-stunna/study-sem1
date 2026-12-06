#include <stdio.h>
int x = 10;
void func() { int x = 20; printf("%d ", x); }
int main() {
    printf("%d\n", 5 && 0 || 3);
    int a = 5, b = 2;
    printf("%d\n", a++ + ++b);
    func(); printf("%d\n", x);
    return 0;
}
