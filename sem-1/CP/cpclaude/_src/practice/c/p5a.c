#include <stdio.h>

#define PI 3.14159
#define SQUARE(x) ((x) * (x))
#define MAX(a, b) ((a) > (b) ? (a) : (b))
#define DEBUG

int main(void)
{
    float r = 2.0f;

    printf("Area = %.2f\n", PI * SQUARE(r));
    printf("Square of 2+3 = %d\n", SQUARE(2 + 3));
    printf("Max = %d\n", MAX(8, 5));
#ifdef DEBUG
    printf("Debug mode is ON\n");
#endif
    return 0;
}
