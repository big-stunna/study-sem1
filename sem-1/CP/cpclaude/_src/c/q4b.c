#include <stdio.h>

int main(void)
{
    float balance = 50000, amount;
    int choice;

    do {
        printf("\n===== ATM MENU =====\n");
        printf("1. Check Balance\n2. Withdraw\n3. Deposit\n4. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch (choice) {
        case 1:
            printf("Total balance = Rs %.2f\n", balance);
            break;
        case 2:
            printf("Enter amount to withdraw: ");
            scanf("%f", &amount);
            if (amount <= 0)
                printf("Invalid amount.\n");
            else if (amount > balance)
                printf("Insufficient balance.\n");
            else {
                balance -= amount;
                printf("Please collect cash.\n");
                printf("Balance after withdrawal = Rs %.2f\n", balance);
            }
            break;
        case 3:
            printf("Enter amount to deposit: ");
            scanf("%f", &amount);
            if (amount <= 0)
                printf("Invalid amount.\n");
            else {
                balance += amount;
                printf("Deposit successful.\n");
                printf("Balance after deposit = Rs %.2f\n", balance);
            }
            break;
        case 4:
            printf("Thank you for using the ATM.\n");
            break;
        default:
            printf("Invalid choice. Try again.\n");
        }
    } while (choice != 4);
    return 0;
}
